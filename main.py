import html
import io
import json
import os
import zipfile
from enum import Enum
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, File, Form, HTTPException, Query, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import HTMLResponse, PlainTextResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles

from favicon_core import (
    MAX_UPLOAD_BYTES,
    FitMode,
    ImageValidationError,
    OutputFormat,
    UnsupportedFormatError,
    build_icons,
    build_package,
    build_snippet,
    load_image,
    normalize_app_name,
    parse_color,
    parse_sizes,
    parse_style,
    validate_svg,
)
from landing import faq_json_ld, render_faq, render_landing, render_navigation

app = FastAPI(title="Favicon Generator")

ROOT_DIR = Path(__file__).parent
STATIC_DIR = ROOT_DIR / "static"
# Gebautes Vue-Frontend (npm run build); deploy.sh testet einen neuen Build über FRONTEND_DIST, bevor er live geht
DIST_DIR = Path(os.environ.get("FRONTEND_DIST") or ROOT_DIR / "dist")


def read_index_template(dist_dir: Path) -> str:
    index = dist_dir / "index.html"
    if not index.is_file():
        raise RuntimeError(f"Frontend fehlt ({index}): zuerst `npm ci && npm run build` ausführen.")
    return index.read_text(encoding="utf-8")


HTML_CONTENT = read_index_template(DIST_DIR)

# JS/CSS des Frontends (Dateinamen mit Hash) sowie Design-Tokens und Schriften; alle Verweise sind
# relativ, damit der Subpath (/favicon-tool/) passt
app.mount("/assets", StaticFiles(directory=DIST_DIR / "assets"), name="assets")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class Lang(str, Enum):
    """Sprache der Fehlermeldungen (Umschalter DE/EN der Navigation)."""

    DE = "de"
    EN = "en"


# Öffentliche URL der Seite (für canonical, hreflang, Open Graph)
SITE_URL = os.environ.get("SITE_URL", "https://kodinitools.com/favicon-tool/")

SEO = {
    Lang.DE: {
        "title": "Favicon erstellen – favicon.ico & Favicon-Paket | KodiniTools",
        "description": (
            "Favicon erstellen, kostenlos: aus PNG, JPG, WebP, GIF, BMP oder SVG ein favicon.ico oder ein "
            "komplettes Paket mit Apple-Touch-Icon, Android-Icons und Webmanifest."
        ),
        "og_locale": "de_DE",
        "image_alt": "Screenshot des Favicon-Generators von KodiniTools",
        # Serverseitiger Inhalt in #app (für Crawler ohne JavaScript), Texte wie in src/locales/de.ts
        "h1": "Favicon-Generator",
        "intro": (
            "Laden Sie ein Bild hoch (PNG, JPG, WebP, GIF, BMP, SVG – max. 10 MB) oder geben Sie Text/Emoji ein. "
            "Sie erhalten ein Favicon als ICO, PNG, WebP, GIF, BMP oder SVG oder ein komplettes Favicon-Paket."
        ),
        "features_heading": "Funktionen",
        "features": [
            "favicon.ico mit 16, 32, 48 und 64 px aus einem Bild oder aus Text/Emoji",
            "Einzelne Datei als ICO, PNG, WebP, GIF, BMP oder SVG",
            "Komplettes Favicon-Paket: favicon.ico, Apple-Touch-Icon, Android-Icons (auch maskable), "
            "site.webmanifest und HTML-Code",
            "Gestaltung mit Hintergrundfarbe, Innenabstand und Eckenradius, Vorschau im Browser-Tab und auf dem "
            "Homescreen",
        ],
        "noscript": "Bitte JavaScript aktivieren, um den Favicon-Generator zu nutzen.",
    },
    Lang.EN: {
        "title": "Favicon Generator – favicon.ico & Favicon Package | KodiniTools",
        "description": (
            "Free favicon generator: turn a PNG, JPG, WebP, GIF, BMP or SVG into a favicon.ico or a complete "
            "package with Apple touch icon, Android icons and web manifest."
        ),
        "og_locale": "en_US",
        "image_alt": "Screenshot of the KodiniTools Favicon Generator",
        # Texte wie in src/locales/en.ts
        "h1": "Favicon Generator",
        "intro": (
            "Upload an image (PNG, JPG, WebP, GIF, BMP, SVG – max. 10 MB) or enter text/emoji. You get a favicon as "
            "ICO, PNG, WebP, GIF, BMP or SVG, or a complete favicon package."
        ),
        "features_heading": "Features",
        "features": [
            "favicon.ico with 16, 32, 48 and 64 px from an image or from text/emoji",
            "Single file as ICO, PNG, WebP, GIF, BMP or SVG",
            "Complete favicon package: favicon.ico, Apple touch icon, Android icons (including maskable), "
            "site.webmanifest and HTML code",
            "Styling with background colour, padding and corner radius, preview in a browser tab and on the "
            "home screen",
        ],
        "noscript": "Please enable JavaScript to use the Favicon Generator.",
    },
}

