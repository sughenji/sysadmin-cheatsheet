```table-of-contents
```
# documentazione

https://www.baeldung.com/linux/kernel-based-virtual-machine

https://wiki.debian.org/KVM
# requirements

```bash
sugo@inversion:~$ egrep -c '(vmx|svm)' /proc/cpuinfo
8
```

```bash
root@inversion:~# apt install cpu-checker
```

```bash
sugo@inversion:~$ kvm-ok
INFO: /dev/kvm exists
KVM acceleration can be used
```

# install stuff

```bash
apt install -y qemu-kvm libvirt-daemon libvirt-clients bridge-utils virtinst qemu-system libvirt-daemon-system
```

# group

```bash
root@inversion:~# adduser sugo libvirt
Adding user `sugo' to group `libvirt' ...
Done.
```

# virsh

bene, a questo punto il sistema KVM è pronto ma ovviamente non abbiamo ancora nulla

```bash
sugo@inversion:~$ virsh list --all
 Id   Name   State
--------------------
```

## networks

```bash
sugo@inversion:~$ virsh net-list --all
 Name   State   Autostart   Persistent
----------------------------------------
```

### start default network

```bash
sugo@inversion:~$  virsh --connect=qemu:///system net-start default
Network default started
```

### connect to system to see all networks

```bash
sugo@inversion:~$ virsh net-list --all
 Name   State   Autostart   Persistent
----------------------------------------

(qui non appare nulla)
sugo@inversion:~$ export LIBVIRT_DEFAULT_URI='qemu:///system' <=== comando da fare
sugo@inversion:~$ virsh net-list --all
 Name      State    Autostart   Persistent
--------------------------------------------
 default   active   no          yes    <=== ora compare la default network

```

### network details

```bash
sugo@inversion:~$ virsh net-info default
Name:           default
UUID:           4b36f1a0-2b9d-438c-aaad-4ded0ec146c5
Active:         yes
Persistent:     yes
Autostart:      no
Bridge:         virbr0

```

**attenzione, è una network NATTATA**

### change network

eg voglio cambiare la network di `kalimba` da bridge a nat

configurazione attuale:

```xml
sugo@inversion:~$ virsh edit kalimba

..
..
    <interface type='bridge'>
      <mac address='52:54:00:9b:d5:27'/>
      <source bridge='br0'/>
      <model type='virtio'/>
      <address type='pci' domain='0x0000' bus='0x01' slot='0x00' function='0x0'/>
    </interface>
..
..
```

cambio in:

```xml
..
..
<interface type='network'>
      <mac address='52:54:00:9b:d5:27'/>
      <source network='default'/>
      <model type='virtio'/>
      <address type='pci' domain='0x0000' bus='0x01' slot='0x00' function='0x0'/>
    </interface>
```

ricordati di avviare la net "default"

```bash
sugo@inversion:~$ virsh net-start default
Rete default avviata
```


## dump config 

```xml
sugo@inversion:~$ virsh dumpxml freebsd14
<domain type='kvm' id='3'>
  <name>freebsd14</name>
  <uuid>4229fe8e-1691-4856-85a8-504861bd6080</uuid>
  <metadata>
    <libosinfo:libosinfo xmlns:libosinfo="http://libosinfo.org/xmlns/libvirt/domain/1.0">
      <libosinfo:os id="http://freebsd.org/freebsd/13.1"/>
    </libosinfo:libosinfo>
  </metadata>
  <memory unit='KiB'>1048576</memory>
  <currentMemory unit='KiB'>1048576</currentMemory>
  <vcpu placement='static'>1</vcpu>

..
..
```
## manage guests

### lists guests

```bash
sugo@inversion:~$ virsh list --all
 Id   Name        State
---------------------------
 2    freebsd14   running
```

### shutdown

```bash
sugo@inversion:~$ virsh shutdown freebsd14
Domain 'freebsd14' is being shutdown
sugo@inversion:~$ virsh list --all
 Id   Name        State
----------------------------
 -    freebsd14   shut off
```

### start

```bash
sugo@inversion:~$ virsh start freebsd14
Domain 'freebsd14' started
```

### console

```bash
sugo@inversion:~$ virsh console freebsd14
Connected to domain 'freebsd14'

```

### snapshots

https://www.vinchin.com/it/vm-backup/kvm-snapshot.html
#### elenco snapshot esistenti

```bash
sugo@inversion:~$ virsh snapshot-list  client03
 Nome   Creation Time   Stato
-------------------------------

sugo@inversion:~$
```

#### creare snapshot

```bash
sugo@inversion:~$ virsh snapshot-create client03
Domain snapshot 1774691956 created
```

verify:

```bash
sugo@inversion:~$ virsh snapshot-list  client03
 Nome         Creation Time               Stato
