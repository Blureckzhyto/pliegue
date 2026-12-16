Pliegue 1.4.1: make "Editar PDF" handle text that no longer fits, like a word processor. Then publish the update to GitHub and prepare the Microsoft Store package.

Don't open my personal PDFs without asking me first; use generated test documents.

---

## THE PROBLEM

The text editor works much better now, but when I add more text than fits on the line (e.g. the line fits 100 words and I type 120), the edit is cancelled because it doesn't fit. A normal editor would wrap the extra text onto the next line and push the content below further down. Right now, if the original layout has no room, I simply can't make the text continue downward.

First, reproduce it and find exactly where the edit is rejected (most likely insert_htmlbox / TextWriter returning "doesn't fit", and then the 1.3.5 verification rolling the edit back). The rollback is correct as a safety net, but "doesn't fit" must no longer be an error: it must trigger reflow.

---

## REQUIRED BEHAVIOR

### 1. Wrap instead of cancelling
- When the edited text is wider than the available width, wrap it onto additional lines at word boundaries (hyphenate only very long words that don't fit on a line by themselves).
- Available width = the width of the paragraph/text column the text belongs to (detect the block's left and right edges from the surrounding lines of the same block, not just the bbox of the edited line). For a single short line with nothing around it, use the page's text column (from the left margin to the right margin used by the rest of the page).
- Keep the original font, size, color, alignment (including justified text) and line spacing (measure the real baseline-to-baseline distance of the block; fall back to 1.2 × size).
- This works in both "Línea" and "Párrafo" modes. In "Línea" mode, the edited line becomes a small paragraph when it wraps.
- The inline editor must also wrap visually while I type (show the text wrapping inside the block width, growing downward), so I can see what will happen before confirming.

### 2. Push the content below down
When the edited text needs N extra lines (extra height = N × line spacing), everything below it in the same column moves down by that amount, keeping its exact appearance:
- Text, images, vector graphics (lines, table borders, shapes, backgrounds) and annotations below the paragraph must move together, unchanged.
- Suggested technique (evaluate it, use something better if you find it): rebuild the page by placing the original page content in two clipped pieces with show_pdf_page: the part above the edited paragraph in its place, and the part below it shifted down by the extra height. Then write the new paragraph text in the gap. This preserves fonts, vectors and images exactly. Make sure the moved text stays selectable/searchable and editable later in Pliegue (the editor already supports text inside Form XObjects).
- Multi-column layouts: only shift the column the paragraph belongs to (detect columns from the x-ranges of text blocks). Content in other columns stays where it is.
- Content that is beside the paragraph (e.g. an image to the right that starts above it) must not be cut in half: if a piece of content crosses the split line, move it as a whole or keep it fixed, whichever keeps it intact, and explain the rule in the code.
- Shrinking: if the new text is shorter and uses fewer lines, the content below may move up to close the gap (only if the user enables "Ajustar contenido de abajo" — see below); by default leave it in place.

### 3. When it doesn't fit on the page anymore
If pushing content down would go past the bottom margin of the page, show a dialog before applying, with these options:
- "Pasar el sobrante a una página nueva" (default): content that no longer fits continues at the top of a new page inserted right after, keeping the same margins. Don't split a line of text in half; move whole lines (and whole images/tables rows if possible).
- "Reducir un poco el tamaño de letra del párrafo": shrink only the edited paragraph's font size, down to at most 85 % of the original, until it fits. Show the resulting size.
- "Reducir el interlineado del párrafo": tighten line spacing down to 1.0 × size.
- "Cancelar".
The preview shows the result before I confirm.

### 4. Controls and feedback
- In the properties bar add a toggle "Desplazar contenido de abajo" (on by default) and "Ajustar contenido de abajo" for the shrinking case (off by default).
- A small status message after applying: "El texto ocupa 2 líneas más; el contenido de abajo se desplazó 28 pt." or "Se creó la página 4 con el contenido sobrante.".
- Undo/redo must revert the whole operation in one step (text + moved content + new page).
- Never cancel an edit silently. If something really fails, keep the 1.3.5 behavior (roll back + clear error + errores.log).

---

## TESTS (add to tests/ and to tools/release_check.py where it makes sense)

Generate test PDFs with ReportLab: a single-column page with paragraphs, a heading, an image and a table below; a two-column page; a page that is almost full; a page with justified text; and the Montserrat subset-in-Form-XObject portada fixture.

- Typing 120 words into a line that fits 100 → text wraps onto new lines with the same font/size/color/alignment; nothing is cancelled.
- Content below (text, image, table borders) moves down by exactly the extra height (±0.5 pt), pixel-identical except for the offset (compare renders of the moved region).
- Moved text is still extractable with the same font names and still editable in Pliegue.
- Two-column page: only the paragraph's column moves.
- Almost-full page: the dialog appears; "página nueva" creates the next page with the overflow, no line is split; "reducir tamaño" stays ≥ 85 %; "cancelar" leaves the page untouched.
- Shorter text with "Ajustar contenido de abajo" off → content stays; on → it moves up.
- Undo/redo restores the exact original page (compare content and renders).
- GUI test with real keys: open the editor, type past the end of the line, see the editor grow downward, press Enter, check the result.
- Run all existing suites (source and --exe) and release_check.

---

## ALSO IN 1.4.1
- In "Acerca de", change "Pliegue (antes PDFKit)" to just "Pliegue". Keep the data migration code from PDFKit (core/paths.py) and the installer cleanup as they are.
- CHANGELOG: add 1.4.1 (ES/EN): "Editar PDF: el texto que no cabe pasa al renglón siguiente y desplaza el contenido de abajo (o continúa en una página nueva)."

---

## RELEASE
1. Build (build.bat with Python 3.11), run all suites from source and inside the exe, and release_check.
2. Bump the version to 1.4.1 everywhere (app, installer.iss, MSIX version 1.4.1.0, docs/version.json via release.py).
3. Test the installer upgrade 1.4.0 → 1.4.1 with the separate test AppId (never on my installed copy).
4. GitHub: ask me before publishing; then publish release v1.4.1 with tools/release.py (Pliegue_Setup.exe + the PDFKit_Setup.exe copy + SHA256SUMS.txt) and verify the website shows 1.4.1 and the downloads match.
5. Microsoft Store: build the unsigned MSIX (tools/build_msix.py) with version 1.4.1.0, run the packaged tests and WACK as before (ask me for the UAC prompt and the test certificate step, and remind me to remove the certificate afterwards). Put Pliegue_1.4.1.0_x64.msix on my Desktop. Don't submit it: I'll do the Partner Center update with Claude. Also give me the "Novedades de esta versión" text in Spanish and English (short, no mention of PDFKit, no product names of other apps).
6. Copy Pliegue_Setup.exe to my Desktop.

Report: the cause of the cancellation, how reflow and pushing content down work, the test results, and anything that couldn't be done exactly as asked.
