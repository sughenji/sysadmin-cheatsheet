```table-of-contents
```
# create volume (persistent)

```bash
[sugo@dick1 ~]$ docker volume create mattone
mattone
```

# list volumes

```bash
[sugo@dick1 ~]$ docker volume ls
DRIVER    VOLUME NAME
local     4ba254f3c1044550f295c503ca1bc1e31c372d5654a238ea9de0392b7dbc7765
..
..
local     e3155c28f8d95e4b20a46eaa04901bff45b81a0f81d5e41744d7ca4067d31d7e
local     mattone
local     nextcloud_db
```

# inspect volume

```bash
[sugo@dick1 ~]$ docker volume inspect mattone
[
    {
        "CreatedAt": "2025-12-31T12:41:25+01:00",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/mattone/_data",
        "Name": "mattone",
        "Options": null,
        "Scope": "local"
    }
]
```

the actual data...


```bash
[root@dick1 _data]# ls -l /var/lib/docker/volumes/mattone/_data
total 4
drwxr-xr-x 2 root root 4096 Dec 31 12:52 dio
-rw-r--r-- 1 root root    0 Dec 31 12:52 PROVA
[root@dick1 _data]#
```
# remove volume

```bash
$ docker volume rm my-vol
```

# run a container with persistent data

in questo caso, all'interno del container, la directory `/home` sarà persistente

```bash
[sugo@dick1 ~]$ docker run -d -v mattone:/home nginx
Unable to find image 'nginx:latest' locally
latest: Pulling from library/nginx
02d7611c4eae: Pull complete
dcea87ab9c4a: Pull complete
35df28ad1026: Pull complete
99ae2d6d05ef: Pull complete
a2b008488679: Pull complete
d03ca78f31fe: Pull complete
d6799cf0ce70: Pull complete
Digest: sha256:ca871a86d45a3ec6864dc45f014b11fe626145569ef0e74deaffc95a3b15b430
Status: Downloaded newer image for nginx:latest
99ac87e303c9d916336abe3ff1dfd90846f4b41e0f2439f0df508e3c42185798

```

# bind volume

una certa directory del **nostro sistema host** sarà mappata con una directory all'interno del container

we have a `www` folder on our host:

```bash
[sugo@dick1 ~]$ cd www/
[sugo@dick1 www]$ ls
dashboard.php
```

```bash
[sugo@dick1 ~]$ docker run -v ~/www:/usr/share/nginx/html nginx
/docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration
/docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/
..
..
..
```

confirm:

```bash
[sugo@dick1 ~]$ docker exec -ti b62affe562ff /bin/bash
root@b62affe562ff:/# cd /usr/share/nginx/html/
root@b62affe562ff:/usr/share/nginx/html# ls
dashboard.php
root@b62affe562ff:/usr/share/nginx/html#
```

