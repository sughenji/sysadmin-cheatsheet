```table-of-contents
```
# decrypt zfs home

```bash
root@maiden:~# zfs mount -l zroot/home/sugo
Enter passphrase for 'zroot/home/sugo':
root@maiden:~# cd /home/sugo/
root@maiden:/home/sugo# ls -la
total 50
drwxr-xr-x  2 sugo sugo    12 Sep  9 17:02 .
drwxr-xr-x  5 root wheel    5 Sep  2 16:23 ..
-rw-------  1 sugo sugo     5 Sep  9 17:02 .bash_history
-rw-r--r--  1 sugo sugo   950 Sep  2 16:21 .cshrc
-rw-r--r--  1 sugo sugo   311 Sep  2 16:21 .login
-rw-r--r--  1 sugo sugo    79 Sep  2 16:21 .login_conf
-rw-------  1 sugo sugo   289 Sep  2 16:21 .mail_aliases
-rw-r--r--  1 sugo sugo   255 Sep  2 16:21 .mailrc
-rw-r--r--  1 sugo sugo   966 Sep  2 16:21 .profile
-rw-------  1 sugo sugo    33 Sep  2 16:47 .sh_history
-rw-r--r--  1 sugo sugo  1003 Sep  2 16:21 .shrc
-rw-r--r--  1 sugo sugo     0 Sep  2 16:39 CRYPTED
```

