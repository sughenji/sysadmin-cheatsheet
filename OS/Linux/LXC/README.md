```table-of-contents
```
# getting started

```bash
[root@dick1 ~]# apt install lxc
```

run  `lxc-checkconfig` to check everything is ok

# first lxc container

```bash
# lxc-create --name mycontainer --template download -- --dist alpine --release 3.19 --arch amd64
```

## start/stop/status/remove the container:

```
[root@dick1 rootfs]# lxc-start --name mycontainer
[root@dick1 rootfs]# lxc-stop --name mycontainer
```

status

```
[root@dick1 ~]# lxc-info --name mycontainer
Name:           mycontainer
State:          RUNNING
PID:            33037
IP:             10.0.3.98
Link:           vethsB4NBv
 TX bytes:      1.62 KiB
 RX bytes:      2.37 KiB
 Total bytes:   3.99 KiB
 ```

remove:

```
[root@dick1 ~]# lxc-destroy mycontainer
```

## attach to container

`lxc-attach -n <container>`
# storage

## manage storage configuration

```bash
lxc-config -n <container name> -s storage
```

## where is the root filesystem?

```bash
[root@dick1 rootfs]# pwd
/var/lib/lxc/mycontainer/rootfs
[root@dick1 rootfs]# ls -l
total 68
drwxr-xr-x  2 root root 4096 Oct 11 02:41 bin
drwxr-xr-x  3 root root 4096 Oct 11 15:38 dev
drwxr-xr-x 24 root root 4096 Oct 11 15:39 etc
drwxr-xr-x  2 root root 4096 Oct  8 11:31 home
drwxr-xr-x  8 root root 4096 Oct 11 02:41 lib
drwxr-xr-x  5 root root 4096 Oct  8 11:31 media
drwxr-xr-x  2 root root 4096 Oct  8 11:31 mnt
drwxr-xr-x  2 root root 4096 Oct  8 11:31 opt
dr-xr-xr-x  2 root root 4096 Oct  8 11:31 proc
drwx------  2 root root 4096 Oct  8 11:31 root
drwxr-xr-x  2 root root 4096 Oct  8 11:31 run
drwxr-xr-x  2 root root 4096 Oct 11 02:41 sbin
drwxr-xr-x  2 root root 4096 Oct  8 11:31 srv
drwxr-xr-x  2 root root 4096 Oct  8 11:31 sys
drwxrwxrwt  4 root root 4096 Oct 11 15:39 tmp
drwxr-xr-x  8 root root 4096 Oct 11 02:41 usr
drwxr-xr-x 11 root root 4096 Oct 11 15:39 var
```

## specify other directory

```bash
lxc-create --dir=/root/lxc/mynewcontainer -n mynewcontainer -t download -- -d ubuntu -r jammy -a amd64
```

# network

## manage network

```bash
lxc-config -n <container name> -s network
```

# security

## manage security configuration

```bash
lxc-config -n <container name> -s security
```

## limit resources

eg. containername = `linuxcontainer`

```shell-session
vim /usr/share/lxc/config/linuxcontainer.conf
```

```txt
lxc.cgroup.cpu.shares = 512
lxc.cgroup.memory.limit_in_bytes = 512M
```