```table-of-contents
```

```bash
(venv) sugo@GRAVITY:~/ansible$ tree traefik/
traefik/
├── tasks
│   └── main.yml
└── traefik
    ├── configs
    └── docker-compose.yml

4 directories, 2 files
(venv) sugo@GRAVITY:~/ansible$
```

# directory traefik

## dockercompose.yml

```bash
(venv) sugo@GRAVITY:~/ansible/traefik/traefik$ cat docker-compose.yml
services:
  traefik:
    container_name: ${container_name}
    hostname: ${hostname}
    image: ${docker_image}:${docker_image_tag}
    restart: unless-stopped
    command:
      - "--log.level=ERROR"
      - "--accesslog=true"
      - "--serverstransport.insecureskipverify=true"

      - "--api=true"
      - "--api.dashboard=true"
      - "--entrypoints.http.address=:80"
      - "--entrypoints.https.address=:443"

      - "--providers.docker=true"
      - "--providers.docker.network=web"
      - "--providers.docker.exposedbydefault=false"
      - "--providers.file.directory=/configs/"
      - "--providers.file.watch=true"

      - "--certificatesresolvers.letsencrypt.acme.httpchallenge=true"
      - "--certificatesresolvers.letsencrypt.acme.httpchallenge.entrypoint=http"
      - "--certificatesresolvers.letsencrypt.acme.email=${letsencrypt_email}"
      - "--certificatesresolvers.letsencrypt.acme.storage=acme.json"

      - "--global.sendAnonymousUsage=false"
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - "/var/run/docker.sock:/var/run/docker.sock:ro"
      - "./acme.json:/acme.json"
      - "./configs/:/configs/"
    networks:
      - web
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "5"
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.${service}.rule=Host(`${hostname}`)"
      - "traefik.http.middlewares.redirect-to-https.redirectscheme.scheme=https"
      - "traefik.http.middlewares.redirect-to-https.redirectscheme.permanent=true"
      - "traefik.http.routers.redirects.rule=hostregexp(`.+`)"
      - "traefik.http.routers.redirects.entrypoints=http"
      - "traefik.http.routers.redirects.middlewares=redirect-to-https"
      - "traefik.http.routers.${service}.tls.certresolver=letsencrypt"
      - "traefik.http.routers.${service}.service=api@internal"
      - "traefik.http.routers.${service}.middlewares=${service}-allowlist,${service}-auth"
      - "traefik.http.middlewares.${service}-allowlist.ipallowlist.sourcerange=${ip_allowlist}"
      - "traefik.http.middlewares.${service}-auth.basicauth.users=${traefik_dashboard_username}:${traefik_dashboard_password}"

networks:
  web:
    external: true
(venv) sugo@GRAVITY:~/ansible/traefik/traefik$
```

## .env

**attenzione! nella pass generata con htpasswd bisogna scrivere 2 volte `$$`**

```bash
(venv) sugo@GRAVITY:~/ansible/traefik/traefik$ cat .env
container_name="traefik"
hostname="traefik.sugodipesce.net"
docker_image="traefik"
docker_image_tag="latest"
traefik_dashboard_username="admin"
traefik_dashboard_password="$$apr1$$xxxxxxxx$$lnF1SVb/xxxxx"  # openssl passwd -apr1
service="traefik"
letsencrypt_email="sugo@olografix.org"
ip_allowlist="192.168.88.0/24"
(venv) sugo@GRAVITY:~/ansible/traefik/traefik
```

# task

il task seguente copia la directory `traefik` dentro `/root/services` e avvia il container

```bash
(venv) sugo@GRAVITY:~/ansible$ cat traefik/tasks/main.yml
- name: services directory
  ansible.builtin.file:
    path: /root/services/
    state: directory
    mode: '700'

- name: copy
  ansible.builtin.copy:
      src: traefik
      dest: /root/services/
      owner: root
      group: root
      mode: '700'

- name: create docker network 'web'
  community.general.docker_network:
    name: web

- name: acme.json
  ansible.builtin.file:
    path: /root/services/traefik/acme.json
    owner: root
    group: root
    mode: '600'
    state: touch

- name: run traefik
  ansible.builtin.shell: "cd /root/services/traefik && docker compose down && docker compose up -d"
```

# provider file configs

