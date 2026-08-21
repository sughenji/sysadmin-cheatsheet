```table-of-contents
```

# best practices

https://activedirectorypro.com/group-policy-best-practices/
https://netwrix.com/en/resources/guides/group-policy-best-practices/

### Do not modify the Default Domain Policy or the Default Domain Controller Policy

The Default Domain Policy affects all users and computers in the domain, so it should be used for account, account lockout, password and Kerberos policy settings only.

Use the Default Domain Controller Policy for the User Rights Assignment Policy and Audit Policy only.

However, it is even better to use separate GPOs even for the policies listed above.
# gpo
## copy a GPO

si può usare copy/paste per creare una copia di una GPO


![](_attachments/Pasted%20image%2020251116171703.png)

## backup a GPO

![](_attachments/Pasted%20image%2020251116171755.png)

## GPO startup script

ad esempio, GPO per disabilitare Netbios, va fatto tramite uno script powershell

Creare la GPO, prendere nota dell'ID 

![](_attachments/Pasted%20image%2020251209115601.png)

mettere lo script powershell nel path corrispondente a quell'id:

`C:\Windows\SYSVOL\domain\Policies\{6378B9B4-940F-41BB-921F-10F4B019447E}\Machine\Scripts\Startup`

nome file: `disable-netbios.ps1`

creare poi la GPO che fa riferimento a quello script

# restore both domain default policy and domain controller policy

on the DC

```cmd
dcgpofix /ignoreschema /target:domain
```

```cmd
dcgpofix /ignoreschema /target:dc
```




