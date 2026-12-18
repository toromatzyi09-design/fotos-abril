# Fotos de la fiesta

Página para que los invitados suban fotos escaneando un QR, sin cuenta ni app.

- **Invitados:** `https://TU-DOMINIO/<EVENT_SLUG>/`
- **Tú (galería, zip y QR):** `https://TU-DOMINIO/<EVENT_SLUG>/galeria/?k=<GALLERY_KEY>`

## Desplegar en Railway (~15 min)

1. Sube esta carpeta a un repo de GitHub y crea un servicio en Railway desde ese repo.
2. **Volume:** en el servicio → *Settings / Volumes* → agrega un volumen montado en `/data`.
   Sin esto las fotos se borran en cada redeploy.
3. **Variables:**
   | Variable | Ejemplo |
   |---|---|
   | `SECRET_KEY` | una cadena larga aleatoria |
   | `DATA_DIR` | `/data` |
   | `EVENT_SLUG` | `abril-grad-7k2p` (difícil de adivinar) |
   | `EVENT_TITLE` | `Abril's Graduation` (ya es el valor por defecto) |
   | `GALLERY_KEY` | otra cadena aleatoria, solo para ti |
4. *Settings → Networking → Generate Domain*.
5. Abre la galería con tu clave → "QR para los invitados" → **Tarjetas para imprimir** (hoja carta, 4 tarjetas con la foto y el QR). Para cambiar la imagen, reemplaza `fotos/assets/portada.jpg`.

Generar claves: `python -c "import secrets; print(secrets.token_urlsafe(24))"`

## Notas

- Las fotos se guardan comprimidas (máx. 2560 px, JPEG 85) más una miniatura.
  50 invitados × ~20 fotos ≈ 1 GB, cabe holgado en el volumen.
- Acepta JPG, PNG, HEIC (iPhone), WebP. Límite por archivo: `MAX_UPLOAD_MB` (30 por defecto).
- Las fotos se suben una por una con reintento automático, así que aguanta señal mala.
- Si prefieres Postgres, agrega el plugin de Railway: usa `DATABASE_URL` sola. Sin él usa SQLite en `/data`.

## Probar en local

```bash
pip install -r requirements.txt
GALLERY_KEY=prueba python manage.py migrate
GALLERY_KEY=prueba python manage.py runserver
# http://localhost:8000/fiesta/  y  http://localhost:8000/fiesta/galeria/?k=prueba
```

## Antes de la fiesta

Haz la prueba real con tu celular por datos móviles (no wifi): escanea el QR, sube 3–4 fotos
y confirma que salen en la galería.
