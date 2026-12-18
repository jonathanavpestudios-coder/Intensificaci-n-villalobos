# Age of Mythology clásico — Proyecto escolar

**Autor:** Jonathan Villalobos Paez  
**Curso:** 6.º 3.ª  
**Tema:** Age of Mythology (versión clásica, 2002)

## Descripción
Página web educativa sobre el videojuego Age of Mythology clásico. Incluye información general, datos con fuentes, mitologías, galería editable de seis imágenes, un espacio para un video explicativo y enlaces externos.

## Cómo abrir el proyecto
1. Descargá y descomprimí la carpeta.
2. Abrí `index.html` en un navegador o abrí la carpeta con Visual Studio Code.
3. Para trabajar localmente, podés usar la extensión Live Server de Visual Studio Code.

## Organización
- `index.html`: estructura y contenido.
- `css/estilos.css`: colores, tipografías y diseño.
- `css/animaciones.css`: relámpagos, destellos y animaciones de entrada/salida.
- `css/responsive.css`: adaptación a celulares y tablets.
- `js/animaciones.js`: menú móvil y animaciones repetibles al bajar y subir.
- `js/galeria.js`: carga de imágenes desde archivo o URL.
- `js/video.js`: carga de video desde URL o archivo.
- `js/datos.js`: datos organizados del videojuego.
- `js/principal.js`: interacciones generales.
- `imagenes/`: seis imágenes y el favicon.
- `videos/`: espacio para el video local.

## Cambiar las seis imágenes
Los espacios están identificados en `index.html` como:
1. `imagenes/imagen1.jpg` — Portada.
2. `imagenes/imagen2.jpg` — Grecia.
3. `imagenes/imagen3.jpg` — Egipto.
4. `imagenes/imagen4.jpg` — Nórdicos.
5. `imagenes/imagen5.jpg` — Criaturas.
6. `imagenes/imagen6.jpg` — Batallas.

Los archivos de ejemplo son SVG para que la página funcione desde el primer momento. Cuando tengas tus fotos, copiá las imágenes a `imagenes/` y cambiá el `src` de cada etiqueta `<img>` por el nombre del archivo. Se admiten JPG, PNG, WEBP y SVG. El diseño usa `width: 100%`, altura automática y una proporción de presentación para evitar deformaciones.

También podés probar el selector de imágenes de la propia página. La vista previa de un archivo local dura mientras la página está abierta; para publicarlo, guardá el archivo dentro de `imagenes/` y actualizá su ruta en HTML.

## Agregar el video
- YouTube: pegá la URL en el sector del video.
- Archivo local: guardalo en `videos/` y podés usar la ruta `videos/explicacion.mp4`.
- Para que el video quede fijo al publicar, conviene editar el HTML o usar la URL pública.

## Publicar en GitHub Pages
1. Creá un repositorio llamado `intensificacion-apellido` (o el nombre indicado por el docente).
2. Subí todos los archivos y carpetas, conservando sus nombres.
3. En GitHub, entrá en Settings → Pages.
4. Elegí la rama principal y la carpeta raíz (`/root`).
5. Guardá y esperá a que GitHub Pages publique el sitio.
6. Probá el enlace desde una computadora y un celular.

## Fuentes consultadas
- Microsoft, anuncio de disponibilidad del 31/10/2002: https://news.microsoft.com/source/2002/10/31/the-dawn-of-a-new-age-age-of-mythology-available-now/
- Microsoft, anuncio de desarrollo del 03/05/2001: https://news.microsoft.com/source/2001/05/03/ensemble-studios-and-microsoft-unleash-the-wrath-of-the-gods-with-age-of-mythology/
- PCGamingWiki, ficha del juego original: https://www.pcgamingwiki.com/wiki/Age_of_Mythology
- Wiki comunitaria: https://ageofempires.fandom.com/wiki/Age_of_Mythology
- Steam, búsqueda del juego: https://store.steampowered.com/search/?term=Age%20of%20Mythology

## Nota
Sitio educativo no oficial. Age of Mythology, sus nombres, personajes y elementos visuales pertenecen a sus respectivos titulares.

## Contenido ampliado
La página incluye secciones sobre jugabilidad, edades, recursos, elección de dioses principales y las tres culturas principales. Las animaciones de aparición se repiten al desplazarse en ambas direcciones. Los relámpagos decorativos se concentran en la zona superior.
