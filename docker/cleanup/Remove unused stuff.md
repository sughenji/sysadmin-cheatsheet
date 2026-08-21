```table-of-contents
```

# docker compose

Se ho installato qualcosa con `docker compose up -d`, per rimuovere **tutto**:

```bash
docker compose -f docker-compose.yml down -v --rmi all
```

# images

voglio rimuovere l'immagine `sugo2`, ma risulta "occupata" da un container

```bash
[sugo@dick1 ExCCel]$ docker rmi sugo2
Error response from daemon: conflict: unable to remove repository reference "sugo2" (must force) - container a90d804039f3 is using its referenced image 9d42081ed3d4
[sugo@dick1 ExCCel]$ docker container rm a90d804039f3
a90d804039f3
[sugo@dick1 ExCCel]$ docker rmi sugo2
Untagged: sugo2:latest
Deleted: sha256:9d42081ed3d48f7664135987d33bb1dff22b33ade0aa64d33f95f2be566a071e

```

