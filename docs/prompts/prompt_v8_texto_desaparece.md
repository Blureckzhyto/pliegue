Regression in version 1.3.4 (installed from PDFKit_Setup.exe): in "Editar PDF", when I edit a text and press Enter to confirm, the text DISAPPEARS from the page. Fix it, bump to version 1.3.5, rebuild the exe and installer, and copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\ at the end.

## Diagnose first

1. Reproduce with "portada de emi_unido.pdf" (line "CARRERA: …") AND with another PDF that does not use Form XObjects, in BOTH the source version and the INSTALLED/FROZEN exe. The previous tests only ran from source; the bug may only happen in the exe.
2. Read the font decision log %LOCALAPPDATA%\PDFKit\logs\fuentes.log on my machine and any exception logs from my real session to see what failed.
3. Strong suspects:
   - Something missing in the PyInstaller bundle: fontTools submodules used to pin the variable font weight (fontTools.varLib.instancer, fontTools.subset, etc.), the assets/fonts/library path not resolved through sys._MEIPASS, or the font cache folder not writable. Add --collect-submodules fontTools / hidden imports as needed and resolve every path through the asset helper.
   - An exception during re-insertion that is swallowed: the original text is already hidden/redacted in the preview, the new text never gets drawn, and no error is shown.
   - The overlay that hides the original while editing is not removed / the preview is not re-rendered after commit.
   - Enter handling in "Línea" vs "Párrafo" mode (Enter vs Ctrl+Enter) committing an empty string.

## Required behavior

- An edit is atomic: either the new text is rendered correctly, or the original stays exactly as it was. Never leave the area empty.
- If anything fails while applying an edit, roll back to the original text, show a clear error toast ("No se pudo aplicar la edición: <motivo>") and write the full traceback to %LOCALAPPDATA%\PDFKit\logs\errores.log. No silent exceptions anywhere in the editor.
- Pressing Enter with an empty text should ask "¿Eliminar este texto?" instead of deleting silently.
- After confirming, the preview must show the new text immediately, and saving must produce the same result.

## Tests

- Add an automated test that runs against the BUILT exe (or the frozen bundle) and performs a real edit + save on both test PDFs, then re-extracts the text to check it is present with the right font. This test must be part of the release checklist from now on.
- Test that a forced failure during re-insertion leaves the original text intact and shows the error.
- Run all existing suites and fix anything that breaks.

## Build

1. build.bat (Python 3.11 explicitly) with any new hidden imports.
2. installer.iss version 1.3.5, compile with ISCC.exe.
3. Do NOT run the silent uninstall test.
4. Verify the exe launches AND run the frozen edit test above.
5. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\, replacing the previous one.

Report the exact cause and why the previous tests didn't catch it.
