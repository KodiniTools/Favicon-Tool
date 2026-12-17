"""Markup für die gemeinsame Werkzeugnavigation und die Favicon-Landingpage."""

from html import escape

HERO_WIDTH = 1600
HERO_HEIGHT = 900
HERO_PATH = "static/favicon-hero.webp"
HERO_SMALL_PATH = "static/favicon-hero-800.webp"
HERO_SIZES = "(max-width: 760px) calc(100vw - 2rem), 600px"
# So viele Fragen zeigt die Landingpage; alle stehen auf /faq
LANDING_FAQ_COUNT = 4

# Häufige Fragen: die ersten LANDING_FAQ_COUNT stehen auch auf der Landingpage, alle auf /faq (mit
# FAQPage-JSON-LD). Deutsche Texte in Du-Form (Vorgabe 2026-12-17). Paketinhalt wie favicon_core.build_package.
FAQ_DE = (
    (
        "Welche Formate kann ich exportieren?",
        "Du kannst dein Favicon als ICO, PNG, WebP, GIF, BMP oder SVG herunterladen. PNG, WebP, GIF und BMP "
        "gibt es auch in mehreren Größen als ZIP. Dazu kommt das komplette Favicon-Paket als ZIP.",
    ),
    (
        "Was enthält das Favicon-Paket?",
        "Das ZIP-Paket enthält favicon.ico (16, 32 und 48 px), PNG-Icons (16 und 32 px), ein Apple-Touch-Icon "
        "(180 px), Android-Icons (192 und 512 px, jeweils auch als maskable), die Datei site.webmanifest und den "
        "passenden HTML-Code für den <head> deiner Website. Bei einer SVG-Quelle kommt favicon.svg dazu.",
    ),
    (
        "Wird mein Bild hochgeladen?",
        "Ja. Dein Bild wird verschlüsselt per HTTPS auf unseren Server in Deutschland (DSGVO-konform) "
        "hochgeladen, dort ausschließlich im Arbeitsspeicher verarbeitet und nicht dauerhaft gespeichert. "
        "Die fertigen Dateien lädst du direkt herunter.",
    ),
    (
        "Wie binde ich die Dateien auf meiner Website ein?",
        "Entpacke das ZIP-Paket in das Hauptverzeichnis (Root) deiner Website und füge den mitgelieferten "
        "HTML-Code in den <head> deiner Seiten ein. Browser und Smartphones wählen danach selbst die passende "
        "Icon-Größe.",
    ),
    (
        "Kann ich ein Favicon aus Text oder einem Emoji erstellen?",
        "Ja. Wähle „Text / Emoji“ und gib bis zu vier Zeichen ein. Schrift und Textfarbe "
        "wählst du selbst, eine Hintergrundfarbe ist optional.",
    ),
    (
        "Was passiert mit Bildern, die nicht quadratisch sind?",
        "Du entscheidest: Das Bild wird transparent zum Quadrat aufgefüllt oder mittig zugeschnitten.",
    ),
    (
        "Wie entsteht die SVG-Datei?",
        "Ein hochgeladenes SVG ohne Gestaltung und Zuschnitt bleibt unverändert. Sonst wandelt der Server "
        "das Icon in Vektorpfade um; bei Fotos mit vielen Details wird es als Bild in die SVG-Datei eingebettet.",
    ),
    (
        "Kostet der Favicon Generator etwas?",
        "Nein. Der Favicon Generator ist kostenlos und braucht kein Benutzerkonto.",
    ),
)

FAQ_EN = (
    (
        "Which formats can I export?",
        "You can download your favicon as ICO, PNG, WebP, GIF, BMP or SVG. PNG, WebP, GIF and BMP are also "
        "available in several sizes as a ZIP. On top of that there is the complete favicon package as a ZIP.",
    ),
    (
        "What is in the favicon package?",
        "The ZIP package contains favicon.ico (16, 32 and 48 px), PNG icons (16 and 32 px), an Apple touch icon "
        "(180 px), Android icons (192 and 512 px, each also as maskable), the site.webmanifest file and the "
        "matching HTML code for the <head> of your website. For an SVG source, favicon.svg is added.",
    ),
    (
        "Is my image uploaded?",
        "Yes. Your image is uploaded to our server in Germany (GDPR-compliant) over encrypted HTTPS, processed "
        "there in memory only and not stored permanently. You download the finished files directly.",
    ),
    (
        "How do I add the files to my website?",
        "Unpack the ZIP package into the root directory of your website and paste the supplied HTML code "
        "into the <head> of your pages. Browsers and phones then pick the matching icon size themselves.",
    ),
    (
        "Can I create a favicon from text or an emoji?",
        "Yes. Choose “Text / emoji” and enter up to four characters. You pick the font and text colour; "
        "a background colour is optional.",
    ),
    (
        "What happens to images that are not square?",
        "You decide: the image is padded to a square with transparency or cropped from the centre.",
    ),
    (
        "How is the SVG file made?",
        "An uploaded SVG without styling or cropping stays unchanged. Otherwise the server converts the icon "
        "into vector paths; for detailed photos it is embedded in the SVG file as an image.",
    ),
    (
        "Does the Favicon Generator cost anything?",
        "No. The Favicon Generator is free and needs no account.",
    ),
)

