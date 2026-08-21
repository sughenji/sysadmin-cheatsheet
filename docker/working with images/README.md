```table-of-contents
```
# cercare immagini on docker hub

```bash
[sugo@dick1 ~]$ docker search hello-world
NAME                                DESCRIPTION                                     STARS     OFFICIAL
hello-world                         Hello World! (an example of minimal Dockeriz…   2526      [OK]
rancher/hello-world                 This container image is no longer maintained…   6
..
..
```

# fetch images (without run)

```bash
docker pull ubuntu
```
# list local images

```bash
[sugo@dick1 ~]$ docker images
REPOSITORY         TAG           IMAGE ID       CREATED        SIZE
fs_htb             latest        7e27036149cd   5 days ago     254MB
trafex/php-nginx   latest        0f38d27bf43b   2 months ago   124MB
..
..
```

# remove images

```bash
docker rmi nginx
```

# eseguire un comando dentro un container in esecuzione

```bash
joshua@kaligra:~$ docker ps
CONTAINER ID   IMAGE               COMMAND                  CREATED          STATUS          PORTS     NAMES
326c78d9df3b   ciscotalos/snort3   "/bin/sh -c /bin/bas…"   13 seconds ago   Up 12 seconds             kind_dirac
```

```bash
joshua@kaligra:~$ docker exec 326c78d9df3b cat /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
..
..
```

# eseguire un container in "detach mode"

```bash
joshua@kaligra:~docker run -d kodekloud/simple-webapp
766ccbc96110aa8959c8de6c6484d7953ab271f3e78c51eb846d92e49bfa4892
joshua@kaligra:~
```

# attach to an existing container

```bash
joshua@kaligra:~$ docker ps
CONTAINER ID   IMAGE                     COMMAND           CREATED              STATUS              PORTS      NAMES
766ccbc96110   kodekloud/simple-webapp   "python app.py"   About a minute ago   Up About a minute   8080/tcp   vibrant_feistel
joshua@kaligra:~$ docker attach 766ccbc96110
```
# run container and enter with (b)ash

```bash
joshua@kaligra:~$ docker run alpine
Unable to find image 'alpine:latest' locally
latest: Pulling from library/alpine
1f3e46996e29: Pull complete
Digest: sha256:56fa17d2a7e7f168a043a2712e63aed1f8543aeafdcee47c58dcffe38ed51099
Status: Downloaded newer image for alpine:latest

joshua@kaligra:~$ docker run -it alpine ash
/ # cat /etc/passwd
root:x:0:0:root:/root:/bin/sh
bin:x:1:1:bin:/bin:/sbin/nologin
..
..
```
# stop multiple containers at once

```bash
~ ➜  docker ps       
CONTAINER ID   IMAGE          COMMAND                  CREATED         STATUS         PORTS     NAMES
f1328c171abe   alpine         "sleep 1000"             2 minutes ago   Up 2 minutes             crazy_chatterjee
29b5ce0100e0   nginx:alpine   "/docker-entrypoint.…"   2 minutes ago   Up 2 minutes   80/tcp    nginx-2
aa0022d17487   nginx:alpine   "/docker-entrypoint.…"   2 minutes ago   Up 2 minutes   80/tcp    nginx-1
bef2cb3060f7   ubuntu         "sleep 1000"             2 minutes ago   Up 2 minutes             awesome_northcut

~ ➜  docker stop f1 29 aa be
f1
29
aa
be
```

# avviare una specifica versione di un container

si fa con i tag

```bash
docker run redis:4.0
```

(default: is `latest`)