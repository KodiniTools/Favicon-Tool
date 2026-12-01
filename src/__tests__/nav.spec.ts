import { describe, expect, it } from 'vitest'
import { NAV_MESSAGES, translateNav } from '@/lib/nav'

describe('Texte der globalen Navigation', () => {
  it('verwendet die aktuellen Werkzeugnamen (wie partials/nav.html)', () => {
    expect(NAV_MESSAGES.de['nav.mp3Converter']).toBe('MP3-Konverter')
    expect(NAV_MESSAGES.de['nav.playlistConverter']).toBe('Wiedergabelisten-Konverter')
    expect(NAV_MESSAGES.de['nav.faviconConverter']).toBe('Favicon-Generator')
    expect(NAV_MESSAGES.de['aria.menuClose']).toBe('Menü schließen')
    expect(NAV_MESSAGES.en['nav.playlistConverter']).toBe('Audio Playlist Converter')
    expect(NAV_MESSAGES.en['nav.audioCutter']).toBe('Audio Cutter')
    expect(JSON.stringify(NAV_MESSAGES)).not.toMatch(/WebM|schliessen|Wiedergabeliste /)
  })

  it('hat in beiden Sprachen dieselben Schlüssel', () => {
    expect(Object.keys(NAV_MESSAGES.en).sort()).toEqual(Object.keys(NAV_MESSAGES.de).sort())
  })

  it('übersetzt neue Einträge und markiert den Sprachknopf', () => {
    document.body.innerHTML = `<nav class="global-nav">
      <a data-i18n="nav.audioCutter">Audio-Schneider</a>
      <a data-i18n="nav.playlistConverter">Wiedergabelisten-Konverter</a>
      <button class="global-nav-lang-btn" data-lang="de">DE</button>
      <button class="global-nav-lang-btn" data-lang="en">EN</button></nav>`
    translateNav('en')
    expect(document.querySelector('[data-i18n="nav.audioCutter"]')?.textContent).toBe(
      'Audio Cutter'
    )
    expect(document.querySelector('[data-i18n="nav.playlistConverter"]')?.textContent).toBe(
      'Audio Playlist Converter'
    )
    expect(document.querySelector('[data-lang="en"]')?.classList.contains('active')).toBe(true)
  })
})
