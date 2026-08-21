```table-of-contents
```

# x11vnc

on target system, install:

```bash
# apt install x11vnc
```

to spawn VNC on **existing session**

```bash
milly@desigual: x11vnc -noxdamage -display :0 -safer -nopw -once -xrandr
```

to access to initial login screen:

```bash
/usr/bin/x11vnc -forever -noxdamage -repeat -rfbport 5900 -shared -auth /var/run/lightdm/root/:0
```

```
eventualmente può essere necessario il pacchetto:
# apt-get install xvfb
https://forums.linuxmint.com/viewtopic.php?t=267468
```


# tigervnc

```bash
[root@inversion ~]# apt install tigervnc-standalone-server -y
```

set password:

```
sugo@inversion:~$ vncpasswd
Password:
Verify:
Would you like to enter a view-only password (y/n)? n
A view-only password is not used
sugo@inversion:~$
```

start session (only localhost!)

```bash
sugo@inversion:~$ vncserver

New Xtigervnc server 'inversion:1 (sugo)' on port 5901 for display :1.
Use xtigervncviewer -SecurityTypes VncAuth -passwd /tmp/tigervnc.wN2W55/passwd :1 to connect to the VNC server.

sugo@inversion:~$
```

list sessions:

```bash
sugo@inversion:~$ vncserver -list

TigerVNC server sessions:

X DISPLAY #     RFB PORT #      RFB UNIX PATH   PROCESS ID #    SERVER
1               5901                            1516            Xtigervnc
```

kill session

```bash
sugo@inversion:~$ vncserver -kill :1
Killing Xtigervnc process ID 1516... success!
```

access with PuTTY and Tunnel:

![](_attachments/Pasted%20image%2020251226110518.png)

on windows, start TightVNC Viewer and point to `127.0.0.1:5901`

