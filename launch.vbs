' Notepad with Autofill - VBScript Launcher
' Alternative launcher using VBScript (may bypass some warnings)

Set objFSO = CreateObject("Scripting.FileSystemObject")
strScriptPath = objFSO.GetParentFolderName(WScript.ScriptFullName)
strAppPath = objFSO.BuildPath(strScriptPath, "dist\Notepad_Autofill.exe")

Set objShell = CreateObject("WScript.Shell")
objShell.Run strAppPath, 1
