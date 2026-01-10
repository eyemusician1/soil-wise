[Setup]
AppName=SoilWise
AppVersion=1.0.0
AppVerName=SoilWise v1.0.0
AppPublisher=Cire Bayon-on - College of Information and Computing Sciences
AppPublisherURL=https://www.msumain.edu.ph/
AppCopyright=Copyright (C) 2026 CICS
VersionInfoVersion=1.0.0.0
DefaultDirName={autopf}\SoilWise
DefaultGroupName=SoilWise
DisableProgramGroupPage=yes
OutputDir=installer_output
OutputBaseFilename=SoilWise_Setup_v1.0
Compression=lzma2
SolidCompression=yes
SetupIconFile=SoilWise\assets\images\SOILWISE.ico
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64compatible
UninstallDisplayIcon={app}\SoilWise.exe
LicenseFile=LICENSE.txt

[Languages]
Name: english; MessagesFile: compiler:Default.isl

[Tasks]
Name: desktopicon; Description: Create a desktop shortcut; GroupDescription: Additional icons:

[Files]
Source: "dist\SoilWise\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "LICENSE.txt"; DestDir: "{app}\docs"; Flags: ignoreversion

[Icons]
Name: "{group}\SoilWise"; Filename: "{app}\SoilWise.exe"
Name: "{group}\License Agreement"; Filename: "{app}\docs\LICENSE.txt"
Name: "{userdesktop}\SoilWise"; Filename: "{app}\SoilWise.exe"; Tasks: desktopicon
Name: "{group}\Uninstall SoilWise"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\SoilWise.exe"; Description: Launch SoilWise; Flags: nowait postinstall skipifsilent

[Code]
procedure InitializeWizard();
var
  WelcomeText: String;
begin
  WelcomeText := 'This will install SoilWise v1.0.0 on your computer.' + #13#10#13#10 +
    'SoilWise is an Agricultural Soil and Crop Evaluation System developed by the College of Information and Computing Sciences.' + #13#10#13#10 +
    'Key Features:' + #13#10 +
    '  • Comprehensive soil data input and management' + #13#10 +
    '  • Scientific crop suitability evaluation' + #13#10 +
    '  • Multi-crop comparison analysis' + #13#10 +
    '  • Professional report generation' + #13#10 +
    '  • Evaluation history tracking' + #13#10 +
    '  • Interactive suitability maps' + #13#10#13#10 +
    'Click Next to continue.';
  
  WizardForm.WelcomeLabel2.Caption := WelcomeText;
end;

function InitializeUninstall(): Boolean;
begin
  Result := MsgBox('Are you sure you want to uninstall SoilWise?' + #13#10#13#10 + 
                   'Your evaluation data and settings will be preserved.', 
                   mbConfirmation, MB_YESNO) = IDYES;
end;