# Titel und Beschreibung der FAQ-Unterseite (/faq)
FAQ_SEO = {
    Lang.DE: {
        "title": "Favicon-Generator: häufige Fragen | KodiniTools",
        "description": (
            "Antworten zum Favicon-Generator: Formate, Inhalt des Favicon-Pakets, Text- und Emoji-Icons, "
            "SVG und Datenschutz beim Hochladen."
        ),
    },
    Lang.EN: {
        "title": "Favicon Generator: frequently asked questions | KodiniTools",
        "description": (
            "Answers about the Favicon Generator: formats, contents of the favicon package, text and emoji icons, "
            "SVG and privacy when uploading."
        ),
    },
}


def page_url(lang: Lang, path: str = "") -> str:
    """Öffentliche URL einer Seite; path ist "" (Landingpage) oder "faq"."""
    url = f"{SITE_URL}{path}"
    return url if lang is Lang.DE else f"{url}?lang=en"


def image_url(lang: Lang) -> str:
    """Vorschaubild für Open Graph/Twitter und JSON-LD (Screenshot der Seite, 1920 × 945 px)."""
    return f"{SITE_URL}static/favicon-landingpage-{lang.value}.webp"


def render_content(lang: Lang) -> str:
    """Crawlbarer Inhalt von #app je Sprache; die Vue-App ersetzt ihn beim Start."""
    seo = SEO[lang]
    e = html.escape
    features = "".join(f"<li>{e(item, quote=False)}</li>" for item in seo["features"])
    return (
        '<div class="card">'
        f"<h1>{e(seo['h1'], quote=False)}</h1>"
        f"<p>{e(seo['intro'], quote=False)}</p>"
        f"<h2>{e(seo['features_heading'], quote=False)}</h2>"
        f"<ul>{features}</ul>"
        f"<noscript><p>{e(seo['noscript'], quote=False)}</p></noscript>"
        "</div>"
    )


def render_index(template: str, lang: Lang, *, editor: bool = False, faq: bool = False) -> str:
    """Setzt Sprache, Titel und SEO-Metadaten (canonical, hreflang, Open Graph, JSON-LD) in den Head.

    Ohne Schalter die Landingpage (/), mit editor=True den Editor (/app), mit faq=True die FAQ-Seite (/faq).
    """
    seo = {**SEO[lang], **FAQ_SEO[lang]} if faq else SEO[lang]
    path = "faq" if faq else ""
    other = Lang.EN if lang is Lang.DE else Lang.DE
    e = html.escape
    structured = (
        faq_json_ld(lang.value)
        if faq
        else {
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "name": "Favicon Generator",
            "url": page_url(lang),
            "description": seo["description"],
            "inLanguage": lang.value,
            "applicationCategory": "DesignApplication",
            "operatingSystem": "Any",
            "screenshot": image_url(lang),
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "publisher": {"@type": "Organization", "name": "KodiniTools", "url": "https://kodinitools.com/"},
        }
    )
    json_ld = json.dumps(structured, ensure_ascii=False).replace("</", "<\\/")
    head = "\n    ".join(
        [
            f'<meta name="description" content="{e(seo["description"])}">',
            '<meta name="robots" content="index, follow, max-image-preview:large">',
            f'<link rel="canonical" href="{e(page_url(lang, path))}">',
            f'<link rel="alternate" hreflang="de" href="{e(page_url(Lang.DE, path))}">',
            f'<link rel="alternate" hreflang="en" href="{e(page_url(Lang.EN, path))}">',
            f'<link rel="alternate" hreflang="x-default" href="{e(page_url(Lang.DE, path))}">',
            '<meta property="og:type" content="website">',
            '<meta property="og:site_name" content="KodiniTools">',
            f'<meta property="og:title" content="{e(seo["title"])}">',
            f'<meta property="og:description" content="{e(seo["description"])}">',
            f'<meta property="og:url" content="{e(page_url(lang, path))}">',
            f'<meta property="og:locale" content="{seo["og_locale"]}">',
            f'<meta property="og:locale:alternate" content="{SEO[other]["og_locale"]}">',
            f'<meta property="og:image" content="{e(image_url(lang))}">',
            '<meta property="og:image:type" content="image/webp">',
            '<meta property="og:image:width" content="1920">',
            '<meta property="og:image:height" content="945">',
            f'<meta property="og:image:alt" content="{e(seo["image_alt"])}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{e(seo["title"])}">',
            f'<meta name="twitter:description" content="{e(seo["description"])}">',
            f'<meta name="twitter:image" content="{e(image_url(lang))}">',
            f'<meta name="twitter:image:alt" content="{e(seo["image_alt"])}">',
            f'<script type="application/ld+json">{json_ld}</script>',
        ]
    )
    if faq:
        current, content = "faq", render_faq(lang.value)
    elif editor:
        current, content = "editor", render_content(lang)
    else:
        current, content = "overview", render_landing(lang.value)
    title_de = f"<title>{e(SEO[Lang.DE]['title'], quote=False)}</title>"
    for marker in ('<html lang="de">', title_de, "<!--SEO-->", "<!--TOOL_NAV-->", "<!--CONTENT-->"):
        if template.count(marker) != 1:
            raise RuntimeError(f"index.html: Platzhalter fehlt oder doppelt: {marker}")
    return (
        template.replace('<html lang="de">', f'<html lang="{lang.value}">')
        .replace(title_de, f"<title>{e(seo['title'], quote=False)}</title>")
        .replace("<!--SEO-->", head)
        .replace("<!--TOOL_NAV-->", render_navigation(lang.value, current))
        .replace("<!--CONTENT-->", content)
    )