BLOG_URLS = {"de": "https://kodinitools.com/blog/", "en": "https://kodinitools.com/en/blog/"}
# Passende KodiniTools am Seitenende (Adressen wie in der globalen Navigation; EN mit ?lang=en)
RELATED_URLS = (
    "https://kodinitools.com/kodini-color-extractor/",
    "https://kodinitools.com/bildkonverter/",
    "https://kodinitools.com/bilderseriebearbeiten/",
)
# Pfeil für externe Links (Blog) und Weiter-Pfeil, beide nur Dekoration
EXTERNAL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 17 17 7M9 7h8v8"/></svg>'

COPY = {
    "de": {
        "nav": ("Favicon Generator", "Übersicht", "Favicon-Editor", "FAQ", "Blog", "öffnet in neuem Tab"),
        "lead": "Ein Icon für Browser-Tabs, Lesezeichen und Startbildschirme.",
        "intro": "Erstelle dein Favicon aus einem Bild, kurzem Text oder einem Emoji. Prüfe die Darstellung in "
        "hellen und dunklen Browser-Tabs und lade eine einzelne Datei oder ein vollständiges ZIP-Paket für deine "
        "Website herunter. Kostenlos und ohne Anmeldung.",
        "cta": "Favicon erstellen",
        "alt": "Browser-Fenster mit Favicon im Tab und türkisfarbenem Stern-Icon in vier Größen "
        "auf goldgerahmten Kacheln",
        "facts_label": "Eckdaten",
        "facts": (
            ("Verarbeitung", "Server in Deutschland, nur im Arbeitsspeicher, keine dauerhafte Speicherung"),
            ("Ausgabeformate", "ICO, PNG, WebP, GIF, BMP, SVG und ZIP-Paket"),
            ("Dateilimit", "bis 10 MB pro Bild, kostenlos, ohne Registrierung"),
        ),
        "features": "Funktionen im Überblick",
        "feature_cards": (
            (
                "Bild, Text oder Emoji als Quelle",
                "Lade ein eigenes Bild oder Logo bis 10 MB hoch oder gestalte dein Icon direkt mit Text oder "
                "einem Emoji.",
            ),
            (
                "Anpassung und Tab-Vorschau",
                "Passe Hintergrundfarbe, Innenabstand und Eckenradius an und prüfe das Ergebnis sofort in hellen "
                "und dunklen Browser-Tabs.",
            ),
            (
                "Einzeldatei oder komplettes Paket",
                "Exportiere dein Icon im gewünschten Einzelformat oder als ZIP-Paket mit site.webmanifest und "
                "fertigem HTML-Code.",
            ),
            (
                "Datenschutz ohne Speicherung",
                "Deine Quelldatei wird verschlüsselt per HTTPS auf unseren Server in Deutschland (DSGVO-konform) "
                "übertragen, dort ausschließlich im Arbeitsspeicher verarbeitet und nicht dauerhaft gespeichert.",
            ),
        ),
        "steps": "Dein Favicon in drei Schritten",
        "cards": (
            ("Quelle wählen", "Lade ein Bild bis 10 MB hoch oder gestalte direkt ein Icon mit Text oder Emoji."),
            (
                "Darstellung prüfen",
                "Passe Hintergrund, Innenabstand und Ecken an und kontrolliere die Lesbarkeit in hellen und "
                "dunklen Browser-Tabs.",
            ),
            (
                "Dateien exportieren",
                "Wähle ein Einzelformat oder lade das komplette ZIP-Paket mit allen Icons, Webmanifest und "
                "HTML-Code herunter.",
            ),
        ),
        "faq": "Häufige Fragen",
        "answers": FAQ_DE,
        "all_questions": "Alle Fragen ansehen",
        "faq_sub": "Antworten rund um Favicons, Formate und Datenschutz im Favicon Generator.",
        "faq_list": "Fragen und Antworten",
        "faq_more": "Ausführliche Anleitungen findest du im KodiniTools-Blog.",
        "to_blog": "Zum Blog",
        "related": "Passende KodiniTools für deinen Workflow",
        "related_open": "Tool öffnen",
        "related_cards": (
            (
                "Kodini Farbextraktor",
                "Lies die dominanten Farben deines Logos als HEX- oder RGB-Wert aus und verwende sie als "
                "Hintergrundfarbe für dein Favicon.",
            ),
            (
                "Bildkonverter",
                "Schneide dein Logo vorab zurecht oder verkleinere Quelldateien, die größer als 10 MB sind.",
            ),
            (
                "Bildserie bearbeiten",
                "Bringe viele Bilder auf einmal auf eine einheitliche Größe, zum Beispiel Vorschaubilder für "
                "deinen Website-Relaunch.",
            ),
        ),
    },
    "en": {
        "nav": ("Favicon Generator", "Overview", "Favicon editor", "FAQ", "Blog", "opens in a new tab"),
        "lead": "An icon for browser tabs, bookmarks and home screens.",
        "intro": "Create a favicon from an image, short text or an emoji. Check how it looks in light and dark "
        "browser tabs and download a single file or a complete ZIP package for your website. Free and without "
        "signing up.",
        "cta": "Create a favicon",
        "alt": "Browser window with a favicon in the tab and a turquoise star icon in four sizes on gold-framed tiles",
        "facts_label": "Key facts",
        "facts": (
            ("Processing", "server in Germany, in memory only, nothing stored permanently"),
            ("Output formats", "ICO, PNG, WebP, GIF, BMP, SVG and ZIP package"),
            ("File limit", "up to 10 MB per image, free, no registration"),
        ),
        "features": "Features at a glance",
        "feature_cards": (
            (
                "Image, text or emoji as the source",
                "Upload your own image or logo up to 10 MB or make your icon directly from text or an emoji.",
            ),
            (
                "Adjustments and tab preview",
                "Adjust the background colour, padding and corner radius and check the result right away in "
                "light and dark browser tabs.",
            ),
            (
                "Single file or complete package",
                "Export your icon in the single format you need or as a ZIP package with site.webmanifest and "
                "ready-made HTML code.",
            ),
            (
                "Privacy without storage",
                "Your source file is sent to our server in Germany (GDPR-compliant) over encrypted HTTPS, "
                "processed there in memory only and not stored permanently.",
            ),
        ),
        "steps": "Create your favicon in three steps",
        "cards": (
            ("Choose a source", "Upload an image up to 10 MB or make an icon directly from text or an emoji."),
            (
                "Check the appearance",
                "Adjust the background, padding and corners and check legibility in light and dark browser tabs.",
            ),
            (
                "Export files",
                "Choose a single format or download the complete ZIP package with all icons, the web manifest "
                "and HTML code.",
            ),
        ),
        "faq": "Frequently asked questions",
        "answers": FAQ_EN,
        "all_questions": "See all questions",
        "faq_sub": "Answers about favicons, formats and privacy in the Favicon Generator.",
        "faq_list": "Questions and answers",
        "faq_more": "You will find detailed guides on the KodiniTools blog.",
        "to_blog": "Go to the blog",
        "related": "Matching KodiniTools for your workflow",
        "related_open": "Open tool",
        "related_cards": (
            (
                "Kodini Color Extractor",
                "Read the dominant colours of your logo as HEX or RGB values and use them as the background "
                "colour of your favicon.",
            ),
            (
                "Image Converter",
                "Crop your logo beforehand or shrink source files that are larger than 10 MB.",
            ),
            (
                "Batch Image Editor",
                "Bring many images to a uniform size in one go, for example preview images for your website relaunch.",
            ),
        ),
    },
}


