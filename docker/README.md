# disable autostart container

```
docker update --restart=no my-container
```

# build

## build with some tag

```bash
docker build -t php_hello_world .
```

(this assumes that you have `Dockerfile` in your current path)
## see history of build

```bash
[sugo@dick1 ~]$ docker history php_hello_world
..
..

```

## inspect layers

```bash
$ docker image inspect sugo1
```

# files

## copy file into container

we have `message.txt` in our `work` subfolder:

```bash
/home/sugo/docker-lab/sugo3
[sugo@dick1 sugo3]$ ls work/
message.txt
```

we are going to build an image (with tag `sugo3`), copy `message.txt` to root filesystem (`/`) and run  `cat /message.txt`

```bash
[sugo@dick1 sugo3]$ cat Dockerfile
FROM alpine:3.22.1
COPY work/message.txt .
CMD ["cat", "/message.txt"]
```

```bash
[sugo@dick1 sugo3]$ docker build . -t sugo3
[+] Building 0.6s (7/7) FINISHED                                                                                                                                               docker:default
..
..
..

 => [1/2] FROM docker.io/library/alpine:3.22.1@sha256:4bcff63911fcb4448bd4fdacec207030997caf25e9bea4045fa6c8c44de311d1                                                                   0.0s
 => CACHED [2/2] COPY work/message.txt .                                                                                                                               ..
 ..
  => => writing image sha256:f5dcdf44942959b7ebad3d34de34767251b02a59da928663e385ccd095dcbbb0                                                                                             0.0s
 => => naming to docker.io/library/sugo3                    
```

```bash
[sugo@dick1 sugo3]$ docker run sugo3
Setec Astronomy
```

# portainer

## start & stop stack through API

First, create token for your account through Portainer interface:

![](_attachment/Pasted%20image%2020250509100637.png)

```bash
API_TOKEN="ptr_XXXXXXXXXXXXXXXXXXXXXXXXX"
```

Then, to obtain the stackId from name:

```bash
# I want stackId of "debug-track-demo":
STACKID=$(curl -s -k -H "X-API-Key: $API_TOKEN" https://moby.company.it:9443/api/stacks | jq '.[] | select(.Name=="debug-track-demo") | .Id')
echo $STACKID
```

To stop stack:

```bash
/usr/bin/curl -k -X POST "https://moby.company.it:9443/api/stacks/$STACKID/stop?endpointId=2" -H "X-API-Key: $API_TOKEN"
echo "[-] stack stopped"
```

To start stack:

```bash
/usr/bin/curl -k -X POST "https://moby.micso.it:9443/api/stacks/$STACKID/start?endpointId=2" -H "X-API-Key: $API_TOKEN"
echo "[+] stack started"
```

# troubleshooting

## JSONArgsRecommended: JSON arguments recommended

bad:

```bash
# Start the SSH and Apache services
CMD service ssh start && /usr/sbin/apache2ctl -D FOREGROUND
```

better:

```bash
CMD ["service ssh start ; /usr/sbin/apache2ctl -D FOREGROUND"]
```

## MultipleInstructionsDisallowed: Multiple CMD instructions should not be used in the same stage

..." because only the last one will be used"

eg. (bad)

```bash
# Start the SSH and Apache services
CMD service ssh start
CMD /usr/sbin/apache2ctl -D FOREGROUND
```

better:
```bash
# Start the SSH and Apache services
CMD ["service ssh start ; /usr/sbin/apache2ctl -D FOREGROUND"]
```

# advanced topic

## force rebuild

```bash
docker compose up --build
```

## force rebuild when a file is changed

```bash
docker compose up --build --watch
```

