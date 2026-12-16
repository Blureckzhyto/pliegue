The "Editar PDF" font problem is still there. Fix it for real this time, bump to version 1.3.4, rebuild the exe and installer, and copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\ at the end.

## Real case to reproduce (use this file, not only synthetic tests)

File: "portada de emi_unido.pdf" (probably in C:\Users\blure\Downloads — if you can't find it, ask me for it).
Page 1, line "CARRERA: INGENIERÍA EN SISTEMAS COMPUTACIONALES", font Montserrat-Bold, 14.14 pt, all caps, embedded as a SUBSET.

What happens:
1. I double click the line and edit it. While editing, the inline box shows Montserrat correctly (good), BUT the box is misaligned: it starts ~20 px to the left of the original text and is wider than the line.
2. I typed lowercase letters ("Sis"). The bar shows: "La fuente original (Montserrat-Bold) no incluye: i s — al guardar te preguntaré qué hacer".
3. When I confirm the edit, the WHOLE line is immediately rendered in the preview with a SERIF font (looks like Times), not bold sans. So the original font is lost even before saving and before any dialog — exactly what must never happen. A geometric bold sans font should never be replaced by Times.

## Root causes to fix

### A. Missing glyphs → the whole line falls back to a default serif
- The subset embedded in the PDF only contains the uppercase glyphs used in the document. That's expected. The fix is to find the FULL font, not to fall back to a generic one.
- Find the font in this order:
  1. Embedded font, if it has every glyph needed.
  2. Fonts installed on Windows, in BOTH folders: C:\Windows\Fonts AND the per-user folder %LOCALAPPDATA%\Microsoft\Windows\Fonts (user-installed fonts live there and are probably being ignored). Match by family name (strip subset prefix "ABCDEF+", normalize "Montserrat-Bold" / "Montserrat Bold" / "Montserrat,Bold"), and by weight/style. Read the real family/weight from each font file's name table (fontTools), don't rely on file names. Build this index once and cache it.
  3. A bundled library of popular free (OFL/Apache) fonts shipped with the app in assets/fonts/library/, used when the font isn't installed. Include at least: Montserrat, Roboto, Open Sans, Lato, Poppins, Raleway, Oswald, Inter, Nunito, Source Sans 3, Noto Sans, Noto Serif, Merriweather, Playfair Display, Lora, PT Sans, Ubuntu, Work Sans, Rubik, Fira Sans, Barlow, DM Sans, Mulish, Quicksand, EB Garamond, plus the metric-compatible families Arimo (Arial), Tinos (Times New Roman), Cousine (Courier New), Carlito (Calibri), Caladea (Cambria). Prefer variable fonts to keep size down; keep the total under ~40 MB and include the license files.
  4. Only if none of the above matches: a SIMILAR font chosen by classification, never a hardcoded default. Classify the original using the PDF font descriptor (/Flags serif/fixed-pitch/italic, /FontWeight, /StemV, Panose if present) and name keywords. Sans → sans of the same weight (geometric sans like Montserrat → Poppins/DM Sans), serif → Tinos/Noto Serif, mono → Cousine. Weight and italic must match (bold stays bold).
- Whatever font is chosen, use the SAME font for the canvas preview, the inline editor and the saved PDF, so what I see is what gets saved.
- Find and remove whatever code path currently defaults to a serif (e.g. PyMuPDF's "tiro"/Times-Roman or a missing fontfile argument in insert_text / insert_htmlbox / TextWriter). Log every font decision.

### B. Substitution must never be silent, not even in the preview
- If step 1–3 find the real font (same family + weight), use it with no dialog.
- If only step 4 is possible, the preview must keep showing the original text until I answer the dialog, then show the substitute I accepted. The dialog must show the actual substitute name and a small preview of the text in both fonts.
- Unchanged spans in the same line must stay exactly as they are in the PDF (do not re-render the whole line if only part changed).

### C. Inline editor alignment
- The inline edit box must sit exactly on top of the original text: same left x, same baseline, same size at every zoom level. Remove internal padding/borders/highlight of the entry widget (padx/pady 0, bd 0, highlightthickness 0) and account for the canvas scroll offset and zoom.
- The box should grow with the text, not start wider than the line.
- Keep the selection rectangle aligned too (the old rectangle and the new one should not both be visible).

## Tests (add to the suite)
Using "portada de emi_unido.pdf" plus a synthetic PDF with an embedded uppercase-only subset of Montserrat-Bold:
- Edit the line adding lowercase letters → with Montserrat bundled, the saved span re-extracts as Montserrat Bold, same size (14.14), same color, same baseline, no dialog shown.
- Same test with Montserrat removed from the library and not installed → the dialog appears, the preview keeps the original until answered, and the substitute offered is a bold sans (never serif).
- A font installed only in the per-user fonts folder is found.
- Inline editor: left x and baseline of the entry match the original text within 1 px at 50%, 100% and 200% zoom.
- Edit without changes → page untouched.
- Re-check the click behavior: single click selects without moving the view, small jitter is still a click.
Also run all existing suites and fix anything that breaks.

## Build
1. build.bat (Python 3.11 explicitly), adding --add-data for assets/fonts/library.
2. installer.iss version 1.3.4, compile with ISCC.exe.
3. Do NOT run the silent uninstall test. Only verify the exe launches and the installer compiles.
4. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\, replacing the previous one.

Report: the exact cause of the serif fallback, which font was finally used for my file, and before/after screenshots of that line.
