Three fixes for PDFKit. Bump to version 1.3.1, rebuild the exe and installer, and copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\ at the end. Keep the current UI language style ("tú": "¿Qué quieres hacer hoy…").

---

## 1. SCROLLING — FIX LAG AND MAKE IT FASTER

Problems reported:
- Dragging the scrollbar is laggy/glitchy: the content stutters and takes time to catch up.
- The mouse wheel works smoothly but is far too slow.

Do this for EVERY scrollable area in the app (home grid, sidebar, tool views, results lists, page thumbnails, editor, compare view), ideally through one shared component so the behavior is consistent.

### Diagnose first
Profile what happens on each scroll event while dragging the scrollbar (count callbacks per second, time spent per redraw). Likely causes to check:
- <Configure> handlers or layout recalculation firing on every pixel of scroll.
- Hover/animation callbacks (ui/anim.py) running while scrolling: Enter/Leave events fire on every card that passes under the cursor.
- Images (icons, thumbnails) being re-created or re-scaled during scroll.
- Too many nested frames/widgets inside CTkScrollableFrame.

### Fix
- Coalesce scroll updates: never do more than one redraw per frame (~16 ms). Use a pending flag + after_idle / after(16) instead of redrawing on every event.
- Pause hover effects and animations while the user is scrolling (and for ~150 ms after the last scroll event). No hover color fades should start during a scroll.
- Make sure images are created once and cached; scrolling must never rebuild widgets or images.
- Thumbnail lists (Ordenar páginas, editor, comparar): render thumbnails lazily — only for items near the visible area — and cache them.
- If CTkScrollableFrame itself is the bottleneck, replace it with a lightweight custom scrollable container (single tk.Canvas + inner frame + scrollbar) that keeps the same look.

### Mouse wheel speed
- Windows sends delta = 120 per notch. Scroll about 120 px per notch (roughly 3x faster than now), with a pixel-based increment (set yscrollincrement) instead of the tiny default unit.
- Add light acceleration: fast consecutive notches scroll further.
- Optional smooth wheel scrolling (short ease-out tween), disabled when "Reducir animaciones" is on.
- The wheel must scroll the area under the cursor (not always the main panel), and Shift+wheel scrolls horizontally where applicable.
- Touchpad scrolling must also feel natural (small deltas must not be rounded to zero).

### Verification
Measure before/after: time per scroll redraw and frames while dragging the scrollbar from top to bottom of the home screen and of a 50-page thumbnail list. Dragging must follow the cursor without visible lag. Report the numbers.

---

## 2. DARK MODE

- Add a theme selector with three options: "Claro", "Oscuro", "Sistema" (follows Windows: read HKCU\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize\AppsUseLightTheme). Persist the choice in settings.json. Default: "Sistema".
- Place it as a small, clean control at the bottom of the sidebar (icon sun/moon + dropdown or segmented control).
- Define a full dark palette in ui/theme.py with the same token names as the light one, so every view switches without special cases. Suggested dark palette (soft, not pure black):
    BG_PRIMARY   #16171D   (main panel)
    BG_SECONDARY #1D1F27   (sidebar, cards)
    BG_HOVER     #262935
    BORDER       #2E3140
    TEXT_PRIMARY #ECEDF2
    TEXT_SECONDARY #A3A7B7
    TEXT_MUTED   #6F7385
    ACCENT       #EF5B60   (slightly brighter red for contrast on dark)
    Category tiles: ~18% tint of each category color on dark backgrounds, icon in the full color.
    Status colors (success/warning/error) adjusted for dark backgrounds, keeping WCAG AA contrast for text.
- Dark Windows title bar when in dark mode: DwmSetWindowAttribute(hwnd, 20, 1) (DWMWA_USE_IMMERSIVE_DARK_MODE) via ctypes, and back to light when switching.
- Logo: the icon works on both themes. For the horizontal wordmark, generate a dark-mode variant from the existing logo_wordmark.png where the dark charcoal "PDF" text becomes light (#ECEDF2) and the red stays the same. Pre-render it at 1x and 2x like the light one. Do not redesign the logo.
- Icons in assets/icons: make sure they are visible in dark mode (re-tint or provide light variants).
- Switching theme must apply instantly to the whole app without restarting and without rebuilding views (or rebuild them quickly without losing the user's current state). Use a short cross-fade if animations are enabled.
- Also follow the Windows setting live when "Sistema" is selected (check periodically or on WM_SETTINGCHANGE).
- Check every view in dark mode with screenshots: home, sidebar, all tools, the editor (canvas background, handles, properties bar), compare view, drop zone, progress bar, toasts, dialogs and error messages. Nothing should keep a hardcoded light color.

---

## 3. HOME SCREEN TEXT

Remove the subtitle under the home title ("Unir, dividir, comprimir, convertir, editar y firmar — todo sin conexión: tus archivos nunca salen de esta computadora."). Keep the logo and the title "¿Qué quieres hacer hoy con tus PDF?" and adjust the spacing so it doesn't leave an empty gap.

---

## BUILD AND TESTS

1. Run the existing automated tests (core + GUI end-to-end) and fix anything that breaks. Add GUI tests for: theme switching (light/dark/system) and scrolling on the home screen.
2. Run build.bat (Python 3.11 explicitly).
3. Update installer.iss to version 1.3.1 and compile with ISCC.exe.
4. Do NOT run the silent uninstall test (it would remove the version I have installed). Only verify the built exe launches and the installer compiles.
5. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\, replacing the previous one.

Report briefly what caused the scroll lag, the before/after measurements, and screenshots of dark mode.
