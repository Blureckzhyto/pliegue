Create a distributable installer for PDFKit so the user can share it with friends.

GOAL: produce a single setup file (PDFKit_Setup.exe) that anyone can double-click on a Windows PC to install PDFKit — no Python, no dependencies, nothing extra needed.

USE INNO SETUP to build the installer:
- Download and use Inno Setup (https://jrsoftware.org/isinfo.php) or generate the .iss script and instruct the user to compile it
- The installer should:
  - Install PDFKit.exe to C:\Program Files\PDFKit\
  - Create a Desktop shortcut
  - Create a Start Menu entry
  - Register an uninstaller (so it appears in "Add or Remove Programs")
  - Be a single self-contained file: PDFKit_Setup.exe

ALTERNATIVELY, if Inno Setup is not available in the environment, do this instead:
- Rebuild with PyInstaller using --onedir instead of --onefile, producing a dist/PDFKit/ folder
- Zip that entire folder into PDFKit_portable.zip
- Copy PDFKit_portable.zip to the user's Desktop (C:\Users\blure\Desktop\)
- The zip is portable: friends extract it and run PDFKit.exe inside — no installation needed

Either way, also copy the final deliverable (setup or zip) to C:\Users\blure\Desktop\.

Do not modify any app logic or UI.
