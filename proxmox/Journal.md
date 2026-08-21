```table-of-contents
```
# 2026-04-30

disabilitati repository enterprise e ceph:

```bash
root@proxmox:/etc/apt/sources.list.d# cat ceph.list
#deb https://enterprise.proxmox.com/debian/ceph-quincy bookworm enterprise
root@proxmox:/etc/apt/sources.list.d# cat pve-enterprise.list
#deb https://enterprise.proxmox.com/debian/pve bookworm pve-enterprise
```

aggiunto repo "non enterprise"

```bash
root@proxmox:/etc/apt/sources.list.d# cat pve-no-subscription.list
deb http://download.proxmox.com/debian/pve bookworm pve-no-subscription

```

aggiornato da 8.3 a 8.4

```bash
  462  vi pve-no-subscription.list
  463  apt update
  464  apt dist-upgrade
  465  reboot
```

testo prima di fare l'upgrade alla versione 9

```bash
root@proxmox:~# pve8to9
= CHECKING VERSION INFORMATION FOR PVE PACKAGES =

Checking for package updates..
PASS: all packages up-to-date

Checking proxmox-ve package version..
PASS: proxmox-ve package has version >= 8.4-0

Checking running kernel version..
PASS: running kernel '6.8.12-20-pve' is considered suitable for upgrade.

..
..
..
..
..
FAIL: systemd-boot meta-package installed. This will cause problems on upgrades of other boot-related packages. Remove 'systemd-boot' See https://pve.proxmox.com/wiki/Upgrade_from_8_to_9#sd-boot-warning for more information.

..
..
..
= SUMMARY =

TOTAL:    43
PASSED:   31
SKIPPED:  6
WARNINGS: 3
FAILURES: 1

ATTENTION: Please check the output for detailed information!
Try to solve the problems one at a time and then run this checklist tool again.

```

tolgo il pacchetto incriminato

```bash
root@proxmox:~# apt remove systemd-boot
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following packages will be REMOVED:
  systemd-boot
0 upgraded, 0 newly installed, 1 to remove and 0 not upgraded.
After this operation, 250 kB disk space will be freed.
Do you want to continue? [Y/n] y
(Reading database ... 54600 files and directories currently installed.)
Removing systemd-boot (252.39-1~deb12u1) ...
Processing triggers for man-db (2.11.2-2) ...
root@proxmox:~#
```


tutto ok, ho solo questo warning

```bash
WARN: The matching CPU microcode package 'intel-microcode' could not be found! Consider installing it to receive the latest security and bug fixes for your CPU.
        Ensure you enable the 'non-free-firmware' component in the apt sources and run:
        apt install intel-microcode
```

fatto questo come suggerito

```bash
root@proxmox:~# echo 'grub-efi-amd64 grub2/force_efi_extra_removable boolean true' | debconf-set-selections -v -u
info: Trying to set 'grub2/force_efi_extra_removable' [boolean] to 'true'
info: Loading answer for 'grub2/force_efi_extra_removable'
root@proxmox:~# apt install --reinstall grub-efi-amd64
```

(ho reboottato con successo)

![](_attachments/Pasted%20image%2020260430133151.png)

modificati i repository:

```bash
  492  sed -i 's/bookworm/trixie/g' /etc/apt/sources.list
  493  sed -i 's/bookworm/trixie/g' /etc/apt/sources.list.d/pve-no-subscription.list
```

apt:

```bash
  494  apt update
  495  apt dist-upgrade
  497  reboot
```

done!

![](_attachments/Pasted%20image%2020260430143551.png)

