```table-of-contents
```
# xrdp

on kali, install:

```bash
apt install xrdp
```

add `xrdp` user to `ssl-cert` group:

```bash
adduser xrdp ssl-cert
```

enable and start service:

```bash
systemctl enable xrdp
systemctl start xrdp
```

result:

```bash
root@kali:~# fuser 3389/tcp
3389/tcp:              630  1063
```


is this required? probably not..
 
```bash
systemctl start xrdp-sesman
```
# spice

in order to do copy/paste with the graphical console (on Linux guests)


Select "SPICE" as graphic card

![](_attachments/Pasted%20image%2020260621095216.png)

on your Windows OS (the "client") you need to install `virt-viewer` from here:

https://gitlab.com/virt-viewer/virt-viewer/-/releases/v11.0/downloads/virt-viewer-x64-11.0-1.0.msi

![](_attachments/Pasted%20image%2020260621095315.png)

this will download a "vv" file that you should be able to open with virt-viewer:

![](_attachments/Pasted%20image%2020260621095340.png)


