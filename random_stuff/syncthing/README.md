```table-of-contents
```
# service as user

```bash
sugo@inversion:~$ systemctl --user enable --now syncthing.service
Created symlink /home/sugo/.config/systemd/user/default.target.wants/syncthing.service → /usr/lib/systemd/user/syncthing.service.
sugo@inversion:~$ systemctl --user is-enabled  syncthing.service
enabled
```
# display current settings

```bash
sugo@inversion:~$ syncthing -paths
Configuration file:
        /home/sugo/.config/syncthing/config.xml

Database directory:
        /home/sugo/.config/syncthing/index-v0.14.0.db

Device private key & certificate files:
        /home/sugo/.config/syncthing/key.pem
        /home/sugo/.config/syncthing/cert.pem

HTTPS private key & certificate files:
        /home/sugo/.config/syncthing/https-key.pem
        /home/sugo/.config/syncthing/https-cert.pem

Log file:
        -

GUI override directory:
        /home/sugo/.config/syncthing/gui

Default sync folder directory:
        /home/sugo/Sync
```

# device

## list

```bash
sugo@inversion:~$ syncthing cli config devices list
IJ6CBTM-A3DF2NI-GQRVCIU-RDYLQDR-SE6JCOU-WC45AOR-M4O6RBT-26GIVAY
WXAITAC-GPXPH4T-T6Q5AS5-6XUCCF3-YJVSVQ5-IIYBGEP-F4BGIV3-NJVSLAR
```

## pending devices

```bash
$ syncthing cli show pending devices
```
# folders

## list

```bash
sugo@inversion:~$ syncthing cli config folders list
ctf-template
w5quc-kuktt
```
## remove

```bash
sugo@inversion:~$ syncthing cli config folders ctf-template delete
sugo@inversion:~$ syncthing cli config folders w5quc-kuktt delete
```
## print pending folders

```bash
sugo@inversion:~$ syncthing cli show pending folders
{
  "jdcmm-as53d": {
    "offeredBy": {
      "WXAITAC-GPXPH4T-T6Q5AS5-6XUCCF3-YJVSVQ5-IIYBGEP-F4BGIV3-NJVSLAR": {
        "label": "CTF template",
        "receiveEncrypted": false,
        "remoteEncrypted": false,
        "time": "2025-10-12T09:48:15Z"
      }
    }
  }
}

```
# sharing

let's share a folder on computer "A" (let's say "the **origin**):

![](_attachments/Pasted%20image%2020251012115144.png)

the other endpoint ("B") has not yet accepted the sharing:

![](_attachments/Pasted%20image%2020251012115213.png)


