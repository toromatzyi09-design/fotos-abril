/**
 * Abril's Graduation — subida de fotos a Google Drive
 *
 * 1. Crea una carpeta en Drive (p. ej. "Fotos Abril") y copia su ID de la URL:
 *    https://drive.google.com/drive/folders/ESTE_ES_EL_ID
 * 2. Pégalo abajo en FOLDER_ID.
 */
const FOLDER_ID = 'PEGA_AQUI_EL_ID_DE_LA_CARPETA';
const MAX_BYTES = 25 * 1024 * 1024;

function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle("Abril's Graduation")
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function subirFoto(base64, mime, autor) {
  mime = String(mime || 'image/jpeg');
  if (!/^image\//.test(mime)) throw new Error('Ese archivo no es una imagen');

  const bytes = Utilities.base64Decode(base64);
  if (bytes.length > MAX_BYTES) throw new Error('La foto es demasiado grande');

  const fecha = Utilities.formatDate(new Date(), 'America/Mexico_City', 'yyyyMMdd-HHmmss');
  const quien = String(autor || '').replace(/[^\wáéíóúüñÁÉÍÓÚÜÑ -]/g, '').trim().slice(0, 40) || 'invitado';
  const ext = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/heic': 'heic', 'image/heif': 'heif', 'image/webp': 'webp' }[mime] || 'jpg';
  const nombre = `${fecha}_${quien}_${Utilities.getUuid().slice(0, 6)}.${ext}`;

  DriveApp.getFolderById(FOLDER_ID).createFile(Utilities.newBlob(bytes, mime, nombre));
  return true;
}

/** Recibe fotos desde la página en GitHub Pages (evita el problema de varias cuentas de Google). */
function doPost(e) {
  let respuesta;
  try {
    const d = JSON.parse(e.postData.contents);
    subirFoto(d.base64, d.mime, d.autor);
    respuesta = { ok: true };
  } catch (err) {
    respuesta = { ok: false, error: String((err && err.message) || err) };
  }
  return ContentService.createTextOutput(JSON.stringify(respuesta))
    .setMimeType(ContentService.MimeType.JSON);
}

/** Ejecútala una vez desde el editor para autorizar el acceso a Drive y probar el ID. */
function probar() {
  Logger.log('Carpeta OK: ' + DriveApp.getFolderById(FOLDER_ID).getName());
}
