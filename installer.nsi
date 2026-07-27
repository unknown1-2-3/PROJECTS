; Notepad with Autofill - Installer Script
; NSIS (Nullsoft Scriptable Install System)
; Download NSIS from: https://nsis.sourceforge.io/

!include "MUI2.nsh"

; Basic Settings
Name "Notepad with Autofill"
OutFile "Notepad_Autofill_Setup.exe"
InstallDir "$PROGRAMFILES\Notepad with Autofill"
InstallDirRegKey HKCU "Software\Notepad with Autofill" ""

; Request admin rights on Windows Vista+
RequestExecutionLevel admin

; Pages
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_LANGUAGE "English"

; Installer
Section "Install"
    SetOutPath "$INSTDIR"
    File "dist\Notepad_Autofill.exe"
    File "autofill_config.json"
    File "README.md"
    File "EXAMPLE.txt"
    
    ; Create shortcuts
    CreateDirectory "$SMPROGRAMS\Notepad with Autofill"
    CreateShortcut "$SMPROGRAMS\Notepad with Autofill\Notepad with Autofill.lnk" "$INSTDIR\Notepad_Autofill.exe"
    CreateShortcut "$SMPROGRAMS\Notepad with Autofill\Uninstall.lnk" "$INSTDIR\uninstall.exe"
    CreateShortcut "$DESKTOP\Notepad with Autofill.lnk" "$INSTDIR\Notepad_Autofill.exe"
    
    ; Create uninstaller
    WriteUninstaller "$INSTDIR\Uninstall.exe"
    
    ; Registry
    WriteRegStr HKCU "Software\Notepad with Autofill" "" "$INSTDIR"
SectionEnd

; Uninstaller
Section "Uninstall"
    RMDir /r "$INSTDIR"
    RMDir /r "$SMPROGRAMS\Notepad with Autofill"
    Delete "$DESKTOP\Notepad with Autofill.lnk"
    DeleteRegKey HKCU "Software\Notepad with Autofill"
SectionEnd
