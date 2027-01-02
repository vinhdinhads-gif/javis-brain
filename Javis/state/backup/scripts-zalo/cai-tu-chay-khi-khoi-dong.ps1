# Register the Javis Zalo listener to start when Windows boots (before login).
# Run ONCE as Administrator:
#   Right-click PowerShell > Run as administrator, then:
#   powershell -ExecutionPolicy Bypass -File "C:\Users\Admin\javis-os\brains\Brain Default\Javis\scripts\cai-tu-chay-khi-khoi-dong.ps1"
# No password is needed (S4U logon). To remove: Unregister-ScheduledTask -TaskName Javis-zalo-listen -Confirm:$false

$ErrorActionPreference = 'Stop'
$user = "$env:USERDOMAIN\$env:USERNAME"
$py = 'C:\Users\Admin\AppData\Local\Programs\Python\Python312\pythonw.exe'
$script = 'C:\Users\Admin\javis-os\brains\Brain Default\Javis\scripts\zalo_listen_tag.py'
$workdir = 'C:\Users\Admin\javis-os\brains\Brain Default\Javis\scripts'

$action = New-ScheduledTaskAction -Execute $py -Argument "-u `"$script`"" -WorkingDirectory $workdir
$trigger = New-ScheduledTaskTrigger -AtStartup
$principal = New-ScheduledTaskPrincipal -UserId $user -LogonType S4U -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -StartWhenAvailable -MultipleInstances IgnoreNew -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) `
    -ExecutionTimeLimit (New-TimeSpan -Days 365)

Register-ScheduledTask -TaskName 'Javis-zalo-listen' -Action $action -Trigger $trigger -Principal $principal `
    -Settings $settings -Description 'Javis Zalo listener, starts at boot' -Force | Out-Null

# Remove the old logon-time startup entry so two listeners never run together
$old = Join-Path ([Environment]::GetFolderPath('Startup')) 'Javis-zalo-listen.vbs'
if (Test-Path $old) { Remove-Item $old -Force }

Start-ScheduledTask -TaskName 'Javis-zalo-listen'
Get-ScheduledTask -TaskName 'Javis-zalo-listen' | Select-Object TaskName, State | Format-List
