```table-of-contents
```

# unit file
## display configuration

```bash
root@validator:~# systemctl cat fort
# /lib/systemd/system/fort.service
[Unit]
Description=FORT RPKI validator
Documentation=man:fort(8)
Documentation=https://nicmx.github.io/FORT-validator/
After=network.target

[Service]
ExecStart=/usr/bin/fort --configuration-file /etc/fort/config.json
Type=exec
User=fort
Restart=on-failure
ConfigurationDirectory=fort
StateDirectory=fort
..
..
..
```

## adding stuff to configuration

```bash
systemctl edit fort
```

this will **create** the file `/etc/systemd/system/fort.service.d/override.conf`, and the configuration will be **added** to the current one.

if you want to actually change some parameter:

```bash
systemctl edit --full fort
```

**remember to restart things:**

```bash
systemctl daemon-reload
systemctl restart fort
```

# troubleshooting

## read-only

may depend on this directive:

```bash
..
..
ProtectSystem=strict
```

If you want to *relax* this, you can configure:

```bash
..
..
ProtectSystem=Off
ReadWritePaths=/var/fort
..
..
```

