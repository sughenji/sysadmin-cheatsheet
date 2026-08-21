```table-of-contents
```

# check current MTU

```powershell
PS C:\Users\sugo> netsh interface ipv4 show interfaces

Idx     Met.         MTU          Stato                Nome
---  ----------  ----------  ------------  ---------------------------
  1          75  4294967295  connected     Loopback Pseudo-Interface 1
 18           1        1390  disconnected  Connessione alla rete locale (LAN)
 11          25        1500  connected     Ethernet
 75           5        1420  connected     Micso
 14          25        1500  connected     Ethernet 2
 13          25        1500  connected     Ethernet 3
 16           1        1392  disconnected  Ethernet 4
  4           5        1392  disconnected  Ethernet 5
```

![](Pasted%20image%2020250724181658.png)

Il bit "more fragment" a 1 indica che questo NON è l'ultimo frammento, ce ne sono altri dopo:

![](Pasted%20image%2020250724181544.png)

![](Pasted%20image%2020250724181717.png)

