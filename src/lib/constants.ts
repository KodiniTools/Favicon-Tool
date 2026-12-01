export const MAX_BYTES = 10 * 1024 * 1024
export const ALLOWED_SIZES = [16, 24, 32, 48, 64, 128, 256] as const
export const DEFAULT_SIZES: readonly number[] = [16, 32, 48, 64]

/** Rastergröße für SVG und Text (Server arbeitet mit max. 512 px, Reserve für Schärfe). */
export const RASTER_SIZE = 1024
/** Wie favicon_core.MASKABLE_CONTENT_RATIO: Quadrat in der Safe Zone (Kreis mit 40 % Radius). */
export const MASKABLE_CONTENT_RATIO = 0.8 / Math.SQRT2

export const FONT_FALLBACK =
  'system-ui, -apple-system, "Segoe UI", Roboto, "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif'

/** Annehmbare Quellformate (wie accept der Dateiauswahl); SVG rastert der Browser selbst. */
export const SOURCE_MIME_TYPES: readonly string[] = [
  'image/png',
  'image/jpeg',
  'image/webp',
  'image/gif',
  'image/bmp',
  'image/x-ms-bmp',
  'image/svg+xml',
]
/** Dateiendungen dazu, für Dateien ohne MIME-Typ (z. B. per Drag-and-drop aus manchen Programmen) */
export const SOURCE_EXTENSIONS = /\.(png|jpe?g|webp|gif|bmp|svg)$/i

/** Antwort-Header von POST package (main.py NOTICE_HEADER): Paket ohne favicon.svg erstellt */
export const NOTICE_HEADER = 'X-Favicon-Notice'
export const NOTICE_SVG_SKIPPED = 'svg-skipped'

export const REQUEST_TIMEOUT_MS = 60_000
export const SNIPPET_TIMEOUT_MS = 10_000
