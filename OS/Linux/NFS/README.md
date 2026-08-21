
```shell-session
apt install nfs-kernel-server -y
```

create the share folder:

```bash
mkdir /nfs_share
```

create config:

```bash
/nfs_share    192.168.1.1(rw,sync,no_root_squash)
```

# security

do enable **root_squash**!
this means that the privileges of root user on the **CLIENT** machines will be dropped (*squashed down*) to an unprivileged users (eg `nobody`)