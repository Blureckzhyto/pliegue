Rename the app from "PDFKit" to "Pliegue" everywhere (app, installer, repository, landing page, docs), as version 1.4.0.

Do all the work locally first. Ask me before every public action (renaming the GitHub repo, pushing, publishing the release, any Pages change), as before. I am reserving the name "Pliegue" in the Microsoft Store Partner Center in parallel; don't publish the release until I confirm the reservation worked (if "Pliegue" is taken I may use "Pliegue PDF" as the Store listing name — the app itself stays "Pliegue").

## New logo
I will provide a new assets/logo_wordmark.png ("Pliegue" wordmark, transparent background). The icon (logo_icon.png / icon.ico) stays the same. If the new wordmark is not in the project, stop and ask me for it.
- Regenerate the dark-mode wordmark variant (dark text → #ECEDF2, red unchanged) and the 1x/2x pre-rendered sizes, like before.
- Regenerate the splash image ("Cargando…") with the new wordmark.
- Regenerate the landing page logo, favicon set and the 1200×630 social image with the new name.

## App
- Every user-visible "PDFKit" → "Pliegue": window title, sidebar, home, splash, "Acerca de", toasts, dialogs, error messages, file dialogs, tooltips, README of the app, Licencias folder notes.
- Executable: Pliegue.exe (dist\Pliegue\Pliegue.exe). Installer output: Pliegue_Setup.exe.
- AppUserModelID: change to "Pliegue.App". Note: this unpins the old taskbar pin; the installer should create the new shortcuts, and the release notes should tell users to re-pin.
- User data: move %LOCALAPPDATA%\PDFKit to %LOCALAPPDATA%\Pliegue on first run (settings.json, caches, logs). Copy, verify, then delete the old folder. Keep working if the old folder doesn't exist.
- Internal Python package names (core/, ui/) and code identifiers don't need renaming; only user-visible text, file names and paths.
- The "Acerca de" dialog should say "Pliegue (antes PDFKit)" for a couple of versions so users recognize it.

## Installer (installer.iss)
- AppName "Pliegue", publisher my GitHub username, new icon/name in shortcuts, Start Menu group "Pliegue", install dir {autopf}\Pliegue.
- KEEP THE SAME AppId GUID as PDFKit, so 1.4.0 installs as an upgrade over PDFKit 1.3.x, with a single entry in "Agregar o quitar programas" now called "Pliegue".
- On upgrade, remove the old {autopf}\PDFKit folder and the old PDFKit Desktop/Start Menu shortcuts.
- Test the upgrade PDFKit 1.3.7 → Pliegue 1.4.0 with the separate test AppId (never on my installed copy): files moved, one uninstall entry named Pliegue, old shortcuts removed, new ones work with the right icon, settings migrated, uninstall leaves no trace.

## Repository and website
- Rename the repo Blureckzhyto/pdfkit-desktop → Blureckzhyto/pliegue (GitHub redirects git and web URLs automatically, but NOT the GitHub Pages URL).
- Update everything to the new names and URLs: README (ES/EN), BUILDING.md, CHANGELOG (add 1.4.0: "PDFKit ahora se llama Pliegue / PDFKit is now Pliegue"), THIRD_PARTY_LICENSES.md, core/project.py, tools/release.py, tools/build_site.py, docs/, version.json, meta tags, hreflang, Open Graph URLs.
- Landing page: new name, new logo, and a small note "Antes PDFKit" / "Formerly PDFKit" near the version for a while.
- Download asset: Pliegue_Setup.exe. For the transition, also upload the same file as PDFKit_Setup.exe in this release so old links to …/releases/latest/download/PDFKit_Setup.exe keep working. Include both in SHA256SUMS.txt.
- Old Pages URL (https://blureckzhyto.github.io/pdfkit-desktop/): after renaming, propose a way to keep it working (for example a tiny public repo named pdfkit-desktop whose Pages only redirects to https://blureckzhyto.github.io/pliegue/ with meta refresh + canonical link, in both languages). Explain the trade-off (a new repo with the old name disables GitHub's automatic redirect from the old repo URL) and ask me before doing it.

## Verification
- Search the whole project for remaining "PDFKit"/"pdfkit" (case-insensitive) in user-visible places and list any that intentionally stay (e.g. "antes PDFKit", changelog history, migration code, redirect).
- python tests\run_all.py from source and --exe inside the built app; tools\release_check.py against dist\Pliegue\Pliegue.exe.
- Screenshots: sidebar, home, splash, "Acerca de", light and dark, and the landing page in ES/EN, light/dark, desktop/mobile.
- After publishing (with my OK): check the new Pages URL, the download of both asset names with matching SHA-256, and the old Pages URL redirect if we set it up.
- Copy Pliegue_Setup.exe to my Desktop (detect the real Desktop folder, it's OneDrive-relocated).
