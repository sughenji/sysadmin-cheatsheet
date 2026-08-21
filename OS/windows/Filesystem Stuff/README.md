```table-of-contents
```

# file system ACLs

## cacls

```
C:\Users\sugo\Documents>cacls gravity.ppk
C:\Users\sugo\Documents\gravity.ppk NT AUTHORITY\SYSTEM:F
                                    BUILTIN\Administrators:F
                                    GRAVITY\sugo:F
```

user `sugo` has FULL permission on file `gravity.ppk`

# copy preserving permission/ownership

if you want to copy all stuff from D:\ to E:\

(log will be saved into file `copia.log`)

```
robocopy D:\ E:\ /MIR /COPYALL /DCOPY:DAT /R:2 /W:5 /MT:32 /LOG:copia.log /TEE /NP
```