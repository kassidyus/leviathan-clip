; Установщик LEVIATHAN Clip. Ставится для текущего пользователя, права администратора не нужны.
Unicode true
!include MUI2.nsh
!include LogicLib.nsh
!include FileFunc.nsh
!ifndef VERSION
  !define VERSION "1.0.1"
!endif
!define APP "LEVIATHAN Clip"
!define EXE "LEVIATHAN-Clip.exe"
!define UN "Software\Microsoft\Windows\CurrentVersion\Uninstall\LEVIATHAN Clip"
Name "${APP}"
OutFile "LEVIATHAN-Clip-Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\LEVIATHAN Clip"
InstallDirRegKey HKCU "${UN}" "InstallLocation"
RequestExecutionLevel user
SetCompressor /SOLID lzma
SetCompressorDictSize 64
BrandingText "KASSIDY"
ManifestDPIAware true
AllowSkipFiles off
Var UPD
VIProductVersion "${VERSION}.0"
VIAddVersionKey "ProductName" "${APP}"
VIAddVersionKey "FileDescription" "Установка ${APP}"
VIAddVersionKey "CompanyName" "KASSIDY"
VIAddVersionKey "LegalCopyright" "KASSIDY"
VIAddVersionKey "FileVersion" "${VERSION}"
VIAddVersionKey "ProductVersion" "${VERSION}"

!define MUI_ICON "..\assets\icon.ico"
!define MUI_UNICON "..\assets\icon.ico"
!define MUI_BGCOLOR 050507
!define MUI_TEXTCOLOR F4F2ED
!define MUI_WELCOMEFINISHPAGE_BITMAP "side.bmp"
!define MUI_UNWELCOMEFINISHPAGE_BITMAP "side.bmp"
!define MUI_HEADERIMAGE
!define MUI_HEADERIMAGE_RIGHT
!define MUI_HEADERIMAGE_BITMAP "head.bmp"
!define MUI_HEADERIMAGE_UNBITMAP "head.bmp"
!define MUI_INSTFILESPAGE_COLORS "F4F2ED 121215"
!define MUI_INSTFILESPAGE_PROGRESSBAR "smooth"
!define MUI_ABORTWARNING
!define MUI_COMPONENTSPAGE_NODESC
!define MUI_COMPONENTSPAGE_TEXT_TOP "Всё нужное уже отмечено, можно просто нажать «Далее»."
!define MUI_COMPONENTSPAGE_TEXT_COMPLIST "Что поставить:"
!define MUI_WELCOMEPAGE_TITLE "LEVIATHAN Clip"
!define MUI_WELCOMEPAGE_TEXT "Нарезает записи и стримы на вертикальные клипы: находит перестрелки, ценные находки и смешные моменты, ставит субтитры и вебку.$\r$\n$\r$\nКлипы хранятся в папке программы, поэтому выбери диск, где много места."
!define MUI_FINISHPAGE_TITLE "Готово"
!define MUI_FINISHPAGE_TEXT "Открой программу, выбери запись стрима и подожди. Готовые клипы появятся на вкладке «Клипы»."
!define MUI_FINISHPAGE_RUN "$INSTDIR\${EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "Запустить LEVIATHAN Clip"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Russian"

; Закрыть работающую программу: сначала вежливо, потом принудительно. Недоделанная нарезка продолжится после запуска.
!macro CLOSEAPP
  nsExec::Exec 'taskkill /im ${EXE}'
  Pop $0
  ${If} $0 == 0
    Sleep 3000
    nsExec::Exec 'taskkill /f /t /im ${EXE}'
    Pop $0
    Sleep 700
  ${EndIf}
!macroend

; /UPDATE: установщик запустила сама программа, она уже закрывается. Ждём её, ставим и открываем снова.
Function .onInit
  StrCpy $UPD 0
  ${GetParameters} $0
  ClearErrors
  ${GetOptions} $0 "/UPDATE" $1
  ${IfNot} ${Errors}
    StrCpy $UPD 1
  ${EndIf}
FunctionEnd

