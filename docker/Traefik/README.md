```table-of-contents
```
# general concepts

Traefik can use two main methods to *route* requests:

- file provider
- docker provider (with **labels**)
# install traefik through ansible

let's say we want to install `traefik` in server `trixie` (with `Docker` already installed!)

## ssh

start with configuring SSH access:

```python
(venv) sugo@GRAVITY:~$ cat .ssh/config
Host dick1
        User root
        Hostname 192.168.88.40
Host trixie <===
        User sugo <===
        Hostname 192.168.88.64 <===
(venv) sugo@GRAVITY:~$
```

## role

create a *role* "install-traefik"

```bash
(venv) sugo@GRAVITY:~/ansible$ tree install-traefik/
install-traefik/
├── tasks
│   └── main.yml
└── traefik
    ├── configs
    └── docker-compose.yml

4 directories, 2 files
(venv) sugo@GRAVITY:~/ansible$
```

## docker-compose

`docker-compose.yml` content (https://doc.traefik.io/traefik/getting-started/quick-start/):

```yml
(venv) sugo@GRAVITY:~/ansible$ cat install-traefik/traefik/docker-compose.yml
# docker-compose.yml
services:
  traefik:
    image: traefik:v3.5
    command:
      - "--api.insecure=true"
      - "--providers.docker=true"
      - "--entrypoints.web.address=:80"
    ports:
      - "80:80"
      - "8080:8080"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
(venv) sugo@GRAVITY:~/ansible$
```

## task

the actual task (will create `/home/sugo/services` and inside another directory for `traefik`).

also, will spawn the Traefik's container

```bash
(venv) sugo@GRAVITY:~/ansible$ cat install-traefik/tasks/main.yml
- name: services directory
  ansible.builtin.file:
    path: /home/sugo/services/
    state: directory
    owner: sugo
    group: sugo
    mode: '700'

- name: copy
  ansible.builtin.copy:
      src: traefik
      dest: /home/sugo/services/
        #owner: sugo
        #group: sugo
      mode: '700'
- name: run traefik
  ansible.builtin.shell: "cd /home/sugo/services/traefik && docker compose down && docker compose up -d"
(venv) sugo@GRAVITY:~/ansible$
```


# execute

```bash
(venv) sugo@GRAVITY:~/ansible$ ansible-playbook setup-trixie.yml

PLAY [databases] ************************************************************************************************************************************************************************************************

TASK [Gathering Facts] ******************************************************************************************************************************************************************************************
[WARNING]: Host 'trixie' is using the discovered Python interpreter at '/usr/bin/python3.13', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [trixie]

TASK [install-traefik : services directory] *********************************************************************************************************************************************************************
ok: [trixie]

TASK [install-traefik : copy] ***********************************************************************************************************************************************************************************
changed: [trixie]

TASK [install-traefik : run traefik] ****************************************************************************************************************************************************************************
changed: [trixie]

PLAY RECAP ******************************************************************************************************************************************************************************************************
trixie                     : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@GRAVITY:~/ansible$
```

# result

![](_attachments/Pasted%20image%2020251014112536.png)

# expose a service within Traefik

this guide is better:

https://doc.traefik.io/traefik/expose/docker/

edit our `docker-compose.yml` and **add** another service (let's say: `whoami`):

![](_attachments/Pasted%20image%2020251014114759.png)

```bash
# docker-compose.yml
services:
  traefik:
    image: traefik:v3.5
    command:
      - "--api.insecure=true"
      - "--providers.docker=true"
      - "--entrypoints.web.address=:80"
    ports:
      - "80:80"
      - "8080:8080"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
  whoami:
    image: "traefik/whoami"
    restart: unless-stopped
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.whoami.rule=Host(`whoami.docker.localhost`)"
      - "traefik.http.routers.whoami.entrypoints=web"
```


# expose another service (caddy)

```bash
caddy:
    image: "caddy"
    restart: unless-stopped
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.caddy.rule=Host(`caddy.docker.localhost`)"
      - "traefik.http.routers.caddy.entrypoints=web"
```

# test the different routers

## whoami

```bash
(venv) sugo@GRAVITY:~/ansible$ curl -I http://192.168.88.64 -H 'Host: whoami.docker.localhost'
HTTP/1.1 200 OK
Content-Length: 358
Content-Type: text/plain; charset=utf-8
Date: Tue, 14 Oct 2025 11:10:49 GMT
```

## caddy

```bash
(venv) sugo@GRAVITY:~/ansible$ curl -I http://192.168.88.64 -H 'Host: caddy.docker.localhost'
HTTP/1.1 200 OK
Accept-Ranges: bytes
Content-Length: 18753
Content-Type: text/html; charset=utf-8
Date: Tue, 14 Oct 2025 11:11:13 GMT
Etag: "dddbrgxghtkwegx"
Last-Modified: Wed, 08 Oct 2025 23:21:14 GMT
Server: Caddy
Vary: Accept-Encoding
```

# rules

## rules for nginx container

let's define a new container with `nginx`

```bash
sugo@trixie:~/services/nginx$ cat docker-compose.yml
---
services:
  nginx:
    container_name: nginx-demo
    image: nginx:latest
    labels:
      - traefik.enable=true
      - traefik.http.routers.nginx-http.rule=Host(`nginx.sugodipesce.net`)
      - traefik.http.routers.nginx-http.entrypoints=web
sugo@trixie:~/services/nginx$
```

```bash
sugo@trixie:~/services/nginx$ docker compose up -d
[+] Running 2/2
 ✔ Network nginx_default  Created                                                                                                                                                        0.1s
 ✔ Container nginx-demo   Started                      
```

![](_attachments/Pasted%20image%2020251014132737.png)
