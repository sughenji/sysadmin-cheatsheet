```table-of-contents
```

# running as non-root user

```bash
[root@inversion ~]# usermod -a -G kvm sugo
[root@inversion ~]# usermod -a -G libvirt sugo
[root@inversion ~]# usermod -a -G libvirt-qemu sugo
[root@inversion ~]# systemctl restart libvirtd.service
```

restart service

```python
[root@inversion ~]# systemctl restart libvirtd.service
```

create config file

```bash
sugo@inversion:~$ cat .config/libvirt/libvirt.conf
uri_default = "qemu:///system"
sugo@inversion:~$
```

# install network driver

first, download stuff:

```bash
wget https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/stable-virtio/virtio-win.iso
```

run VM with CD image attached (**N.B. I previously created bridge interface br0**)

```bash
sudo qemu-system-x86_64 -hda /var/lib/libvirt/images/client03.qcow2 -m 4096 -netdev bridge,id=net0,br=br0 -device virtio-net-pci,netdev=net0 -cdrom virtio-win.iso -enable-kvm
```

(install driver within Windows guest OS)

# network bridge

install stuff 

```bash
apt install bridge-utils
```

create bridge

```bash
ip link add br0 type bridge
```

add ethernet interface to bridge (**wifi interface can be problematic**)
```bash
ip link set enp2s0 master br0
```

activate stuff

```bash
ip link set enp2s0 up
ip link set br0 up
```

run VM attached to that bridge interface

```bash
qemu-system-x86_64 -hda /var/lib/libvirt/images/client03.qcow2 -m 4096 -netdev bridge,id=net0,br=br0 -device virtio-net-pci,netdev=net0 -enable-kvm
```

# network

## list networks

```bash
sugo@inversion:~$ virsh net-list --all
 Nome      Stato        Avvio automatico   Persistent
-------------------------------------------------------
 default   non attivo   no                 yes
```

## create bridge network

```bash
sugo@inversion:~$ cat > /tmp/br0-network.xml
<network>
  <name>br0</name>
  <forward mode="bridge"/>
  <bridge name="br0"/>
</network>
sugo@inversion:~$ virsh net-define /tmp/br0-network.xml
Rete br0 definita da /tmp/br0-network.xml

sugo@inversion:~$ virsh net-start br0
Rete br0 avviata

sugo@inversion:~$ virsh net-autostart br0
Rete br0 contrassegnata per l'avvio automatico

sugo@inversion:~$ virsh net-list --all
 Nome      Stato        Avvio automatico   Persistent
-------------------------------------------------------
 br0       attivo       yes                yes
 default   non attivo   no                 yes
```

define network in **host** conf

```bash
[root@inversion network]# cat interfaces
# interfaces(5) file used by ifup(8) and ifdown(8)
# Include files from /etc/network/interfaces.d:
source /etc/network/interfaces.d/*

# The primary network interface
auto enp2s0
iface enp2s0 inet manual

# Bridge setup
auto br0
iface br0 inet dhcp
    bridge_ports enp2s0
    bridge_stp off
    bridge_fd 0
    bridge_maxwait 0

```

## display network of VM

```bash
sugo@inversion:~$ virsh domiflist client03
 Interfaccia   Tipo      Source    Modello   MAC
----------------------------------------------------------------
 -             network   default   e1000e    52:54:00:85:d0:19
```

## remove network from vm

```bash
virsh detach-interface --domain client03 --type network --mac 00:11:22:33:44:55 --config 
```

## attach network to VM

```bash
sugo@inversion:~$ virsh attach-interface --domain client03 --type bridge --source br0 --model virtio --config
Interfaccia collegata correttamente
```

# cloning

clone `client03` into `win10tmpl`

```bash
sugo@inversion:~$ virt-clone --original client03 --name win10tmpl --auto-clone
Allocazione di 'win10tmpl.qcow2'                           | 8.7 GB  00:00:38 ...
Clone 'win10tmpl' creato correttamente.
```

