```table-of-contents
```

# list VMs

```bash
root@proxmox:~# qm list
      VMID NAME                 STATUS     MEM(MB)    BOOTDISK(GB) PID
       100 dick1                running    4096              32.00 452466
       101 dc01                 stopped    4096              60.00 0
       102 win11detection       stopped    4096              50.00 0
       103 zak                  stopped    4092              62.00 0
       104 Clone-of-gns3        stopped    4096               0.00 0
       105 dick2                stopped    2048              32.00 0
       106 dick3                stopped    2048              32.00 0
       107 win2019forensics     stopped    4096             102.00 0
       108 client02             stopped    4096              50.00 0
       109 win2019srv           stopped    4096              32.00 0
       111 win10ENG             stopped    4096              32.00 0
       115 wazuh                running    4096              50.00 452556
       116 maiden               stopped    2048              16.00 0
```

# details of VM

pick the VM's id:

```bash
root@proxmox:~# qm config 107 <===============
boot: order=scsi0;ide0;ide2;net0
cores: 1
cpu: x86-64-v2-AES
description: OS%3A Windows Server Standard 2019 (Desktop Experience)  %0ALang%3A ENG  %0AAdministrator password%3A Password123!
ide0: local:iso/virtio-win-0.1.271.iso,media=cdrom,size=709474K
ide2: local:iso/17763.3650.221105-1748.rs5_release_svc_refresh_SERVER_EVAL_x64FRE_en-us.iso,media=cdrom,size=5519618K
machine: pc-i440fx-9.0
memory: 4096
meta: creation-qemu=9.0.2,ctime=1751617388
name: win2019forensics
net0: virtio=BC:24:11:CD:BD:92,bridge=vmbr0,firewall=1
..
..
..
..
```

or:

```bash
root@proxmox:/etc/pve/qemu-server# cat 107.conf
#OS%3A Windows Server Standard 2019 (Desktop Experience)
#Lang%3A ENG
#Administrator password%3A Blaaaaah
boot: order=scsi0;ide0;ide2;net0
cores: 1
cpu: x86-64-v2-AES
ide0: local:iso/virtio-win-0.1.271.iso,media=cdrom,size=709474K
ide2: local:iso/17763.3650.221105-1748.rs5_release_svc_refresh_SERVER_EVAL_x64FRE_en-us.iso,media=cdrom,size=5519618K
machine: pc-i440fx-9.0
memory: 4096
meta: creation-qemu=9.0.2,ctime=1751617388
name: win2019forensics
net0: virtio=BC:24:11:CD:BD:92,bridge=vmbr0,firewall=1
numa: 0
ostype: win10
parent: Tools_OK
scsi0: local-lvm:vm-107-disk-0,cache=writeback,discard=on,size=10
..
..
..
..
```