HTML_PAGES = {lang: render_index(HTML_CONTENT, lang) for lang in Lang}
EDITOR_PAGES = {lang: render_index(HTML_CONTENT, lang, editor=True) for lang in Lang}
FAQ_PAGES = {lang: render_index(HTML_CONTENT, lang, faq=True) for lang in Lang}


async def read_limited(file: UploadFile, lang: Lang = Lang.DE) -> bytes:
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        detail = "File too large (max. 10 MB)" if lang is Lang.EN else "Datei zu groß (max. 10 MB)"
        raise HTTPException(status_code=413, detail=detail)
    return data


def to_http_error(err: ImageValidationError, lang: Lang = Lang.DE) -> HTTPException:
    status = 415 if isinstance(err, UnsupportedFormatError) else 400
    prefix = "Error" if lang is Lang.EN else "Fehler"
    return HTTPException(status_code=status, detail=f"{prefix}: {err.localized(lang.value)}")


@app.get("/", response_class=HTMLResponse)
def index(lang: str | None = Query(None)):
    # Unbekannte Werte führen bewusst nicht zu einem Fehler, sondern zur deutschen Seite
    return HTML_PAGES[Lang.EN if lang == "en" else Lang.DE]


@app.get("/app", response_class=HTMLResponse)
def editor(lang: str | None = Query(None)):
    return EDITOR_PAGES[Lang.EN if lang == "en" else Lang.DE]


@app.get("/faq", response_class=HTMLResponse)
def faq_page(lang: str | None = Query(None)):
    return FAQ_PAGES[Lang.EN if lang == "en" else Lang.DE]


@app.get("/faq/", include_in_schema=False)
def faq_with_slash(lang: str | None = Query(None)):
    suffix = f"?lang={lang}" if lang in {"de", "en"} else ""
    return RedirectResponse(f"../faq{suffix}")


@app.get("/app/", include_in_schema=False)
def editor_with_slash(lang: str | None = Query(None)):
    # Relative Weiterleitung funktioniert auch unter dem vorgeschalteten NGINX-Unterpfad.
    suffix = f"?lang={lang}" if lang in {"de", "en"} else ""
    return RedirectResponse(f"../app{suffix}")


def render_sitemap() -> str:
    """Sitemap (Landingpage und FAQ, je DE und EN mit hreflang); im robots.txt der Domain einzutragen."""
    urls = ""
    for path in ("", "faq"):
        alternates = "".join(
            f'<xhtml:link rel="alternate" hreflang="{code}" href="{html.escape(page_url(lang, path))}"/>'
            for code, lang in (("de", Lang.DE), ("en", Lang.EN), ("x-default", Lang.DE))
        )
        urls += "".join(f"<url><loc>{html.escape(page_url(lang, path))}</loc>{alternates}</url>" for lang in Lang)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        f"{urls}</urlset>\n"
    )


SITEMAP_XML = render_sitemap()


@app.get("/sitemap.xml")
def sitemap():
    return Response(SITEMAP_XML, media_type="application/xml")


@app.get("/health")
def health():
    return {"status": "ok"}