---------------------------------------------------
 1774691956   2026-03-28 10:59:16 +0100   shutoff
```


# install my first distro

```bash
sugo@inversion:~$ virt-install --virt-type kvm --name bookworm-amd64 --location https://deb.debian.org/debian/dists/bookworm/main/installer-amd64/ --os-variant debian12 --disk size=10 --memory 1024
ERROR    Unknown OS name 'debian12'. See `--osinfo list` for valid values.
```

```bash
sugo@inversion:~$ virt-install --osinfo list
almalinux9
almalinux8
alpinelinux3.17
alpinelinux3.16
alpinelinux3.15
alpinelinux3.14
alpinelinux3.13
alpinelinux3.12
..
..
..
debian11, debianbullseye
debian10, debianbuster
debian9, debianstretch
debian8, debianjessie
debian7, debianwheezy
..
..
```

ok, provo con Debian11

```bash
sugo@inversion:~$ virt-install --virt-type kvm --name bookworm-amd64 --location https://deb.debian.org/debian/dists/bullseye/main/installer-amd64/ --os-variant debian11 --disk size=5 --memory 1024 --graphics none --accelerate --hvm
ERROR    Host does not support domain type kvm for virtualization type 'hvm' with architecture 'x86_64'
```

## troubleshooting

l'errore dovrebbe significare che KVM non riconosce una CPU a 64bit.

ma...

```xml
sugo@inversion:~$ virsh capabilities
<capabilities>

  <host>
    <uuid>409d3b83-ec61-4c2e-a078-ee2822533e02</uuid>
    <cpu>
      <arch>x86_64</arch> <=====
      <model>Broadwell-noTSX-IBRS</model>
      <vendor>Intel</vendor>
..
..
..
```

## install through vnc

add this:

```bash
--graphics vnc,listen=192.168.88.28,port=5900
```

## comando che ha quasi funzionato (problema di spazio)

(ho tolto `--virt-type kvm`):

```bash
sugo@inversion:~$ virt-install  --name bullseye-amd64 --location https://deb.debian.org/debian/dists/bullseye/main/installer-amd64/ --os-variant debian11 --disk size=5 --memory 1024 --graphics none --accelerate --hvm

Starting install...
Retrieving 'linux'                                                                                                                                                     | 4.2 MB  00:00:00 ...
Retrieving 'initrd.gz'                                     
..
..
..
ERROR    Couldn't create storage volume 'bullseye-amd64.qcow2': 'internal error: Child process (/usr/bin/qemu-img create -f qcow2 -o preallocation=metadata,compat=1.1,lazy_refcounts /home/sugo/.local/share/libvirt/images/bullseye-amd64.qcow2 5242880K) unexpected exit status 1: qemu-img: /home/sugo/.local/share/libvirt/images/bullseye-amd64.qcow2: Could not resize image: Could not resize file: No space left on device
```

ok, non ho realmente spazio.

```bash
/home/sugo/.Private   29G   23G  4.9G  83% /home/sugo
```

## altro comando che ha quasi funzionato (network issue?)

```bash
sugo@inversion:~$ virt-install --name freebsd14 --ram 1024 --vcpus 1 --disk size=3 --os-type freebsd --os-variant freebsd13.1 --cdrom /var/iso/FreeBSD-14.3-RELEASE-amd64-bootonly.iso --network bridge=virbr0 --graphics vnc,listen=0.0.0.0,port=5900
WARNING  --os-type is deprecated and does nothing. Please stop using it.
WARNING  KVM acceleration not available, using 'qemu'
WARNING  Graphics requested but DISPLAY is not set. Not running virt-viewer.
WARNING  No console to launch for the guest, defaulting to --wait -1

Starting install...
Allocating 'freebsd14.qcow2'                                                                                                                                           | 3.0 GB  00:00:19 !!!
Removing disk 'freebsd14.qcow2'                                                                                                                                        |    0 B  00:00:00
ERROR    /usr/lib/qemu/qemu-bridge-helper --use-vnet --br=virbr0 --fd=32: failed to communicate with bridge helper: stderr=failed to parse default acl file `/etc/qemu/bridge.conf'
: Transport endpoint is not connected
Domain installation does not appear to have been successful.
If it was, you can restart your domain by running:
  virsh --connect qemu:///session start freebsd14
otherwise, please restart your installation.
```

## comando che ha funzionato :)

riprovo lo stesso identico comando, ma stavolta avendo settato la variabile d'ambiente `LIBVIRT_DEFAULT_URI='qemu:///system'`

![](Pasted%20image%2020250726150401.png)

ora posso proseguire l'installazione tramite VNC :)

**attenzione, se si installa la VM guest con quel comando, la console sarà esposta SOLO su VNC a quanto pare. come fare per vederla col comando `vish console nomevm`?**

