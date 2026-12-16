Expand the existing PDFKit app with a full PDF editing and signing suite. Add these as new tools in the sidebar under a new category "EDITAR & FIRMAR". All UI in Spanish, Nothing style (sharp corners, red accents, Consolas font, #0A0A0A background). All processing in background threads. After all changes, rebuild the exe and installer.

---

CATEGORY: EDITAR & FIRMAR

Add these tools to the sidebar:

---

TOOL 1: Editar PDF

A canvas-based editor. User loads a PDF, navigates pages, and applies edits that are baked into the output PDF using reportlab + pypdf overlay technique.

Editing tools (toolbar across the top):
- TEXTO: click anywhere on the page to place a text box. Options: font size (10/12/14/18/24), color picker (preset: white, black, red, blue, gray), bold toggle
- RESALTAR: draw a transparent yellow/colored rectangle over text
- DIBUJAR: freehand pen tool, color + stroke width selector
- IMAGEN: insert an image file (PNG, JPG) onto the page, draggable and resizable
- REDACTAR: draw a solid black rectangle to permanently black out content (redaction)
- ROTAR: rotate current page 90° CW / CCW
- ELIMINAR PÁGINA: remove current page
- DESHACER: undo last action (per-page stack)

Navigation: previous/next page buttons, page counter "Página X de N"
Page preview: render using pdf2image + bundled Poppler (already in assets/poppler)
Save: bakes all annotations into the PDF using reportlab overlay, saves to output folder

---

TOOL 2: Firmar PDF

Lets the user add a handwritten or typed signature to a PDF page.

Signature input panel:
- Tab 1 — DIBUJAR: a 500x150px canvas where the user draws their signature with the mouse. "Borrar" button to clear.
- Tab 2 — ESCRIBIR: a text input field, font selector (cursive-looking options: "Dancing Script" via Google Fonts fallback or a system cursive font), color picker, size slider
- Tab 3 — IMAGEN: upload a pre-made signature image (transparent PNG recommended)

Placement:
- After creating the signature, the user selects which page to place it on and clicks to position it
- Draggable positioning on a page thumbnail
- Resizable via corner handles

Output: bake the signature onto the selected page as a transparent overlay, save to output folder

---

TOOL 3: Rellenar Formulario PDF

Detect and list all fillable form fields in a PDF (AcroForm). Let the user fill them in via a simple form UI (text inputs, checkboxes, dropdowns mirroring the PDF field types). Use pypdf to write the values back.

If the PDF has no form fields, show a message: "Este PDF no tiene campos de formulario. Podés usar 'Editar PDF' para añadir texto manualmente."

---

TOOL 4: Proteger / Desproteger PDF

Two sub-modes (toggle):

PROTEGER:
- Set an owner password (restricts editing/printing)
- Set a user password (restricts opening)
- Permission checkboxes: Permitir impresión, Permitir copia de texto, Permitir modificaciones
- Use pypdf PdfWriter with encryption (AES-256 if available, RC4-128 fallback)

DESPROTEGER:
- Load a password-protected PDF
- Enter the password
- Save an unlocked copy
- Use pypdf with the provided password

---

TOOL 5: Marca de Agua

Two modes:

TEXTO:
- Watermark text input (e.g. "CONFIDENCIAL", "BORRADOR")
- Font size, opacity slider (10–80%), color picker
- Position: Centro diagonal (default), Centro horizontal, Esquina inferior derecha
- Apply to: Todas las páginas / Rango de páginas

IMAGEN:
- Upload a PNG (ideally with transparency)
- Opacity slider, scale slider
- Same position + page range options

Use reportlab to generate the watermark layer, pypdf to merge it with each page.

---

BUILD:

After implementing all tools:

1. Run build.bat to rebuild dist/PDFKit.exe (it already includes --add-data for assets/poppler and assets/icon.ico)
2. Run ISCC.exe installer.iss to rebuild the installer
3. Copy the new PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\ (replacing the previous one)

Do not change any existing tools or core logic outside of the new features. Do not remove Poppler bundling or the logo.
