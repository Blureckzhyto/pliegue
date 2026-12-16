Prepare Pliegue for the Microsoft Store as an MSIX package. The name "Pliegue" is already reserved in Partner Center (MSIX or PWA app, Store ID 9PB6SBF3HZVN, status "En borrador").

Work locally. Do not submit anything to Partner Center yourself — I will upload the package and fill in the submission; you prepare everything I need and tell me exactly what to paste where.

## 0. Before this
If the GitHub release v1.4.0 is not published yet, publish it now (the Store name is confirmed) following the plan we agreed (Pliegue_Setup.exe + PDFKit_Setup.exe copy, SHA256SUMS.txt, verify the page and the downloads).

## 1. Package identity (I'll give you these values)
I will copy from Partner Center → "Identidad del producto":
- Package/Identity/Name
- Package/Identity/Publisher (CN=…)
- Package/Properties/PublisherDisplayName
If I haven't pasted them yet, ask me for them. Use them exactly; the Store rejects packages whose identity doesn't match.

## 2. Build the MSIX
- Package the existing PyInstaller onedir build (dist\Pliegue\) as a full-trust desktop app (Desktop Bridge): AppxManifest.xml with windows.fullTrustProcess / runFullTrust, TargetDeviceFamily Windows.Desktop (MinVersion Windows 10 1809 or the minimum the app really supports), x64.
- Version 1.4.0.0 (MSIX needs 4 parts, last one 0 for the Store).
- Visual assets generated from logo_icon.png at all required scales (Square44x44Logo incl. targetsize/unplated variants, Square150x150Logo, Wide310x150Logo, StoreLogo, SplashScreen if used), sharp and with the right padding.
- Display name "Pliegue", description in Spanish and English (resources.pri / localized manifest strings if simple; otherwise Spanish default).
- Capabilities: only what is needed (internetClient for "HTML a PDF" with URLs; nothing else). Document why each one is there.
- Tools: makeappx/makepri from the Windows SDK (install the SDK component via winget if missing) or the MSIX Packaging Tool if it's simpler. Add tools/build_msix.py so it's reproducible from build.bat output.

## 3. Make the app MSIX-friendly (check each, fix what's needed)
- Packaged apps get their own AppUserModelID from the package: when running packaged (GetCurrentPackageFullName succeeds), do NOT call SetCurrentProcessExplicitAppUserModelID; keep the current behavior for the classic installer.
- The install folder is read-only: make sure nothing writes next to the exe (caches, logs, font instances, temp files) — everything must go to %LOCALAPPDATA%\Pliegue or %TEMP%.
- Note that %LOCALAPPDATA% writes are redirected per package: the data migration from PDFKit and from the classic Pliegue install should still work or be skipped gracefully. Test it.
- Bundled helper executables (pdftoppm, tesseract, weasyprint) must run from the package folder.
- Private font registration, DPI awareness, dark title bar, drag & drop (tkinterdnd2) must keep working.
- If both the classic installer version and the Store version are installed, they must not break each other (separate data is fine).

## 4. Test locally
- Sign a test copy with a self-signed certificate whose subject equals the Publisher value, install it with Add-AppxPackage (enable developer mode / trust the cert only for testing, and tell me what you changed on my system so I can undo it), launch it from the Start Menu, and run the release checklist against the packaged app (all suites that can run, plus release_check: editor focus/Supr/Undo, PDF a Excel, PDF a JPG with Poppler, OCR, HTML a PDF).
- Run the Windows App Certification Kit (WACK) on the package and fix failures.
- Uninstall the test package and remove the test certificate afterwards.
- The file to upload to the Store is the UNSIGNED .msix (or .msixupload) — the Store signs it. Put it on my Desktop as Pliegue_1.4.0.0_x64.msixupload (or .msix).

## 5. Store listing materials (put them in store_listing/ and on my Desktop)
Prepare, in Spanish and English:
- Short description (≤100 chars) and full description (features by category, privacy/offline, open source AGPL with repo link).
- "What's new" for 1.4.0.
- Feature bullets (up to 20, short).
- Keywords/search terms (up to 7).
- Screenshots: at least 4 real ones, 1920×1080 (16:9), light and dark, generated with sample documents (never my files): home, editor, split by size, conversions.
- Store logos/tiles needed for the listing (e.g. 1:1 300×300 and 2:3 posters if recommended) from the logo.
- Category suggestion (Productivity) and age rating notes (IARC questionnaire answers: no user interaction, no data sharing, unrestricted internet only for URL input).
- Privacy policy: the Store asks for a URL. Add a short bilingual privacy policy page to the website (docs/privacidad.html and docs/en/privacy.html): no data collected, files processed locally, network used only when the user enters a URL in "HTML a PDF". Link it from the footer. Ask me before pushing it.
- Support contact: use the GitHub issues URL of the repo.
- Pricing: free.

## 6. Hand-off
Give me a short checklist in Spanish of exactly what to fill in each Partner Center section (Precios y disponibilidad, Propiedades, Clasificaciones por edades, Paquetes, Descripciones de Store, Opciones de envío), with the text to paste for each field, and which file to upload in "Paquetes".
