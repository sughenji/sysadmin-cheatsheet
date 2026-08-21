```table-of-contents
```

# unit file

## elencare le units

quelle "correnti"

```bash
systemctl list-units
```

tutte (comprese quelle non attivate)

```bash
systemctl list-unit-files
```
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

## manually create service

create a bash script

```bash
[root@dick1 ~]# cat  /usr/local/bin/5min-task.sh
#!/bin/bash
echo "$(date): 5 minutes task executed" >> /var/log/5min-task.log
```

create the unit into directory `/etc/systemd/system/`

```bash
[root@dick1 ~]# cat /etc/systemd/system/five-minutes-task.service
[Unit]
Description=task that runs every 5 minutes
After=network.target

[Service]
ExecStart=/usr/local/bin/5min-task.sh
User=root

[Install]
WantedBy=multi-user.target
```

reload systemctl:

```bash
systemctl daemon-reload
```

now you should see the unit:

```bash
[root@dick1 ~]# systemctl list-unit-files |grep five
five-minutes-task.service                   disabled        enabled
```

enable and execute:

```bash
[root@dick1 ~]# systemctl enable five-minutes-task.service
Created symlink /etc/systemd/system/multi-user.target.wants/five-minutes-task.service → /etc/systemd/system/five-minutes-task.service.
[root@dick1 ~]# systemctl start five-minutes-task.service
[root@dick1 ~]# cat /var/log/5min-task.log
Fri Dec 26 09:16:37 AM CET 2025: 5 minutes task executed
```
# timer

## list timers

```bash
systemctl list-timers
```

![](_attachments/Pasted%20image%2020251226084759.png)
## create timer

```bash
[Unit]
Description=Run Hourly Task 5 minutes
Requires=five-minutes-task.service

[Timer]
OnCalendar=*:0/5

[Install]
WantedBy=timers.target
```

enable and start:

```bash
[root@dick1 ~]# systemctl enable five-minutes-task.timer
[root@dick1 ~]# systemctl start five-minutes-task.timer
[root@dick1 ~]# systemctl status five-minutes-task.timer
● five-minutes-task.timer - Run Hourly Task 5 minutes
     Loaded: loaded (/etc/systemd/system/five-minutes-task.timer; enabled; preset: enabled)
     Active: active (waiting) since Fri 2025-12-26 09:27:18 CET; 3s ago
    Trigger: Fri 2025-12-26 09:30:00 CET; 2min 38s left
   Triggers: ● five-minutes-task.service

Dec 26 09:27:18 dick1 systemd[1]: Started five-minutes-task.timer - Run Hourly Task 5 minutes.
```

check if it is present:

```bash
[root@dick1 ~]# systemctl list-timers |grep five
Fri 2025-12-26 09:30:00 CET 51s left       -                           -            five-minutes-task.timer      five-minutes-task.service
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

