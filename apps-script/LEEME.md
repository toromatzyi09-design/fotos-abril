# Versión Google Apps Script (gratis, fotos a tu Google Drive)

1. **Drive:** crea una carpeta "Fotos Abril". Copia su ID (lo que va después de `/folders/` en la URL).
2. **Script:** entra a https://script.google.com → *Nuevo proyecto*.
   - Pega `Code.gs` en el archivo `Código.gs` y pon tu ID en `FOLDER_ID`.
   - *Archivos → + → HTML*, nómbralo exactamente `Index` y pega `Index.html`.
3. **Autorizar:** elige la función `probar` y dale *Ejecutar*. Google dirá "app no verificada"
   (es tu propio script): *Configuración avanzada → Ir a … (no seguro) → Permitir*.
4. **Publicar:** *Implementar → Nueva implementación → Aplicación web*.
   - Ejecutar como: **Yo**
   - Quién tiene acceso: **Cualquier usuario** (sin cuenta de Google)
   Copia la URL que termina en `/exec`. Esa va en el QR.
5. **Ver todas las fotos:** en Drive, comparte la carpeta con "Cualquier persona con el enlace: Lector".
   Desde ahí se ven todas y con clic derecho → *Descargar* bajas un zip.

Si cambias el código después, usa *Implementar → Administrar implementaciones → editar → Versión nueva*
para que la misma URL tome los cambios.
