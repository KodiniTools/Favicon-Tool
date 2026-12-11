"""Markup für die gemeinsame Werkzeugnavigation und die Favicon-Landingpage."""

from html import escape

HERO_WIDTH = 1600
HERO_HEIGHT = 900
HERO_PATH = "static/favicon-hero.webp"
HERO_SMALL_PATH = "static/favicon-hero-800.webp"
HERO_SIZES = "(max-width: 760px) calc(100vw - 2rem), 600px"

# Häufige Fragen: die ersten drei stehen auch auf der Landingpage, alle auf /faq (mit FAQPage-JSON-LD)
FAQ_DE = (
    ("Welche Formate kann ich exportieren?", "ICO, PNG, WebP, GIF, BMP und SVG."),
    (
        "Was enthält das Favicon-Paket?",
        "ICO- und PNG-Dateien, ein Apple-Touch-Icon, Android-Icons, ein Webmanifest und HTML-Code zum Einbinden.",
    ),
    (
        "Wird mein Bild hochgeladen?",
        "Ja. Ihr Bild wird zur Umwandlung auf unseren Server hochgeladen, dort im Arbeitsspeicher "
        "verarbeitet und nicht dauerhaft gespeichert. Die fertigen Dateien laden Sie direkt herunter.",
    ),
    (
        "Kann ich ein Favicon aus Text oder einem Emoji erstellen?",
        "Ja. Wählen Sie „Text / Emoji“ und geben Sie bis zu vier Zeichen ein. Schrift und Textfarbe "
        "wählen Sie selbst, eine Hintergrundfarbe ist optional.",
    ),
    (
        "Was passiert mit Bildern, die nicht quadratisch sind?",
        "Sie entscheiden: Das Bild wird transparent zum Quadrat aufgefüllt oder mittig zugeschnitten.",
    ),
    (
        "Wie entsteht die SVG-Datei?",
        "Ein hochgeladenes SVG ohne Gestaltung und Zuschnitt bleibt unverändert. Sonst wandelt der Server "
        "das Icon in Vektorpfade um; bei Fotos mit vielen Details wird es als Bild in die SVG-Datei eingebettet.",
    ),
    (
        "Wie binde ich das Favicon in meine Website ein?",
        "Laden Sie die Dateien des Pakets in das Wurzelverzeichnis Ihrer Website hoch und fügen Sie den "
        "mitgelieferten HTML-Code in den <head> Ihrer Seiten ein.",
    ),
    (
        "Kostet der Favicon Generator etwas?",
        "Nein. Der Favicon Generator ist kostenlos und braucht kein Benutzerkonto.",
    ),
)

FAQ_EN = (
    ("Which formats can I export?", "ICO, PNG, WebP, GIF, BMP and SVG."),
    (
        "What is in the favicon package?",
        "ICO and PNG files, an Apple touch icon, Android icons, a web manifest and HTML code to add to your site.",
    ),
    (
        "Is my image uploaded?",
        "Yes. Your image is uploaded to our server for conversion, processed in memory there "
        "and not stored permanently. You download the finished files directly.",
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
        "How do I add the favicon to my website?",
        "Upload the files from the package to the root of your website and paste the supplied HTML code "
        "into the <head> of your pages.",
    ),
    (
        "Does the Favicon Generator cost anything?",
        "No. The Favicon Generator is free and needs no account.",
    ),
)

BLOG_URLS = {"de": "https://kodinitools.com/blog/", "en": "https://kodinitools.com/en/blog/"}
# Pfeil für externe Links (Blog) und Weiter-Pfeil, beide nur Dekoration
EXTERNAL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 17 17 7M9 7h8v8"/></svg>'

