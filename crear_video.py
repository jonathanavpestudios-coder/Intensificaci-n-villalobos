"""
Genera un video de ~1 minuto y medio que habla sobre la página web de Age of Mythology.
- Voz: edge-tts (voz argentina, necesita internet)
- Subtítulos: grabados dentro de la imagen
- Fondo: color liso (cambiá BG_COLOR si querés otro)

INSTALACIÓN (una sola vez):
    pip install edge-tts pillow imageio-ffmpeg

USO:
    python crear_video.py
Resultado: video_age_of_mythology.mp4 (en la misma carpeta que este script)
"""
import asyncio
import re
import subprocess
import sys
import textwrap
from pathlib import Path

import edge_tts
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

# ------------------ CONFIGURACIÓN (cambiá lo que quieras) ------------------
VOZ = "es-AR-ElenaNeural"        # otra opción: "es-AR-TomasNeural" (voz masculina)
BG_COLOR = (0, 0, 0)             # negro. Ejemplo azul noche: (11, 17, 28)
GOLD = (214, 173, 98)
TEXT_COLOR = (238, 229, 210)
ANCHO, ALTO = 1280, 720
DURACION_OBJETIVO = 90           # segundos (1 minuto y medio)
TITULO = "AGE OF MYTHOLOGY"
SALIDA = "video_age_of_mythology.mp4"
# ---------------------------------------------------------------------------

TEXTOS = [
    "Hola, soy Jonathan Villalobos Paez, de sexto tercera, y te cuento de qué trata mi página web.",
    "Está dedicada a Age of Mythology, el videojuego clásico de estrategia en tiempo real que salió en dos mil dos.",
    "Lo desarrolló Ensemble Studios y lo distribuyó Microsoft Game Studios.",
    "La ficha de datos muestra que salió en Norteamérica el treinta y uno de octubre de dos mil dos, su género, y que tiene más de cuarenta criaturas mitológicas, según el anuncio de Microsoft.",
    "La página explica las tres culturas principales: la griega, la egipcia y la nórdica, con sus dioses y sus criaturas.",
    "Hay una sección para los dioses principales, que es una de las decisiones más importantes al empezar una partida.",
    "También habla de cómo se juega: los recursos, que son alimento, madera, oro y favor divino, y las edades por las que avanza cada civilización.",
    "Tiene una galería de seis imágenes que se pueden cambiar desde un archivo o con un enlace, y un espacio para mi video explicativo.",
    "Al final aparecen las fuentes que usé para revisar los datos, con enlaces a Microsoft, a la wiki y a Steam.",
    "El diseño usa colores épicos, dorado y azul noche, con relámpagos animados de fondo.",
    "Los elementos aparecen mientras te desplazás, tanto al bajar como al subir, y los botones se mueven al pasar el mouse.",
    "Además se adapta a celulares y tablets, y el código está separado en archivos de estilos, animaciones y funciones.",
    "Todo el proyecto se puede publicar en GitHub Pages, así que cualquiera puede verlo desde una computadora o un celular.",
    "Es un sitio educativo no oficial, hecho para compartir lo que me gusta de este juego. Gracias por mirar.",
]

CARPETA = Path(__file__).resolve().parent
TMP = CARPETA / "_tmp_video"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def buscar_fuente(tamano, negrita=False):
    candidatas = [
        "arialbd.ttf" if negrita else "arial.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if negrita else "C:/Windows/Fonts/arial.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if negrita else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "DejaVuSans-Bold.ttf" if negrita else "DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if negrita else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for ruta in candidatas:
        try:
            return ImageFont.truetype(ruta, tamano)
        except OSError:
            continue
    return ImageFont.load_default()


def duracion_audio(ruta):
    """Lee la duración de un audio usando ffmpeg."""
    r = subprocess.run([FFMPEG, "-i", str(ruta)], capture_output=True, text=True)
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.?\d*)", r.stderr)
    if not m:
        raise RuntimeError(f"No pude leer la duración de {ruta}")
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


