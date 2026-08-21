```table-of-contents
```
# enable network traffic with host

```bash
sugo@GRAVITY:/mnt/c/Users/sugo$ cat .wslconfig
[wsl2]
networkingMode=mirrored
```

from elevated prompt: `wsl --shutdown` and restart wsl

# permission issues (enable metadata)

add `automount` config

```
$ cat /etc/wsl.conf
[boot]
systemd=true
[automount] <===
options = "metadata" <===
```

from elevated prompt: `wsl --shutdown` and restart wsl

# scroll pageUp/down

Ctrl+Shift+PageUp/Down