; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{79DBE5AE-BB02-5E08-9FA9-8C4B41FDE5C1}
AppName=LED Fencing
AppVersion={#AppVersion}
AppVerName=LED Fencing {#AppVersion}
DefaultDirName={autopf}\LED Fencing
DefaultGroupName=LED Fencing
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDFencingSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDFencing.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDFencing\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Fencing"; Filename: "{app}\LEDFencing.exe"
Name: "{autodesktop}\LED Fencing"; Filename: "{app}\LEDFencing.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDFencing.exe"; Description: "&Play LED Fencing now"; Flags: nowait postinstall skipifsilent
