Follow-up to 1.3.5. In your own investigation you found the most likely cause of "the text disappears" but did not fix it:

- After opening a PDF, the first double click sometimes only SELECTS the text and does not open the inline editor (the window/canvas didn't have keyboard focus yet). My log shows 6 double clicks in a row with no confirmed edit.
- When that happens, what I type goes to the canvas, and Supr (and possibly Backspace) on the canvas DELETES the whole selected element. From my point of view: I "edit", correct a letter, press Enter, and the line is gone.

Fix this, update the obsolete test, bump to version 1.3.6, rebuild exe + installer, copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\.

## Required behavior

1. Focus: clicking anywhere on the canvas gives it keyboard focus immediately (focus_force on the canvas when the window is active; when the window is not active, the first click activates the window AND is still processed as a normal click). Double click must ALWAYS open the inline editor on the first try, regardless of previous focus. When the editor opens, it gets focus with focus_force and the caret at the clicked position.
2. Typing on a selected text: if a text element is selected (not in edit mode) and I type a printable character, open the inline editor on that element and insert the character at the end (PowerPoint/Figma behavior). Typing must never be lost or sent to the canvas.
3. Backspace on a selected text (not in edit mode): open the inline editor with the caret at the end and delete the last character — it must NOT delete the whole element.
4. Supr on a selected ORIGINAL text of the PDF: do not delete immediately. Delete it and show a toast "Texto eliminado — Deshacer" (5 s, with an Undo button, Ctrl+Z also works). For elements I added (text, images, shapes, signatures), Supr deletes directly, also with the Undo toast.
5. Any whole-element deletion is written to the editor log with the trigger (key, button, menu) so it can be traced.
6. Keep everything from 1.3.5 (atomic edits, verification, error toasts, errores.log).

## Tests

- GUI test: open a PDF and immediately double click a line without any prior click → editor opens on the first try (also with the window initially unfocused).
- Select a line, type "x" → editor opens with "x" appended; Enter → text present.
- Select a line, Backspace → only the last character is removed.
- Select an original line, Supr → removed, toast shown, Undo restores it exactly (same font, position).
- Run these in the built exe too via tools/release_check.py.
- Update gui_editsign_test to the current categories/structure (it is obsolete, not a regression) so the whole suite passes again.
- Run all existing suites.

## Build

1. build.bat (Python 3.11 explicitly).
2. installer.iss version 1.3.6, compile with ISCC.exe.
3. Do NOT run the silent uninstall test.
4. Run tools/release_check.py against dist\PDFKit.exe with the three PDFs.
5. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\.

From now on, don't open my personal PDFs without asking me first; use copies only after I confirm.
