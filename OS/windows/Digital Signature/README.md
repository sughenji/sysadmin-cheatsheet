```table-of-contents
```
# with powershell

```powershell
PS C:\Users\j.christ\Desktop> Get-AuthenticodeSignature -FilePath .\obm-win.exe | ft -autosize


    Directory: C:\Users\j.christ\Desktop


SignerCertificate Status    Path
----------------- ------    ----
                  NotSigned obm-win.exe


PS C:\Users\j.christ\Desktop>
```

...the file is NOT signed.

# gui

you can check for this menu:

![](_attachments/Pasted%20image%2020260223102106.png)

if absent, the file is NOT signed

