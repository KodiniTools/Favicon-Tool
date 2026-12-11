import { beforeAll, expect, it, vi } from 'vitest'
import { connectToolTheme } from '../lib/toolTheme'

const root = document.documentElement

beforeAll(() => {
  localStorage.clear()
  localStorage.setItem('favicon-theme-mode', 'auto')
  root.dataset.theme = 'light'
  connectToolTheme()
})

it('folgt dem Theme-Umschalter der globalen Navigation', async () => {
  expect(document.body.classList.contains('light-theme')).toBe(true)
  // Die frühere Auswahl „System“ des Werkzeugkopfs wird aufgeräumt
  expect(localStorage.getItem('favicon-theme-mode')).toBeNull()

  // Die Navigation setzt data-theme und speichert selbst
  root.dataset.theme = 'dark'
  await Promise.resolve()
  expect(document.body.classList.contains('light-theme')).toBe(false)

  root.dataset.theme = 'light'
  await Promise.resolve()
  expect(document.body.classList.contains('light-theme')).toBe(true)
})

it('übernimmt einen Wechsel aus einem anderen Tab, ohne zurückzuschreiben', async () => {
  root.dataset.theme = 'light'
  localStorage.setItem('theme', 'dark')
  const setItem = vi.spyOn(Storage.prototype, 'setItem')
  window.dispatchEvent(new StorageEvent('storage', { key: 'theme', newValue: 'dark' }))
  await Promise.resolve()

  expect(root.dataset.theme).toBe('dark')
  expect(document.body.classList.contains('light-theme')).toBe(false)
  expect(setItem).not.toHaveBeenCalled()

  // Fremde Schlüssel und ungültige Werte ändern nichts
  localStorage.setItem('theme', 'bunt')
  window.dispatchEvent(new StorageEvent('storage', { key: 'theme', newValue: 'bunt' }))
  window.dispatchEvent(new StorageEvent('storage', { key: 'locale', newValue: 'en' }))
  expect(root.dataset.theme).toBe('dark')
  setItem.mockRestore()
})
