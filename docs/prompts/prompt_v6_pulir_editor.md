Polish the "Editar PDF" tool in PDFKit. It is much better now, but two bugs remain. Fix them, bump to version 1.3.2, rebuild the exe and installer, and copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\ at the end.

If you need a real document to reproduce the problems, ask me for one of my PDFs before guessing.

---

## BUG 1 — CLICKING TEXT MOVES THE VIEW INSTEAD OF SELECTING IT

Sometimes, when I click on a text box (especially one that is already selected), the document view moves/pans instead of selecting the text box and letting me edit it.

Diagnose the exact cause first (log the events: ButtonPress, B1-Motion, ButtonRelease, scroll callbacks and which handler consumed each one). Likely suspects:
- The new shared scroll engine (ui/components/scrolling.py) or the canvas reacting to left-button drag as panning.
- Tiny mouse jitter during a click being treated as a drag (moving the element or panning).
- Creating/focusing the inline edit widget triggering a scroll (see(), focus scrolling, or scrollregion recalculation).
- Hit-testing failing on the edge of the bbox or at certain zoom levels, so the click falls through to the background.

Required behavior:
- Left click on text ALWAYS selects that text box. It never pans the view.
- Double click (or click on an already selected box) enters edit mode with the cursor placed where I clicked.
- A drag only starts after the mouse moves more than 4 px with the button pressed. Below that threshold it is a click.
- Dragging a selected element moves the element, never the view.
- Panning the view only with: scroll bars, mouse wheel, middle-button drag, or Space + left drag. Never with plain left drag.
- Entering edit mode must not change the scroll position or zoom at all.
- Hit-testing must be accurate at every zoom level (50–300%) and include a small tolerance (3 px) around each bbox. Topmost element wins.

---

## BUG 2 — THE FONT CHANGES AFTER EDITING, EVEN IF I DIDN'T CHANGE IT

After editing a text, the saved result uses a different font than the original, even though I never touched the font. The original style must be preserved exactly. The font, size, color, etc. may only change if I explicitly change them in the properties bar.

Diagnose first: for a few real edits, log the original span info (font name, size, flags, color, embedded font xref, subset or not) and what font/size was actually used to re-insert the text, and why.

Required rules:
1. No change, no rewrite: if the text of a unit is identical to the original and its properties were not changed, do NOT redact or re-insert anything. Entering and leaving edit mode without changes must leave the page untouched.
2. Minimal rewrite: only rewrite the spans whose text actually changed. Other spans in the same line or paragraph (e.g. bold words, different fonts, different colors) must stay exactly as they are, untouched in the PDF.
3. Keep the original font. When re-inserting a changed span, use, in this order:
   a. The embedded font from the PDF (doc.extract_font(xref)) if it contains ALL the glyphs needed (check with has_glyph for every character).
   b. If it is a subset missing some glyphs: look for the full version of the same font installed on Windows (strip the subset prefix like "ABCDEF+" from the name, match family + bold/italic in C:\Windows\Fonts).
   c. Only if neither works, a substitute is needed. In that case do NOT apply it silently: show a dialog before saving:
      "La fuente original (<nombre>) no incluye estos caracteres: <lista>. ¿Qué quieres hacer?"
      Options: "Usar fuente similar (<nombre sustituta>)", "Editar el texto", "Cancelar".
4. Preserve everything else from the original span exactly: size (no rounding), color, baseline position, character spacing, word spacing, horizontal scaling, text render mode, and rotation.
5. Moving a text box without editing its text must keep the same font buffer and properties (just a new position).
6. The properties bar must show the real detected font and size of the selected text, and the inline edit widget should display the text with the original font when possible (register the extracted font privately for display with AddFontResourceExW FR_PRIVATE from a temp file), so what I see while editing matches the result.
7. Font, size and color only change when I change them explicitly in the properties bar.

---

## TESTS

Add automated tests with PDFs that use: a standard font (Helvetica/Times), an embedded full TrueType font, an embedded SUBSET font, and a line with mixed fonts (regular + bold + another color). For each:
- Enter and exit edit mode without changes → the page content is unchanged (same fonts, same text, same positions).
- Change one word → only that span is rewritten; re-extracted font name (ignoring subset prefix), size, color and baseline are identical to the original; other spans in the line are untouched.
- Change a word adding a character missing from the subset font → the full system font is used if available; otherwise the substitution dialog appears and nothing is substituted without confirmation.
- Move a text box → same font and size, new position only.
- Click tests at 50%, 100% and 200% zoom: single click selects, click with 2 px jitter is still a click (no pan, no move), double click enters edit mode with no change to the scroll position.

Also run the existing core and GUI test suites and fix anything that breaks.

---

## BUILD

1. Run build.bat (Python 3.11 explicitly).
2. Update installer.iss to version 1.3.2 and compile with ISCC.exe.
3. Do NOT run the silent uninstall test (it would remove my installed version). Only verify the exe launches and the installer compiles.
4. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\, replacing the previous one.

Report briefly what caused each bug and how it was fixed.