COPY = {
    "de": {
        "nav": ("Favicon Generator", "Übersicht", "Favicon-Editor", "FAQ", "Blog", "öffnet in neuem Tab"),
        "theme": ("Design", "System", "Hell", "Dunkel"),
        "lead": "Ein Icon für Browser-Tabs, Lesezeichen und Startbildschirme.",
        "intro": "Erstellen Sie Ihr Favicon aus einem Bild, kurzem Text oder einem Emoji. Laden Sie eine einzelne "
        "Datei oder ein vollständiges Paket für Ihre Website herunter.",
        "cta": "Favicon erstellen",
        "alt": "Browser-Fenster mit Favicon im Tab und türkisfarbenem Stern-Icon in vier Größen "
        "auf goldgerahmten Kacheln",
        "steps": "Ihr Favicon in drei Schritten",
        "cards": (
            ("Quelle wählen", "Verwenden Sie ein Bild bis 10 MB oder gestalten Sie ein Icon mit Text oder Emoji."),
            (
                "Darstellung prüfen",
                "Passen Sie Hintergrund, Innenabstand und Ecken an. Prüfen Sie Ihr Icon in hellen und dunklen "
                "Browser-Tabs.",
            ),
            (
                "Dateien exportieren",
                "Wählen Sie ein Format oder laden Sie ein ZIP-Paket mit Icons, Webmanifest und HTML-Code herunter.",
            ),
        ),
        "faq": "Häufige Fragen",
        "answers": FAQ_DE,
        "all_questions": "Alle Fragen ansehen",
        "faq_sub": "Antworten rund um Favicons, Formate und Datenschutz im Favicon Generator.",
        "faq_list": "Fragen und Antworten",
        "faq_more": "Ausführliche Anleitungen finden Sie im KodiniTools-Blog.",
        "to_blog": "Zum Blog",
    },
    "en": {
        "nav": ("Favicon Generator", "Overview", "Favicon editor", "FAQ", "Blog", "opens in a new tab"),
        "theme": ("Theme", "System", "Light", "Dark"),
        "lead": "An icon for browser tabs, bookmarks and home screens.",
        "intro": "Create a favicon from an image, short text or an emoji. Download a single file or a "
        "complete package for your website.",
        "cta": "Create a favicon",
        "alt": "Browser window with a favicon in the tab and a turquoise star icon in four sizes on gold-framed tiles",
        "steps": "Create your favicon in three steps",
        "cards": (
            ("Choose a source", "Use an image up to 10 MB or make an icon from text or an emoji."),
            (
                "Check the appearance",
                "Adjust the background, padding and corners. Preview your icon in light and dark browser tabs.",
            ),
            ("Export files", "Choose a format or download a ZIP package with icons, a web manifest and HTML code."),
        ),
        "faq": "Frequently asked questions",
        "answers": FAQ_EN,
        "all_questions": "See all questions",
        "faq_sub": "Answers about favicons, formats and privacy in the Favicon Generator.",
        "faq_list": "Questions and answers",
        "faq_more": "You will find detailed guides on the KodiniTools blog.",
        "to_blog": "Go to the blog",
    },
}


def render_navigation(lang: str, current: str) -> str:
    """Werkzeugkopf: Übersicht, Editor, FAQ, Blog (extern) und Designauswahl; current = overview|editor|faq."""
    name, overview, tool, faq, blog, new_tab = COPY[lang]["nav"]
    design, system, light, dark = COPY[lang]["theme"]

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
        + '</nav><label class="favicon-theme" hidden><span data-favicon-theme-label>'
        f'{escape(design)}</span><select id="favicon-theme">'
        f'<option value="auto">{escape(system)}</option><option value="light">{escape(light)}</option>'
        f'<option value="dark">{escape(dark)}</option></select></label></div></header>'
    )


def render_landing(lang: str) -> str:
    copy = COPY[lang]
    e = escape
    cards = "".join(
        f'<article class="favicon-panel"><h3>{e(title)}</h3><p>{e(body)}</p></article>' for title, body in copy["cards"]
    )
    answers = "".join(
        f'<details class="favicon-panel"><summary>{e(title)}</summary><p>{e(body)}</p></details>'
        for title, body in copy["answers"][:3]
    )
    return (
        f'<div class="favicon-landing favicon-wrap" lang="{lang}">'
        '<section class="favicon-hero"><div><h1><span class="favicon-title-gold">Favicon</span> '
        '<span class="favicon-title-blue">Generator</span></h1>'
        f'<p class="favicon-lead">{e(copy["lead"])}</p><p>{e(copy["intro"])}</p>'
        f'<a class="favicon-launch" href="./app?lang={lang}">{e(copy["cta"])} '
        '<span aria-hidden="true">→</span></a></div>'
        f'<img src="./{HERO_PATH}" srcset="./{HERO_SMALL_PATH} 800w, ./{HERO_PATH} {HERO_WIDTH}w" '
        f'sizes="{HERO_SIZES}" alt="{e(copy["alt"])}" width="{HERO_WIDTH}" height="{HERO_HEIGHT}" '
        'fetchpriority="high"></section>'
        f'<section class="favicon-section"><h2>{e(copy["steps"])}</h2><div class="favicon-grid">{cards}</div></section>'
        f'<section class="favicon-section"><h2>{e(copy["faq"])}</h2>{answers}'
        f'<p class="favicon-more"><a class="console-key" href="./faq?lang={lang}">{e(copy["all_questions"])}</a></p>'
        "</section>"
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
