```table-of-contents
```

# restic create repository

```bash
restic -p /root/.restic_password -r sftp://backup_username@1.2.3.4/home/backup_username/ init
```

# restic backup

```bash
restic -p /root/.restic_password  -r sftp://backup_username@1.2.3.4/home/backup_username/  backup /etc /var/backups
```

# put restic password in variable

```bash
# unset HISTFILE
export RESTIC_PASSWORD=superSecretPassword
```
# restic forget

Remember to actually prune data!

```bash
restic -p /root/.restic_password  -r sftp://backup_username@1.2.3.4/home/backup_username/ forget --keep-daily 6 --keep-weekly 2 --prune
```

# restic check

```bash
restic -p /root/.restic_password -r ... check
```

If you want a more reliable check, please add `--read-data`
 
# restic check several repos

(Passwords are store on encrypted luks device)

```bash
#!/bin/bash

# first, we need to unlock our vault

/usr/sbin/cryptsetup open --type luks /root/scripts/vaultfile myvault

/usr/bin/mount /dev/mapper/myvault /mnt/vault

# read repository's pass from file and start checking

for i in $(cat /mnt/vault/data.txt); do
        ACCOUNT=`echo $i | awk -F ',' '{ print $1 }'`
        KEY=`echo $i | awk -F ',' '{ print $2 }'`
        export RESTIC_PASSWORD_COMMAND="echo $KEY"
        echo "Checking repository: $ACCOUNT"
        restic check -r /home/$ACCOUNT
        if [ $? -ne 0 ]; then
                echo "Errors detected"!
        fi
done

# umount vault

/bin/umount /mnt/vault

# close vault

/usr/sbin/cryptsetup close myvault
```

# restic script on gravity

```
S C:\scripts> Get-Content .\restic_backup.bat
restic -r E:\ backup D:\cellulari D:\data D:\guitar D:\immagini D:\Listening D:\software D:\tmrc D:\video --exclude-file C:\scripts\restic_exclude.txt
restic -r E:\ forget --keep-yearly 12 --prune --cleanup-cache
```

```
PS C:\scripts> Get-Content C:\scripts\restic_exclude.txt
D:\tmrc\hacking\Br........
"D:\tmrc\hacking\The .........\labs"
D:\tmrc\hacking\wordlist
```

# restore a single folder (on windows)

```powershell
restic -r . restore e66910e7 --target d:/data/sugo/backup --include "/D/data/sugo/github_repositories/some"
enter password for repository:
```

# restore a single file (linux)

```bash
/share/CACHEDEV1_DATA/admin/restic -r sftp://xxxxxx@xxxxxxxxx.your-storagebox.de/ restore  038fbb47 --target /share/CACHEDEV1_DATA/homes/restore --include "/share/external/DEV3301_2/databases/blah/superdatabase.sql"
```

# copy a single snapshot to a different repository

let's say your source repo is the current working dir (`.`), the command to copy snapshot `a148dbcf` to a remote repo through SFTP is:

```
restic --from-repo . copy -r sftp://user@user.your-remote-storage.de/ a148dbcf
```

# hardening repository server

To allow only **SFTP** access, no shell:

- create a dedicated group (eg. `resticusers`)
- add every user to that group (`usermod -a -G resticusers res_gravity`)
- configure every restic user with no shell (`chsh -s /usr/sbin/nologin res_gravity`)
- set root:root on `/home/res_gravity`
- set 755 on `/home/gravity`
- add this configuration to sshd server:

```
Match Group resticusers
    ChrootDirectory /home/%u
    ForceCommand internal-sftp
    AllowTcpForwarding no
    X11Forwarding no
```
# troubleshooting
## no space left on repository

first:

```bash
restic -r sftp://xxxx@xxxxx.your-storagebox.de/ prune --unsafe-recover-no-free-space blah
```

(`blah` is just a random ID)

`restic` will answer with an *actual* ID:

```bash
repository dcb067c6 opened (version 2, compression level auto)
Fatal: must pass id 'dcb067cxxxxxxxxxxxx' to --unsafe-recover-no-free-space
```

...just repeat the above command with the given ID:

```bash
restic -r sftp://xxxx@xxxxx.your-storagebox.de/ prune --unsafe-recover-no-free-space dcb067cxxxxxxxxxxxx 
```
