
```table-of-contents
```

# chkdsk result

Applications, event id 1001

# Log files size (evtx)

## see the current values 

```powershell
PS C:\Windows\system32> Get-Eventlog -List | ft -autosize

   Max(K) Retain OverflowAction      Entries Log
   ------ ------ --------------      ------- ---
      512      7 OverwriteOlder          593 Active Directory Web Services
   20.480      0 OverwriteAsNeeded    43.019 Application
   15.168      0 OverwriteAsNeeded     2.316 DFS Replication
      512      0 OverwriteAsNeeded     3.410 Directory Service
  102.400      0 OverwriteAsNeeded   243.261 DNS Server
   20.480      0 OverwriteAsNeeded         0 HardwareEvents
      512      7 OverwriteOlder            0 Internet Explorer
      512      7 OverwriteOlder          137 Kaspersky Endpoint Security
   20.480      0 OverwriteAsNeeded         0 Key Management Service
1.048.576      0 OverwriteAsNeeded 7.089.711 Security
    4.096      7 OverwriteOlder          674 Storage Array Events
   20.480      0 OverwriteAsNeeded    59.653 System
   15.360      0 OverwriteAsNeeded     5.656 Windows PowerShell
```

Security default size: `131.072 KB`

## set size of log file with powershell

```powershell
wevtutil sl "Security" /ms:134217728
```

## check the size through GUI

Right click on log file:

![](Pasted%20image%2020250219095940.png)

# get-winevent

## elenco dei file di log

(prompt elevato)
```powershell
PS C:\Windows\system32> get-winevent -listlog *
```

con più dettagli:

```powershell
Get-WinEvent -listlog  * | Select-Object LogName, RecordCount, IsClassicLog, IsEnabled, LogMode, LogType | Format-Table -AutoSize
```

## elenco dei file di log compresi quelli diagnostici!

```powershell
Get-WinEvent -ListLog -force
```
## vedere gli eventi di un particolare log (es. Security)

```powershell
PS C:\Windows\system32> get-winevent -LogName Security
```

## vedere gli ultimi  5 eventi selezionando solo alcune voci

```powershell
Get-WinEvent -LogName 'System' -MaxEvents 5 | Select-Object TimeCreated, ID, ProviderName, LevelDisplayName, Message | Format-Table -AutoSize
```
## vedere gli ultimi x eventi di un particolare log

```powershell
PS C:\Windows\system32> Get-WinEvent -LogName security -maxevents 2


   ProviderName: Microsoft-Windows-Security-Auditing

TimeCreated                      Id LevelDisplayName Message
-----------                      -- ---------------- -------
16/11/2025 19:13:34            4719 Informazioni     Il criterio di controllo del sistema è cambiato....
16/11/2025 19:13:34            4719 Informazioni     Il criterio di controllo del sistema è cambiato....
```

## leggere log da un file evtx


```powershell-session
PS C:\Users\Administrator> Get-WinEvent -Path 'C:\Tools\chainsaw\EVTX-ATTACK-SAMPLES\Execution\exec_sysmon_1_lolbin_pcalua.evtx' -MaxEvents 5 | Select-Object TimeCreated, ID, ProviderName, LevelDisplayName, Message | Format-Table -AutoSize

TimeCreated           Id ProviderName             LevelDisplayName Message
-----------           -- ------------             ---------------- -------
5/12/2019 10:01:51 AM  1 Microsoft-Windows-Sysmon Information      Process Create:...
5/12/2019 10:01:50 AM  1 Microsoft-Windows-Sysmon Information      Process Create:...
5/12/2019 10:01:43 AM  1 Microsoft-Windows-Sysmon Information      Process Create:...
```

## filtrare eventi con FilterHashtable


```powershell-session
PS C:\Users\Administrator> Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational'; ID=1,3} | Select-Object TimeCreated, ID, ProviderName, LevelDisplayName, Message | Format-Table -AutoSize

TimeCreated           Id ProviderName             LevelDisplayName Message
-----------           -- ------------             ---------------- -------
6/2/2023 10:40:09 AM   1 Microsoft-Windows-Sysmon Information      Process Create:...
6/2/2023 10:39:01 AM   1 Microsoft-Windows-Sysmon Information      Process Create:...
6/2/2023 10:34:12 AM   1 Microsoft-Windows-Sysmon Information      Process Create:...
6/2/2023 10:33:26 AM   1 Microsoft-Windows-Sysmon Information      Process Create:...

```

## filtrare eventi in base alle date

```powershell-session
$startDate = (Get-Date -Year 2023 -Month 5 -Day 28).Date
$endDate   = (Get-Date -Year 2023 -Month 6 -Day 3).Date
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational'; ID=1,3; StartTime=$startDate; EndTime=$endDate} | Select-Object TimeCreated, ID, ProviderName, LevelDisplayName, Message | Format-Table -AutoSize
```
