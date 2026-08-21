
```bash
$ whois buenretiro.com |grep "Name Server"
   Name Server: BAYAN.NS.CLOUDFLARE.COM
   Name Server: ZOE.NS.CLOUDFLARE.COM
Name Server: bayan.ns.cloudflare.com
Name Server: zoe.ns.cloudflare.com
```

Registrar Joker

mx: libraesva **TOGLIERE**

fatto tutto in data 20240504 ore 14:25

```bash
root@vm:~# dig +short buenretiro.com
81.28.10.205
root@vm:~# dig +short www.buenretiro.com
buenretiro.com.
81.28.10.205
root@vm:~# dig +short mail.buenretiro.com
81.28.10.205
root@vm:~# dig +short mx buenretiro.com
10 mail.buenretiro.com.
```

```bash
root@vm:~# whois buenretiro.com |grep "Name Server"
   Name Server: BAYAN.NS.CLOUDFLARE.COM
   Name Server: ZOE.NS.CLOUDFLARE.COM
```



