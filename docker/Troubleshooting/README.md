```table-of-contents
```

# network xyz not found

```bash
[sugo@dick1 caronte]$ docker compose up -d
WARN[0000] /opt/tools/caronte/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion
[+] Running 1/2
 ✔ Network caronte_acheronet  Created                                                                                                                         0.1s
 ⠸ Container caronte-mongo-1  Starting                                                                                                                        0.2s
Error response from daemon: failed to set up container networking: network 5e06e793a7ca3310992bbc824cc34fb8203829e05a5f2900b4ac4fbdd7500317 not found
```

spiegazione:

> If you are attempting to add a container to an existing network that no longer exists, then you can use `docker-compose up --force-recreate`. I found this [GitHub issues comment](https://github.com/docker/compose/issues/5745#issuecomment-370031631) to be a helpful overview.

https://stackoverflow.com/questions/53347951/docker-network-not-found

soluzione:

```bash
[sugo@dick1 caronte]$ docker-compose up --force-recreate -d
WARN[0000] /opt/tools/caronte/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion
[+] Running 2/2
 ✔ Container caronte-mongo-1    Started                                                                                                                       0.4s
 ✔ Container caronte-caronte-1  Started                 
```