async def generar_audios(rate):
    duraciones = []
    for i, texto in enumerate(TEXTOS):
        ruta = TMP / f"voz_{i:02d}.mp3"
        await edge_tts.Communicate(texto, VOZ, rate=rate).save(str(ruta))
        duraciones.append(duracion_audio(ruta))
    return duraciones


def crear_imagen(indice, texto):
    img = Image.new("RGB", (ANCHO, ALTO), BG_COLOR)
    d = ImageDraw.Draw(img)

    # Título arriba
    f_titulo = buscar_fuente(54, negrita=True)
    ancho_t = d.textlength(TITULO, font=f_titulo)
    d.text(((ANCHO - ancho_t) / 2, 90), TITULO, font=f_titulo, fill=GOLD)
    d.line([(ANCHO / 2 - 140, 170), (ANCHO / 2 + 140, 170)], fill=GOLD, width=2)

    # Subtítulos abajo (centrados, con saltos de línea)
    f_sub = buscar_fuente(38)
    lineas = textwrap.wrap(texto, width=48)
    alto_linea = 54
    y = 400 + (4 - len(lineas)) * alto_linea // 2
    for linea in lineas:
        ancho_l = d.textlength(linea, font=f_sub)
        d.text(((ANCHO - ancho_l) / 2, y), linea, font=f_sub, fill=TEXT_COLOR)
        y += alto_linea

    # Barra de progreso
    progreso = (indice + 1) / len(TEXTOS)
    d.rectangle([80, ALTO - 40, ANCHO - 80, ALTO - 34], fill=(40, 40, 40))
    d.rectangle([80, ALTO - 40, 80 + (ANCHO - 160) * progreso, ALTO - 34], fill=GOLD)

    ruta = TMP / f"imagen_{indice:02d}.png"
    img.save(ruta)
    return ruta


def crear_segmento(indice, imagen, audio, duracion):
    salida = TMP / f"seg_{indice:02d}.mp4"
    pausa = 0.35  # silencio corto entre frases
    subprocess.run([
        FFMPEG, "-y", "-loop", "1", "-framerate", "25", "-i", str(imagen), "-i", str(audio),
        "-af", f"apad=pad_dur={pausa}", "-t", f"{duracion + pausa:.3f}",
        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-ar", "44100", "-ac", "2", str(salida),
    ], check=True, capture_output=True)
    return salida


def main():
    TMP.mkdir(exist_ok=True)

    print("Generando voz...")
    rate = "+0%"
    duraciones = asyncio.run(generar_audios(rate))
    total = sum(duraciones) + 0.35 * len(TEXTOS)
    print(f"Duración con velocidad normal: {total:.1f} s")

    # Ajusta la velocidad de la voz para acercarse a 1 minuto y medio (entre -15% y +20%)
    if abs(total - DURACION_OBJETIVO) > 4:
        pct = int(round((total / DURACION_OBJETIVO - 1) * 100))
        pct = max(-15, min(20, pct))
        rate = f"{pct:+d}%"
        print(f"Ajustando velocidad de la voz a {rate}...")
        duraciones = asyncio.run(generar_audios(rate))
        total = sum(duraciones) + 0.35 * len(TEXTOS)
        print(f"Duración final estimada: {total:.1f} s")

    print("Armando imágenes y clips...")
    segmentos = []
    for i, texto in enumerate(TEXTOS):
        img = crear_imagen(i, texto)
        segmentos.append(crear_segmento(i, img, TMP / f"voz_{i:02d}.mp3", duraciones[i]))

    lista = TMP / "lista.txt"
    lista.write_text("".join(f"file '{s.as_posix()}'\n" for s in segmentos), encoding="utf-8")

    print("Uniendo todo...")
    destino = CARPETA / SALIDA
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(destino),
    ], check=True, capture_output=True)

    print(f"Listo: {destino}")
    print("Podés borrar la carpeta _tmp_video cuando quieras.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
        print("Revisá tener internet (la voz la genera edge-tts) y haber instalado:")
        print("    pip install edge-tts pillow imageio-ffmpeg")
        sys.exit(1)