def render_navigation(lang: str, current: str) -> str:
    """Werkzeugkopf: Übersicht, Editor, FAQ und Blog (extern); current = overview|editor|faq."""
    name, overview, tool, faq, blog, new_tab = COPY[lang]["nav"]

    def link(key: str, href: str, label: str) -> str:
        mark = ' aria-current="page"' if key == current else ""
        return f'<a data-favicon-link="{key}" href="{href}"{mark}>{escape(label)}</a>'

    return (
        '<header class="favicon-header"><div class="favicon-wrap favicon-header-inner">'
        f'<nav class="favicon-nav" aria-label="{escape(name)}">'
        + link("overview", f"./?lang={lang}", overview)
        + link("editor", f"./app?lang={lang}", tool)
        + link("faq", f"./faq?lang={lang}", faq)
        + f'<a data-favicon-link="blog" href="{BLOG_URLS[lang]}" target="_blank" rel="noopener" '
        f'aria-label="{escape(blog)} ({escape(new_tab)})"><span>{escape(blog)}</span>{EXTERNAL_ICON}</a>'
        + "</nav></div></header>"
    )


def render_landing(lang: str) -> str:
    copy = COPY[lang]
    e = escape
    cards = "".join(
        f'<article class="favicon-panel"><h3>{e(title)}</h3><p>{e(body)}</p></article>' for title, body in copy["cards"]
    )
    answers = "".join(
        f'<details class="favicon-panel"><summary>{e(title)}</summary><p>{e(body)}</p></details>'
        for title, body in copy["answers"][:LANDING_FAQ_COUNT]
    )
    facts = "".join(f"<li><strong>{e(term)}:</strong> {e(text)}</li>" for term, text in copy["facts"])
    features = "".join(
        f'<article class="favicon-panel"><h3>{e(title)}</h3><p>{e(body)}</p></article>'
        for title, body in copy["feature_cards"]
    )
    query = "" if lang == "de" else f"?lang={lang}"
    # Linktext nennt das Ziel („Bildkonverter: Tool öffnen“), damit er auch ohne Umfeld verständlich ist
    related = "".join(
        f'<article class="favicon-panel"><h3>{e(title)}</h3><p>{e(body)}</p>'
        f'<p class="favicon-more"><a class="console-key" href="{url}{query}">'
        f'<span class="favicon-sr">{e(title)}: </span>{e(copy["related_open"])} '
        '<span aria-hidden="true">→</span></a></p></article>'
        for (title, body), url in zip(copy["related_cards"], RELATED_URLS, strict=True)
    )
    return (
        f'<div class="favicon-landing favicon-wrap" lang="{lang}">'
        '<section class="favicon-hero"><div><h1><span class="favicon-title-gold">Favicon</span> '
        '<span class="favicon-title-blue">Generator</span></h1>'
        f'<p class="favicon-lead">{e(copy["lead"])}</p><p>{e(copy["intro"])}</p>'
        f'<a class="favicon-launch" href="./app?lang={lang}">{e(copy["cta"])} '
        '<span aria-hidden="true">→</span></a>'
        f'<ul class="favicon-facts" aria-label="{e(copy["facts_label"])}">{facts}</ul></div>'
        f'<img src="./{HERO_PATH}" srcset="./{HERO_SMALL_PATH} 800w, ./{HERO_PATH} {HERO_WIDTH}w" '
        f'sizes="{HERO_SIZES}" alt="{e(copy["alt"])}" width="{HERO_WIDTH}" height="{HERO_HEIGHT}" '
        'fetchpriority="high"></section>'
        f'<section class="favicon-section"><h2>{e(copy["features"])}</h2>'
        f'<div class="favicon-grid favicon-grid-2">{features}</div></section>'
        f'<section class="favicon-section"><h2>{e(copy["steps"])}</h2><div class="favicon-grid">{cards}</div></section>'
        f'<section class="favicon-section"><h2>{e(copy["faq"])}</h2>{answers}'
        f'<p class="favicon-more"><a class="console-key" href="./faq?lang={lang}">{e(copy["all_questions"])}</a></p>'
        "</section>"
        f'<section class="favicon-section"><h2>{e(copy["related"])}</h2>'
        f'<div class="favicon-grid">{related}</div></section>'
        "</div>"
    )