Function .onInstSuccess
  ${If} $UPD == 1
    Banner::destroy
    Exec '"$INSTDIR\${EXE}"'
  ${EndIf}
FunctionEnd

Function .onInstFailed
  ${If} $UPD == 1
    Banner::destroy
    MessageBox MB_OK|MB_ICONEXCLAMATION "Обновление не установилось. Скачай установщик заново: github.com/kassidyus/leviathan-clip/releases. Клипы и настройки на месте."
  ${EndIf}
FunctionEnd

Section "Программа" S1
  SectionIn RO
  ${If} $UPD == 1
    Banner::show "Обновляю LEVIATHAN Clip…"
    Sleep 2500
    nsExec::Exec 'taskkill /f /im ${EXE}'
    Pop $0
    Sleep 500
  ${Else}
    !insertmacro CLOSEAPP
  ${EndIf}
  RMDir /r "$INSTDIR\_internal"
  SetOutPath "$INSTDIR"
  File /r "..\dist\LEVIATHAN-Clip\*.*"
  File "..\LICENSE.txt"
  File "..\THIRD-PARTY.txt"
  WriteUninstaller "$INSTDIR\uninstall.exe"
  CreateShortcut "$SMPROGRAMS\${APP}.lnk" "$INSTDIR\${EXE}"
  WriteRegStr HKCU "${UN}" "DisplayName" "${APP}"
  WriteRegStr HKCU "${UN}" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "${UN}" "Publisher" "KASSIDY"
  WriteRegStr HKCU "${UN}" "DisplayIcon" "$INSTDIR\${EXE}"
  WriteRegStr HKCU "${UN}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UN}" "UninstallString" '"$INSTDIR\uninstall.exe"'
  WriteRegStr HKCU "${UN}" "QuietUninstallString" '"$INSTDIR\uninstall.exe" /S'
  WriteRegDWORD HKCU "${UN}" "NoModify" 1
  WriteRegDWORD HKCU "${UN}" "NoRepair" 1
  SectionGetSize ${S1} $0
  WriteRegDWORD HKCU "${UN}" "EstimatedSize" $0
SectionEnd

Section "Ярлык на рабочем столе" S2
  ${IfNot} ${Silent}
    CreateShortcut "$DESKTOP\${APP}.lnk" "$INSTDIR\${EXE}"
  ${EndIf}
SectionEnd

Section "Модель русской речи, 250 МБ" S3
  AddSize 246000
  ${IfNot} ${Silent}
    FindWindow $0 "#32770" "" $HWNDPARENT
    GetDlgItem $1 $0 1004
    GetDlgItem $2 $0 1006
    ExecWait '"$INSTDIR\${EXE}" --get-model $2 $1' $3
    ${If} $3 != 0
      MessageBox MB_OK|MB_ICONINFORMATION "Модель речи не скачалась, проверь интернет. Программа установлена, а модель скачается сама при первой нарезке."
    ${EndIf}
  ${EndIf}
SectionEnd

Section "Uninstall"
  !insertmacro CLOSEAPP
  RMDir /r "$INSTDIR\_internal"
  RMDir /r "$INSTDIR\ffmpeg"
  RMDir /r "$INSTDIR\models\gigaam_v4"
  RMDir "$INSTDIR\models"
  Delete "$INSTDIR\${EXE}"
  Delete "$INSTDIR\deno.exe"
  Delete "$INSTDIR\LICENSE.txt"
  Delete "$INSTDIR\THIRD-PARTY.txt"
  Delete "$INSTDIR\uninstall.exe"
  Delete "$SMPROGRAMS\${APP}.lnk"
  Delete "$DESKTOP\${APP}.lnk"
  DeleteRegKey HKCU "${UN}"
  ${IfNot} ${Silent}
    MessageBox MB_YESNO|MB_ICONQUESTION|MB_DEFBUTTON2 "Удалить и все готовые клипы с настройками? Вернуть их будет нельзя." IDNO keep
    RMDir /r "$INSTDIR\data"
    keep:
  ${EndIf}
  RMDir "$INSTDIR"
SectionEnd
