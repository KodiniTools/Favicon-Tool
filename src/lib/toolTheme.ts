type Theme = 'light' | 'dark'

const THEME_KEY = 'theme'
// Frühere Designauswahl „System“ im Werkzeugkopf; der Schlüssel wird beim Start entfernt.
const LEGACY_MODE_KEY = 'favicon-theme-mode'

function readTheme(): Theme | null {
  try {
    const saved = localStorage.getItem(THEME_KEY)
    return saved === 'light' || saved === 'dark' ? saved : null
  } catch {
    return null
  }
}

/**
 * Hält das Werkzeug mit dem Theme-Umschalter der globalen Navigation (SSI-Partial) synchron.
 * Die Navigation setzt `data-theme` auf <html> und speichert die Wahl in localStorage (`theme`);
 * hier folgt die Klasse `light-theme` auf <body>, und ein Wechsel in einem anderen Tab wird
 * übernommen. Geschrieben wird der Speicher nur von der Navigation.
 */
export function connectToolTheme(): void {
  const root = document.documentElement
  const currentTheme = (): Theme => (root.dataset.theme === 'dark' ? 'dark' : 'light')
  const syncBody = (): void => {
    document.body.classList.toggle('light-theme', currentTheme() === 'light')
  }

  try {
    localStorage.removeItem(LEGACY_MODE_KEY)
  } catch {
    // Storage gesperrt
  }

  syncBody()
  new MutationObserver(syncBody).observe(root, { attributeFilter: ['data-theme'] })

  window.addEventListener('storage', (event) => {
    if (event.key !== THEME_KEY) return
    const saved = readTheme()
    if (saved && saved !== currentTheme()) root.dataset.theme = saved
  })
}
