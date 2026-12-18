import io
import re
import secrets
import tempfile
import uuid

import qrcode
from django.conf import settings
from django.http import FileResponse, Http404, HttpResponse, HttpResponseForbidden, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils.text import slugify
from django.views.decorators.http import require_POST
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

from .models import Foto

register_heif_opener()  # fotos HEIC de iPhone

FOTOS = settings.MEDIA_DIR
NOMBRE_VALIDO = re.compile(r"[0-9a-f]{32}(_m)?\.jpg")


def _evento(slug):
    if slug != settings.EVENT_SLUG:
        raise Http404


def _clave_ok(request):
    k = request.GET.get("k", "")
    return bool(settings.GALLERY_KEY) and secrets.compare_digest(k, settings.GALLERY_KEY)


def subir(request, slug):
    _evento(slug)
    return render(request, "fotos/subir.html", {
        "titulo": settings.EVENT_TITLE,
        "slug": slug,
        "url_subir": reverse("recibir", args=[slug]),
        "max_mb": settings.MAX_UPLOAD_MB,
    })


@require_POST
def recibir(request, slug):
    _evento(slug)
    f = request.FILES.get("foto")
    if not f:
        return JsonResponse({"error": "No llegó ninguna foto"}, status=400)
    if f.size > settings.MAX_UPLOAD_MB * 1024 * 1024:
        return JsonResponse({"error": f"La foto pesa más de {settings.MAX_UPLOAD_MB} MB"}, status=413)

    try:
        img = Image.open(f)
        img.draft("RGB", (2560, 2560))  # decodifica JPEG grandes más rápido
        img = ImageOps.exif_transpose(img).convert("RGB")
    except Exception:
        return JsonResponse({"error": "Ese archivo no parece una imagen"}, status=400)

    nombre = uuid.uuid4().hex
    img.thumbnail((2560, 2560))
    img.save(FOTOS / f"{nombre}.jpg", "JPEG", quality=85)
    img.thumbnail((480, 480))
    img.save(FOTOS / f"{nombre}_m.jpg", "JPEG", quality=75)

    Foto.objects.create(
        archivo=f"{nombre}.jpg",
        miniatura=f"{nombre}_m.jpg",
        nombre_original=(f.name or "")[:255],
        autor=request.POST.get("autor", "").strip()[:80],
    )
    return JsonResponse({"ok": True})


def galeria(request, slug):
    _evento(slug)
    if not _clave_ok(request):
        return HttpResponseForbidden("Clave incorrecta")
    fotos = Foto.objects.all()
    return render(request, "fotos/galeria.html", {
        "titulo": settings.EVENT_TITLE,
        "fotos": fotos,
        "slug": slug,
        "k": request.GET["k"],
        "url_invitados": request.build_absolute_uri(reverse("subir", args=[slug])),
    })


def archivo(request, slug, nombre):
    _evento(slug)
    if not _clave_ok(request):
        return HttpResponseForbidden()
    if not NOMBRE_VALIDO.fullmatch(nombre):
        raise Http404
    ruta = FOTOS / nombre
    if not ruta.exists():
        raise Http404
    resp = FileResponse(open(ruta, "rb"), content_type="image/jpeg")
    resp["Cache-Control"] = "private, max-age=86400"
    return resp


def descargar_zip(request, slug):
    _evento(slug)
    if not _clave_ok(request):
        return HttpResponseForbidden()
    import zipfile

    tmp = tempfile.TemporaryFile(dir=settings.DATA_DIR)
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_STORED) as z:
        for i, foto in enumerate(Foto.objects.order_by("creada"), 1):
            ruta = FOTOS / foto.archivo
            if ruta.exists():
                autor = slugify(foto.autor) or "invitado"
                z.write(ruta, f"{i:04d}_{autor}.jpg")
    tmp.seek(0)
    return FileResponse(tmp, as_attachment=True, filename=f"fotos-{slug}.zip")


PORTADA = settings.BASE_DIR / "fotos" / "assets" / "portada.jpg"


def portada(request, slug):
    _evento(slug)
    resp = FileResponse(open(PORTADA, "rb"), content_type="image/jpeg")
    resp["Cache-Control"] = "public, max-age=86400"
    return resp


def tarjeta(request, slug):
    _evento(slug)
    if not _clave_ok(request):
        return HttpResponseForbidden("Clave incorrecta")
    return render(request, "fotos/tarjeta.html", {
        "titulo": settings.EVENT_TITLE,
        "slug": slug,
        "k": request.GET["k"],
        "tarjetas": range(4),
    })


def qr(request, slug):
    _evento(slug)
    if not _clave_ok(request):
        return HttpResponseForbidden()
    url = request.build_absolute_uri(reverse("subir", args=[slug]))
    codigo = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=2)
    codigo.add_data(url)
    codigo.make(fit=True)
    buf = io.BytesIO()
    codigo.make_image(fill_color="black", back_color="white").save(buf, "PNG")
    resp = HttpResponse(buf.getvalue(), content_type="image/png")
    if request.GET.get("descargar"):
        resp["Content-Disposition"] = f'attachment; filename="qr-{slug}.png"'
    return resp