FONT_DIR = STATIC_DIR / "fonts"
FONT_FORMATS = {".woff2": "woff2", ".woff": "woff", ".ttf": "truetype", ".otf": "opentype"}


def list_fonts() -> list[dict[str, str]]:
    """Schriftdateien in static/fonts, bei jedem Aufruf neu gelesen (neue Dateien erscheinen ohne Neustart).

    Anzeigename aus dem Dateinamen: "Supreme-Bold.woff2" -> "Supreme Bold".
    """
    fonts = []
    for path in sorted(FONT_DIR.iterdir(), key=lambda p: p.name.lower()) if FONT_DIR.is_dir() else []:
        fmt = FONT_FORMATS.get(path.suffix.lower())
        if fmt is None or path.name.startswith(".") or not path.is_file():
            continue
        label = " ".join(path.stem.replace("_", "-").split("-")).strip() or path.stem
        fonts.append({"label": label, "url": f"static/fonts/{quote(path.name)}", "format": fmt})
    return fonts


@app.get("/fonts")
def fonts():
    return list_fonts()


def optional_svg(raw: str | None) -> tuple[str | None, bool]:
    """SVG für favicon.svg im Paket: (geprüftes SVG oder None, Prüfung nicht bestanden?).

    Ein SVG, das die Prüfung nicht besteht (DOCTYPE, eingebettete Bilder, externe Verweise, zu groß),
    lässt das Paket nicht scheitern: Es entsteht aus dem hochgeladenen PNG, favicon.svg aus dessen
    Vektorisierung. Gelingt diese nicht, fehlt favicon.svg und das Frontend erhält einen Hinweis.
    """
    try:
        return validate_svg(raw), False
    except ImageValidationError:
        return None, True


@app.post("/convert")
async def convert(
    file: UploadFile = File(...),
    sizes: str | None = Form(None),
    fit: FitMode = Form(FitMode.PAD),
    background: str | None = Form(None),
    padding: str | None = Form(None),
    radius: str | None = Form(None),
    format: OutputFormat = Form(OutputFormat.ICO),
    svg: str | None = Form(None),
    lang: Lang = Form(Lang.DE),
):
    data = await read_limited(file, lang)
    try:
        size_list = parse_sizes(sizes)
        style = parse_style(background, padding, radius)
        # Unbrauchbares SVG (DOCTYPE, Skripte, zu groß) wird verworfen: SVG entsteht dann aus dem Bild
        svg_source, _ = optional_svg(svg)
        img = await run_in_threadpool(load_image, data)
        content, media_type, filename = await run_in_threadpool(
            build_icons, img, size_list, fit, style, format, svg_source
        )
    except ImageValidationError as e:
        raise to_http_error(e, lang) from None

    return Response(
        content=content,
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


# Hinweis an das Frontend: Paket wurde erstellt, aber ohne favicon.svg
NOTICE_HEADER = "X-Favicon-Notice"
NOTICE_SVG_SKIPPED = "svg-skipped"


@app.post("/package")
async def package(
    file: UploadFile = File(...),
    fit: FitMode = Form(FitMode.PAD),
    app_name: str | None = Form(None),
    background: str | None = Form(None),
    padding: str | None = Form(None),
    radius: str | None = Form(None),
    theme_color: str | None = Form(None),
    svg: str | None = Form(None),
    lang: Lang = Form(Lang.DE),
):
    data = await read_limited(file, lang)
    try:
        name = normalize_app_name(app_name)
        style = parse_style(background, padding, radius)
        theme = parse_color(theme_color, "Theme-Farbe", "Theme color")
        svg_source, svg_skipped = optional_svg(svg)
        img = await run_in_threadpool(load_image, data)
        archive = await run_in_threadpool(build_package, img, fit, name, style, theme, svg_source, svg_skipped)
    except ImageValidationError as e:
        raise to_http_error(e, lang) from None

    headers = {"Content-Disposition": "attachment; filename=favicon-package.zip"}
    if svg_skipped and "favicon.svg" not in zipfile.ZipFile(io.BytesIO(archive)).namelist():
        headers[NOTICE_HEADER] = NOTICE_SVG_SKIPPED
    return Response(content=archive, media_type="application/zip", headers=headers)


@app.get("/snippet", response_class=PlainTextResponse)
def snippet(theme_color: str | None = Query(None), svg: bool = Query(False), lang: Lang = Query(Lang.DE)):
    """HTML-Snippet für den <head>, wie es im Paket als favicon-snippet.html liegt."""
    try:
        return build_snippet(parse_color(theme_color, "Theme-Farbe", "Theme color"), svg=svg)
    except ImageValidationError as e:
        raise to_http_error(e, lang) from None
