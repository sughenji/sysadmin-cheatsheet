```table-of-contents
```

# vedere versioni disponibili di un pacchetto

```bash
root@unms:~# apt-cache policy docker-ce-cli
docker-ce-cli:
  Installed: 5:27.5.1-1~debian.11~bullseye
  Candidate: 5:28.5.1-1~debian.11~bullseye
  Version table:
     5:28.5.1-1~debian.11~bullseye 500
        500 https://download.docker.com/linux/debian bullseye/stable amd64 Packages
     5:28.5.0-1~debian.11~bullseye 500
        500 https://download.docker.com/linux/debian bullseye/stable amd64 Packages
     5:28.4.0-1~debian.11~bullseye 500
        500 https://download.docker.com/linux/debian bullseye/stable amd64 Packages
     5:28.3.3-1~debian.11~bullseye 500
        500 https://download.docker.com/linux/debian bullseye/stable amd64 Packages
..
..        
```

per installare poi una versione specifica:

```bash
root@unms:~# apt-get install docker-ce=5:27.5.1-1~debian.11~bullseye 
```