def render_faq(lang: str) -> str:
    """FAQ-Unterseite im Konsolen-Look (serverseitig, ohne Vue; Fragen als <details>, ohne JavaScript bedienbar)."""
    copy = COPY[lang]
    e = escape
    items = "".join(
        f"<details><summary>{e(question)}</summary><p>{e(answer)}</p></details>" for question, answer in copy["answers"]
    )
    new_tab = copy["nav"][5]
    return (
        f'<div class="favicon-faq favicon-wrap" lang="{lang}"><div class="console">'
        '<header class="console-plate"><span class="console-eyebrow">FAQ</span>'
        f"<h1>{e(copy['faq'])}</h1><p>{e(copy['faq_sub'])}</p></header>"
        '<section class="console-module" aria-labelledby="faq-list-title">'
        f'<h2 id="faq-list-title">{e(copy["faq_list"])}</h2><div class="console-faq">{items}</div></section>'
        f'<section class="console-module console-actions"><p>{e(copy["faq_more"])}</p><div>'
        f'<a class="console-key" href="{BLOG_URLS[lang]}" target="_blank" rel="noopener" '
        f'aria-label="{e(copy["to_blog"])} ({e(new_tab)})">{e(copy["to_blog"])}{EXTERNAL_ICON}</a>'
        f'<a class="favicon-launch" href="./app?lang={lang}">{e(copy["cta"])} '
        '<span aria-hidden="true">→</span></a></div></section>'
        "</div></div>"
    )


def faq_json_ld(lang: str) -> dict:
    """Strukturierte Daten (schema.org FAQPage) für die FAQ-Unterseite."""
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}
            for question, answer in COPY[lang]["answers"]
        ],
    }
