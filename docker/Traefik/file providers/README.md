```table-of-contents
```
# configs

let's say we want to add a configuration for a Nextcloud server (`sea.sugodipesce.net`)

we must add it to `traefik/traefik/configs/sea.yml`

this path is referenced by `docker-compose.yml`

```yml
 - "--providers.docker=true"
      - "--providers.docker.network=web"
      - "--providers.docker.exposedbydefault=false"
      - "--providers.file.directory=/configs/" <==================
      - "--providers.file.watch=true" 
```


also mounted in Docker's volumes

```bash
volumes:
      - "/var/run/docker.sock:/var/run/docker.sock:ro"
      - "./acme.json:/acme.json"
      - "./configs/:/configs/" <=================
```

# http router

```yml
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



we get another router :)

![](_attachments/Pasted%20image%2020251230180743.png)

# backend

on virtual machine "trixie" (ip: `192.168.88.64`) I simply spawned a Python web server:

```python
root@trixie:/var/www# cat > index.html
Sea of friends.
root@trixie:/var/www# python3 -m http.server 80
Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ...
192.168.88.40 - - [30/Dec/2025 18:09:12] "GET / HTTP/1.1" 200 -
```

