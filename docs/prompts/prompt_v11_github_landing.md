Publish PDFKit as an open-source project on GitHub, with a download landing page (GitHub Pages) and the installer in GitHub Releases. Work step by step and ask me before any irreversible or public action (creating the repo, pushing, publishing the release, enabling Pages).

Decisions already made:
- Open source under AGPL-3.0 (required because the app bundles PyMuPDF, AGPL, and Poppler, GPL).
- Landing page in Spanish AND English, with a language switcher.
- Free hosting: GitHub Pages for the site, GitHub Releases for PDFKit_Setup.exe (210 MB, under the 2 GB limit).

---

## 1. GITHUB ACCESS

- Check if git and the GitHub CLI (gh) are installed; install gh if needed (winget install GitHub.cli).
- If gh is not authenticated, ask me to run `gh auth login` myself in a terminal (I'll do the browser login). Do not handle my password or tokens.
- Use my GitHub noreply email for commits (gh api user → id + login → <id>+<login>@users.noreply.github.com), not my personal email.

---

## 2. PREPARE A CLEAN PUBLIC REPOSITORY

Before anything is published, audit the project and make sure NOTHING personal or heavy goes public:
- No personal PDFs or copies of them (e.g. "portada de emi_unido.pdf", "MAIVOX constancias.pdf"), no screenshots that show them, no logs, no settings.json, no caches.
- No build outputs: dist/, build/, installer output, the old 1.3.6 exe in tests/_capturas, *.spec leftovers if not needed.
- Remove hardcoded personal paths (C:\Users\blure\..., OneDrive\Escritorio) from scripts: make them parameters or use %USERPROFILE%/Desktop detection. The tests that used my PDFs must use generated fixtures instead, or be skipped when the file is not present.
- Bundled third-party binaries (assets/poppler, assets/tesseract, assets/weasyprint, assets/fonts/library): do not commit them to git. Add a script tools/fetch_assets.py that downloads them from their official sources (same versions as now) with checksum verification, and document it in the README. The build must still work from a fresh clone: clone → fetch_assets → pip install -r requirements.txt → build.bat.
- Write a proper .gitignore.
- Start a fresh git history (do not include previous local experiments).
- Show me the final list of files that will be committed and the total size before pushing.

Licensing:
- LICENSE: AGPL-3.0 full text. Copyright holder: my GitHub username.
- THIRD_PARTY_LICENSES.md: every bundled component with its license and source URL (PyMuPDF AGPL, Poppler GPL, Tesseract Apache-2.0, WeasyPrint BSD, the 30 OFL/Apache fonts, Lucide/Tabler icons, Dancing Script OFL, camelot MIT, pikepdf MPL-2.0, pdf2docx, python-pptx, openpyxl, reportlab, Pillow, pillow-heif, customtkinter, tkinterdnd2, etc.). Check each real license, don't guess.
- Include the license files inside the installed app too (a "Licencias" folder) and add an "Acerca de" dialog in the app (version, AGPL notice, link to the source code repo, third-party licenses). This is required by the AGPL for distributed binaries.

Repository name: check availability. Suggested "pdfkit-desktop" (plain "PDFKit" collides with Apple's PDFKit framework and the PDFKit JS library). Ask me before creating it.

README.md (bilingual, Spanish first): what it is, screenshots, features list, download link, system requirements (Windows 10/11 64-bit), privacy statement (everything works offline, files never leave the computer — verify this is true: no telemetry, no network calls except the optional URL input in HTML a PDF), how to build from source, license.

---

## 3. LANDING PAGE (docs/ folder, served by GitHub Pages)

A single static page, no frameworks needed (plain HTML/CSS/JS), fast and responsive. Same visual identity as the app: Plus Jakarta Sans (self-hosted, OFL), soft light style with the coral red accent, logo_wordmark.png / logo_icon.png, light and dark mode (prefers-color-scheme + toggle).

Sections:
1. Hero: logo, headline ("Todas tus herramientas PDF, sin internet" / "All your PDF tools, offline"), short subtitle, big download button, version + size + "Windows 10/11", small "Código abierto · Gratis · Sin anuncios".
2. Screenshots: real screenshots of the app (home in light and dark, editor, split by size). Generate them from the app with generated sample documents — never with my personal files.
3. Features grid grouped by the app's categories (Ordenar, Optimizar, Convertir a PDF, Convertir desde PDF, Editar, Seguridad, Imágenes) with the same icons.
4. Privacy: "Tus archivos nunca salen de tu computadora".
5. Installation help, including the Windows SmartScreen warning: because the installer is not code-signed, Windows may show "Windows protegió su PC" → "Más información" → "Ejecutar de todas formas". Explain it honestly and briefly, with a screenshot-style illustration.
6. FAQ (is it free, does it need internet, which Windows versions, how to uninstall, where is the source code).
7. Footer: GitHub repo link, license (AGPL-3.0), third-party licenses, version.

Technical:
- Download button URL: https://github.com/<user>/<repo>/releases/latest/download/PDFKit_Setup.exe (always points to the newest release). Show the version and size read from a small docs/version.json that the release script updates.
- Language switcher ES/EN: detect browser language on first visit, remember the choice in localStorage (wrapped in try/catch), all strings in a JS dictionary or two pages (index.html, en/index.html) — your choice, but keep it simple and SEO-friendly (lang attribute, hreflang).
- Meta tags: title, description, Open Graph + Twitter card image (1200x630 generated from the logo), favicon from logo_icon.png.
- No analytics, no trackers, no external CDNs (consistent with the privacy promise).
- Accessibility: proper contrast (the same AA-safe button red as the app), alt texts, keyboard focus styles, semantic HTML.
- Test it locally (python -m http.server) and take screenshots at desktop and mobile widths in both languages and both themes before publishing.

---

## 4. RELEASE v1.3.7

- tools/release.py that: builds (or uses the existing build), computes SHA-256 of PDFKit_Setup.exe, updates docs/version.json, creates a git tag v1.3.7 and a GitHub release with gh (bilingual release notes from the changelog), uploads PDFKit_Setup.exe and a SHA256SUMS.txt.
- Add a CHANGELOG.md summarizing versions 1.0 → 1.3.7 (short, user-facing).
- Ask me before publishing the release.

---

## 5. PUBLISH

After my OK at each step: create the public repo, push, publish the release, enable GitHub Pages from the docs/ folder on main, wait for the deployment and verify:
- The page loads at https://<user>.github.io/<repo>/ in both languages and themes.
- The download button downloads the real installer and the SHA-256 matches.
- Links to the repo, license and third-party licenses work.

Report the final URLs (page, repo, release).
