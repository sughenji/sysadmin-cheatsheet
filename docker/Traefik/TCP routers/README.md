```table-of-contents
```
# obiettivo

avere pop3s/imaps/smtps gestito con i certificati SSL Let's Encrypt

# scenario

Traefik deve ricevere le connessioni dall'esterno (e gestire i certificati)

sul server di destinazione (VM `maiden` con FreeBSD + Dovecot + Postfix) i servizi sono in ascolto **solo in cleartext**

```bash
root@maiden:~# sockstat -4
USER     COMMAND    PID   FD  PROTO  LOCAL ADDRESS         FOREIGN ADDRESS
root     sshd-sessi 38439 4   tcp4   192.168.88.57:22      192.168.88.14:60268
root     sshd-sessi 38437 4   tcp4   192.168.88.57:22      192.168.88.14:60268
root     dovecot    38397 22  tcp4   *:110                 *:*
root     dovecot    38397 38  tcp4   *:143                 *:*
www      nginx      27802 6   tcp4   *:80                  *:*
root     nginx      27801 6   tcp4   *:80                  *:*
root     master     26801 13  tcp4   *:25                  *:*
www      php-fpm    19455 8   tcp4   127.0.0.1:9000        *:*
www      php-fpm    19454 8   tcp4   127.0.0.1:9000        *:*
root     php-fpm    19453 7   tcp4   127.0.0.1:9000        *:*
root     sshd         901 8   tcp4   *:22                  *:*
root     syslogd      803 7   udp4   *:514                 *:*
```

# traefik docker-compose.yml

rispetto al playbook originale [README](../../../Ansible/More%20complex%20stuff%20(ROLES)/installing%20Traefik/README.md), ho semplicemente aggiunto queste righe:

```yml
..
..
      - "--api=true"
      - "--api.dashboard=true"
      - "--entrypoints.http.address=:80"
      - "--entrypoints.https.address=:443"
      - "--entrypoints.smtps.address=:465" <=======
      - "--entrypoints.imaps.address=:993" <=======
      - "--entrypoints.pop3s.address=:995" <=======
..       
..
   ports:
      - "80:80"
      - "443:443"
      - "465:465" <====
      - "993:993" <====
      - "995:995" <====
..
..        
```

# traefik config directory

all'interno della directory `configs` c'era già il file `sea.yml` con la configurazione per Nextcloud

ho aggiunto il file `dynamic.yml`

```bash
(venv) sugo@GRAVITY:~/ansible/traefik/traefik/configs$ cat dynamic.yml
tcp:
  routers:
    # SMTPS Router
    smtps-router:
      entryPoints:
        - smtps
      rule: "HostSNI(`mail.shenzou.it`)"
      service: smtps-service
      tls:
        certResolver: letsencrypt
        domains:
          - main: "mail.shenzou.it"

    # IMAPS Router
    imaps-router:
      entryPoints:
        - imaps
      rule: "HostSNI(`mail.shenzou.it`)"
      service: imaps-service
      tls:
        certResolver: letsencrypt
        domains:
          - main: "mail.shenzou.it"

    # POP3S Router
    pop3s-router:
      entryPoints:
        - pop3s
      rule: "HostSNI(`mail.shenzou.it`)"
      service: pop3s-service
      tls:
        certResolver: letsencrypt
        domains:
          - main: "mail.shenzou.it"

  services:
    # SMTPS Service
    smtps-service:
      loadBalancer:
        servers:
          - address: "192.168.88.57:25"

    # IMAPS Service
    imaps-service:
      loadBalancer:
        servers:
          - address: "192.168.88.57:143"

    # POP3S Service
    pop3s-service:
      loadBalancer:
        servers:
          - address: "192.168.88.57:110"

(venv) sugo@GRAVITY:~/ansible/traefik/traefik/configs$
```

**il tutto viene già automaticamente considerato nella configurazione di Traefik per via di questa direttiva:**

```bash
 - "--providers.file.directory=/configs/"
```

# risultato?

![](_attachments/Pasted%20image%2020260106125258.png)

![](_attachments/Pasted%20image%2020260106125317.png)

# verifica

```bash
milly@desigual:~$ openssl s_client -connect mail.shenzou.it:465 -servername mail.shenzou.it
CONNECTED(00000003)
depth=2 C = US, O = Internet Security Research Group, CN = ISRG Root X1
verify return:1
depth=1 C = US, O = Let's Encrypt, CN = R12
verify return:1
depth=0 CN = mail.shenzou.it
verify return:1
---
Certificate chain
 0 s:CN = mail.shenzou.it
   i:C = US, O = Let's Encrypt, CN = R12
   a:PKEY: rsaEncryption, 4096 (bit); sigalg: RSA-SHA256
   v:NotBefore: Jan  6 10:36:02 2026 GMT; NotAfter: Apr  6 10:36:01 2026 GMT
 1 s:C = US, O = Let's Encrypt, CN = R12
   i:C = US, O = Internet Security Research Group, CN = ISRG Root X1
   a:PKEY: rsaEncryption, 2048 (bit); sigalg: RSA-SHA256
   v:NotBefore: Mar 13 00:00:00 2024 GMT; NotAfter: Mar 12 23:59:59 2027 GMT

..
..
..
read R BLOCK
220 maiden.shenzou.it ESMTP Postfix
quit
221 2.0.0 Bye
closed
```


