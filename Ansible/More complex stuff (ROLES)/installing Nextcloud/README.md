```table-of-contents
```

# create directories

```bash
(venv) sugo@GRAVITY:~/ansible$ mkdir -p nextcloud/{nextcloud,tasks}
(venv) sugo@GRAVITY:~/ansible$
```

# main task

```bash
(venv) sugo@GRAVITY:~/ansible/nextcloud/tasks$ cat main.yml
- name: services directory
  ansible.builtin.file:
    path: /home/sugo/services/
    state: directory
    mode: '700'

- name: copy
  ansible.builtin.copy:
    src: nextcloud
    dest: /home/sugo/services/
    owner: sugo
    group: sugo
    mode: '700'

- name: run nextcloud
  ansible.builtin.shell: "cd /home/sugo/services/nextcloud && docker compose down && docker compose up -d"

- name: add backup nextcloud script to crontab
  ansible.builtin.cron:
    name: backup nextcloud
    minute: "06"
    hour: "2"
    user: sugo
    job: "/home/sugo/services/nextcloud/backup.sh > /dev/null 2>&1"

- name: add background jobs to cron
  ansible.builtin.cron:
    name: nextcloud background jobs
    minute: "*/5"
    hour: "*"
    user: root
    job: "docker exec --user www-data sea.sugodipesce.net php cron.php"
```

# .env file

```bash
(venv) sugo@GRAVITY:~/ansible$ cat nextcloud/nextcloud/.env
container_name="sea.sugodipesce.net"
hostname="sea.sugodipesce.net"
docker_image="nextcloud"
docker_image_tag="apache"
db_host="192.168.88.40"
db_name="nextcloud"
db_user="nextcloud"
db_password="XXXXXXXXXXXXXXXX"
notification_email="sugo@olografix.org"
service="nextcloud"
ip_allowlist="192.168.0.0/16 195.32.84.44/32"
service_directory="/home/sugo/services/nextcloud"
service_backup_directory="/home/sugo/backups"
target="sea.sugodipesce.net"
db_backups_password=""
(venv) sugo@GRAVITY:~/ansible$
```

# docker-compose.yml

```bash
(venv) sugo@GRAVITY:~/ansible$ cat nextcloud/nextcloud/docker-compose.yml
services:
  nextcloud:
    container_name: ${container_name}
    hostname: ${hostname}
    image: ${docker_image}:${docker_image_tag}
    restart: unless-stopped
    volumes:
      - './html:/var/www/html'
    networks:
      - web
    environment:
      MYSQL_HOST: ${db_host}
      MYSQL_DATABASE: ${db_name}
      MYSQL_USER: ${db_user}
      MYSQL_PASSWORD: ${db_password}
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "5"
    labels:
      - "traefik.enable=true"
      - "traefik.docker.network=web"
      - "traefik.http.routers.${service}.rule=Host(`${hostname}`)"
      - "traefik.http.routers.${service}.tls.certresolver=letsencrypt"
      - "traefik.http.routers.${service}.entrypoints=https"
      - "traefik.http.services.${service}.loadbalancer.server.port=80"
      - "traefik.http.routers.${service}.middlewares=${service}-allowlist,${service}-redirects,${service}-sts"
      - "traefik.http.middlewares.${service}-allowlist.ipallowlist.sourcerange=${ip_allowlist}"
      - "traefik.http.middlewares.${service}-redirects.redirectregex.permanent=true"
      - "traefik.http.middlewares.${service}-redirects.redirectregex.regex=https://(.*)/.well-known/(card|cal)dav"
      - "traefik.http.middlewares.${service}-redirects.redirectregex.replacement=https://$$1/remote.php/dav/"
      - "traefik.http.middlewares.${service}-sts.headers.STSIncludeSubdomains=true"
      - "traefik.http.middlewares.${service}-sts.headers.STSPreload=true"
      - "traefik.http.middlewares.${service}-sts.headers.STSSeconds=15552000"

networks:
  web:
    external: true
(venv) sugo@GRAVITY:~/ansible$
```

# creo a mano db e utente mysql su dick1

```bash
MariaDB [mysql]> create database nextcloud;
Query OK, 1 row affected (0.000 sec)

MariaDB [mysql]> grant all privileges on nextcloud.* to nextcloud@'172.21.0.0/16' identified by 'XXXXXXXXXXXXXXX';
Query OK, 0 rows affected (0.010 sec)

MariaDB [mysql]> flush privileges;
Query OK, 0 rows affected (0.001 sec)

MariaDB [mysql]>
```

# edito il file setup.yml e ci lascio solo...


```bash
(venv) sugo@GRAVITY:~/ansible$ cat setup.yml
- hosts: main
  roles:
    #- hostname
    #- security
    #- sysctl
    #- mariadb
    #- traefik
    - nextcloud <===============
```

# runno il playbook

```bash
(venv) sugo@GRAVITY:~/ansible$ ansible-playbook setup.yml

PLAY [main] *****************************************************************************************************************************************************************************************************

TASK [Gathering Facts] ******************************************************************************************************************************************************************************************
[WARNING]: Host 'dick1' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick1]

TASK [nextcloud : services directory] ***************************************************************************************************************************************************************************
ok: [dick1]

TASK [nextcloud : copy] *****************************************************************************************************************************************************************************************
changed: [dick1]

TASK [nextcloud : run nextcloud] ********************************************************************************************************************************************************************************
changed: [dick1]

TASK [nextcloud : add backup nextcloud script to crontab] *******************************************************************************************************************************************************
ok: [dick1]

TASK [nextcloud : add background jobs to cron] ******************************************************************************************************************************************************************
ok: [dick1]

PLAY RECAP ******************************************************************************************************************************************************************************************************
dick1                      : ok=6    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@GRAVITY:~/ansible$
```

Pazzesco.

# edit traefik?

c'era una mia configurazione iniziale...

```bash
(venv) sugo@GRAVITY:~/ansible$ cat traefik/traefik/configs/sea.yml
http:
  routers:
    sea:
      rule: Host(`sea.sugodipesce.net`)
      tls:
        certresolver:
          letsencrypt
      service: sea
      entryPoints:
        - https
      middlewares:
        - sea-allowlist

  middlewares:
    sea-allowlist:
      ipallowlist:
        sourceRange:
          - "192.168.88.0/24"
          - "195.32.84.0/26"

  services:
    sea:
      loadBalancer:
        servers:
          - url: http://192.168.88.64
(venv) sugo@GRAVITY:~/ansible$
```

rimuovo il file `sea.yml` e rilancio il rebuild di `trafik`.
Dovrebbe auto-generare il "routing" corretto per Nextcloud

# troubleshooting

## errore di sintassi nell'allowlist

![](_attachments/Pasted%20image%2020260111200227.png)

cliccandoci sopra e vedendone il dettaglio..

![](_attachments/Pasted%20image%2020260111200249.png)

## file di configurazione "di troppo" nella config di traefik

**attenzione! il playbook NON rimuovere un file che è stato già copiato...

**ho dovuto rimuovere direttamente da dick1 il file: `/root/services/traefik/configs/sea.yml`

## privilegi mysql

inoltre, il privilegio dell'utente mysql andava scritto così

```
MariaDB [(none)]> grant all privileges on nextcloud.* to nextcloud@'172.21.0.%' identified by 'xxxxxxxxxxxx';
```

## porta del container nextcloud

nel mio scenario, la 80 è già presa da Traefik.. ho bindato nextcloud sulla 8080 nel docker-compose


