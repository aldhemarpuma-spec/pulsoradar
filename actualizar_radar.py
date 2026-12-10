import json
import re
import html
from datetime import datetime, timezone
from time import mktime
import feedparser

# Fuentes RSS oficiales y técnicas de alta señal (sin blogs de relleno)
FUENTES_RSS = [
    {"nombre": "Steam News", "categoria": "Steam / Valve", "url": "https://store.steampowered.com/feeds/news.xml"},
    {"nombre": "OpenAI Blog", "categoria": "IA & APIs", "url": "https://openai.com/news/rss.xml"},
    {"nombre": "Google Developers", "categoria": "IA & APIs", "url": "https://developers.googleblog.com/feeds/posts/default"},
    {"nombre": "Godot Engine", "categoria": "Motores & Dev", "url": "https://godotengine.org/rss.xml"},
    {"nombre": "Unity Blog", "categoria": "Motores & Dev", "url": "https://blog.unity.com/feed"},
    {"nombre": "GitHub Changelog", "categoria": "Motores & Dev", "url": "https://github.blog/changelog/feed/"},
    {"nombre": "Stripe Blog", "categoria": "Pagos & Tiendas", "url": "https://stripe.com/blog/feed.rss"},
]

PALABRAS_CRITICAS = [
    "api", "pricing", "fee", "commission", "policy", "security", "vulnerability",
    "deprecated", "breaking", "release", "launch", "sdk", "revenue", "tax",
    "comisión", "tarifa", "política", "lanzamiento", "seguridad", "actualización"
]

PALABRAS_RUIDO = [
    "rumor", "leak", "leaked", "speculation", "opinion", "review", "sale",
    "discount", "giveaway", "filtración", "opinión", "oferta", "descuento"
]

def limpiar_texto(texto_crudo, max_len=220):
    sin_tags = re.sub(r"<[^>]+>", " ", texto_crudo or "")
    limpio = html.unescape(re.sub(r"\s+", " ", sin_tags)).strip()
    if len(limpio) > max_len:
        return limpio[:max_len].rsplit(" ", 1)[0] + "..."
    return limpio

def clasificar_impacto(titulo, resumen):
    contenido = f"{titulo} {resumen}".lower()
    if any(p in contenido for p in PALABRAS_RUIDO):
        return "rumor"
    if any(p in contenido for p in PALABRAS_CRITICAS):
        return "critico"
    return "actualizacion"

def construir_radar():
    senales = []
    ahora = datetime.now(timezone.utc)

    for fuente in FUENTES_RSS:
        try:
            feed = feedparser.parse(fuente["url"])
            for entry in feed.entries[:12]:
                titulo = limpiar_texto(entry.get("title", ""), 140)
                if not titulo:
                    continue

                resumen = limpiar_texto(entry.get("summary", entry.get("description", "")), 210)
                enlace = entry.get("link", "")

                if getattr(entry, "published_parsed", None):
                    fecha_dt = datetime.fromtimestamp(mktime(entry.published_parsed), tz=timezone.utc)
                else:
                    fecha_dt = ahora

                impacto = clasificar_impacto(titulo, resumen)

                senales.append({
                    "id": abs(hash(enlace or titulo)),
                    "titulo": titulo,
                    "resumen": resumen or "Comunicado oficial directo desde la fuente.",
                    "fuente": fuente["nombre"],
                    "categoria": fuente["categoria"],
                    "impacto": impacto,
                    "fecha_iso": fecha_dt.isoformat(),
                    "timestamp": int(fecha_dt.timestamp()),
                    "url": enlace
                })
        except Exception as e:
            print(f"Error leyendo {fuente['nombre']}: {e}")

    # Ordenar de más reciente a más antigua y conservar las 60 principales
    senales.sort(key=lambda x: x["timestamp"], reverse=True)

    salida = {
        "actualizado_utc": ahora.strftime("%Y-%m-%d %H:%M UTC"),
        "total": len(senales[:60]),
        "senales": senales[:60]
    }

    with open("datos_radar.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)

    print(f"Radar actualizado con {salida['total']} señales.")

if __name__ == "__main__":
    construir_radar()
