import { createPinia } from 'pinia'
import { createApp } from 'vue'
import App from './App.vue'
import { createAppI18n } from './i18n'
import { connectToolTheme } from './lib/toolTheme'
import { translateNav } from './lib/nav'
// Design-Tokens v2 (--ds-*), Kopie aus KodiniTools/Collage-Maker src/design-system/tokens-v2.css
import '../static/design-system/tokens-v2.css'
import './styles/base.css'
import './styles/controls.css'
import './styles/stage1.css'
import './styles/stage2-header.css'
// Konsolen-Look (Editor, FAQ, Werkzeugkopf) zuletzt, damit er die früheren Etappen überlagert
import './styles/console.css'

const theme = document.querySelector<HTMLSelectElement>('#favicon-theme')
connectToolTheme(theme)

const view = document.getElementById('favicon-view')
// Serverseitige Seiten ohne Vue: Landingpage (/) und FAQ (/faq)
const landing = view?.querySelector<HTMLElement>('.favicon-landing, .favicon-faq')
if (view && !landing) {
  createApp(App).use(createPinia()).use(createAppI18n()).mount(view)
}

/** Texte und Ziele des Werkzeugkopfs je Sprache (wie COPY["nav"] in landing.py). */
const TOOL_LINKS: Record<
  'de' | 'en',
  Record<string, { href: string; label: string; aria?: string }>
> = {
  de: {
    overview: { href: './?lang=de', label: 'Übersicht' },
    editor: { href: './app?lang=de', label: 'Favicon-Editor' },
    faq: { href: './faq?lang=de', label: 'FAQ' },
    blog: {
      href: 'https://kodinitools.com/blog/',
      label: 'Blog',
      aria: 'Blog (öffnet in neuem Tab)',
    },
  },
  en: {
    overview: { href: './?lang=en', label: 'Overview' },
    editor: { href: './app?lang=en', label: 'Favicon editor' },
    faq: { href: './faq?lang=en', label: 'FAQ' },
    blog: {
      href: 'https://kodinitools.com/en/blog/',
      label: 'Blog',
      aria: 'Blog (opens in a new tab)',
    },
  },
}

function updateLanguage() {
  const lang = document.documentElement.lang === 'en' ? 'en' : 'de'
  if (landing && landing.lang !== lang) {
    const url = new URL(location.href)
    url.searchParams.set('lang', lang)
    location.replace(url.href)
    return
  }
  const themeLabel = document.querySelector('[data-favicon-theme-label]')
  if (theme && themeLabel) {
    themeLabel.textContent = lang === 'en' ? 'Theme' : 'Design'
    const labels = lang === 'en' ? ['System', 'Light', 'Dark'] : ['System', 'Hell', 'Dunkel']
    for (const [index, option] of Array.from(theme.options).entries()) {
      option.textContent = labels[index] ?? option.textContent
    }
  }
  for (const link of document.querySelectorAll<HTMLAnchorElement>('[data-favicon-link]')) {
    const entry = TOOL_LINKS[lang][link.dataset.faviconLink ?? '']
    if (!entry) continue
    link.href = entry.href
    // Beim Blog-Link nur den Text ersetzen, das Symbol für „extern“ bleibt erhalten
    const text = link.querySelector('span') ?? link
    text.textContent = entry.label
    if (entry.aria) link.setAttribute('aria-label', entry.aria)
  }
}

if (landing) {
  translateNav(landing.lang === 'en' ? 'en' : 'de')

  window.addEventListener('locale-changed', (event) => {
    const next = (event as CustomEvent<{ locale?: string }>).detail?.locale
    if (next === 'en' || next === 'de') document.documentElement.lang = next
  })
  document.addEventListener('click', (event) => {
    const target = (event.target as Element | null)?.closest('.global-nav-lang-btn[data-lang]')
    const next = target?.getAttribute('data-lang')
    if (next === 'en' || next === 'de') document.documentElement.lang = next
  })
}

new MutationObserver(updateLanguage).observe(document.documentElement, {
  attributeFilter: ['lang'],
})
updateLanguage()
