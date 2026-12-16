Usá este prompt en un generador de imágenes (ChatGPT, Gemini, Midjourney, etc.). Pedí las dos piezas por separado y descargalas como PNG con fondo transparente:

1) logo_icon.png      → el ícono de la app, 1024×1024
2) logo_wordmark.png  → ícono + nombre "PDFKit" en horizontal

Después pasáselas a Claude Code junto con el prompt v4.

---

PROMPT 1 — APP ICON (logo_icon.png)

Design a modern, friendly app icon for "PDFKit", a desktop app with tools to edit, convert, compress, split and sign PDF files.

- Shape: a rounded square app tile (squircle, like Windows 11 / macOS app icons), centered on a fully transparent background, with about 10% padding around it.
- Tile color: a soft coral-red gradient from #FF6B6B (top-left) to #E5484D (bottom-right).
- Symbol: a simple white document sheet with a rounded folded top-right corner, slightly tilted, with a smaller second sheet peeking behind it to suggest "multiple tools / pages". Optionally a tiny four-point sparkle near the corner to suggest "magic / easy".
- Style: flat, clean, geometric, soft rounded corners everywhere, a very subtle soft shadow under the sheet for depth. Friendly and modern, not corporate.
- No text, no letters, no "PDF" label inside the icon.
- Must stay recognizable at 16×16 pixels: bold simple shapes, high contrast, no thin lines or small details.
- Output: 1024×1024 PNG, transparent background outside the tile.
- Avoid: photorealism, 3D renders, heavy gradients or glow, clip-art look, anything resembling the Adobe Acrobat logo.

---

PROMPT 2 — HORIZONTAL LOGO (logo_wordmark.png)

Create a horizontal logo for "PDFKit" using the same app icon as above on the left, followed by the word "PDFKit" on the right.

- Typography: a friendly, modern, rounded geometric sans-serif (similar to Plus Jakarta Sans or Nunito), semibold.
- Colors: "PDF" in dark charcoal #1F2330 and "Kit" in coral red #E5484D.
- The icon height matches the text cap height ×1.6, with comfortable spacing between icon and text.
- Designed for light/white backgrounds.
- Output: wide PNG (about 1600×500), transparent background, the logo centered with a little padding.
- Avoid: effects, shadows on the text, outlines, taglines or extra text.
