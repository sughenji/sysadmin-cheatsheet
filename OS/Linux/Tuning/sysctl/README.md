```table-of-contents
```

# current values

```bash
[root@dick1 ~]# sysctl -a | head -n 20
abi.vsyscall32 = 1
crypto.fips_enabled = 0
crypto.fips_name = Linux Kernel Cryptographic API
crypto.fips_version = 6.1.0-37-amd64
debug.exception-trace = 1
debug.kprobes-optimization = 1
dev.cdrom.autoclose = 1
dev.cdrom.autoeject = 0
dev.cdrom.check_media = 0
dev.cdrom.debug = 0
dev.cdrom.info = CD-ROM information, Id: cdrom.c 3.20 2003/12/17
dev.cdrom.info =
dev.cdrom.info = drive name:            sr0
dev.cdrom.info = drive speed:           4
dev.cdrom.info = drive # of slots:      1
dev.cdrom.info = Can close tray:                1
dev.cdrom.info = Can open tray:         1
dev.cdrom.info = Can lock tray:         1
dev.cdrom.info = Can change speed:      1
dev.cdrom.info = Can select disk:       0
```

a single parameter:

```bash
[root@dick1 sysctl.d]# sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 1
```

# change a value (at runtime!)

```bash
[root@dick1 sysctl.d]# sysctl -w net.ipv4.ip_forward=0
net.ipv4.ip_forward = 0
[root@dick1 sysctl.d]# sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 0
```

**this will NOT survive a reboot!**

