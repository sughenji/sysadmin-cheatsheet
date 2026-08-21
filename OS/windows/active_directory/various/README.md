```table-of-contents
```


# workstation

## add computer to domain with powershell

```powershell
PS C:\Users\sugo> $domain = "budapest.local"
PS C:\Users\sugo> $username = "BUDAPEST\administrator"
PS C:\Users\sugo> $password = "Password" |  ConvertTo-SecureString -AsPlainText -Force
PS C:\Users\sugo> $credential = New-Object System.Management.Automation.PSCredential ($username, $password)
PS C:\Users\sugo> Add-Computer -DomainName $domain -Credential $credential -Restart -Force
```

# switch user

## runas

### execute powershell as a different user

```cmd-session
C:\htb> runas /netonly /user:htb.local\jackie.may powershell
```

### run mmc as a different user 

```cmd-session
C:\htb> runas /netonly /user:Domain_Name\Domain_USER mmc
```

