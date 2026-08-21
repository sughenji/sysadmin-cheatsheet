```table-of-contents
```
# grep -E

`.*` acts as AND logical operator, with the SAME order, eg:

```bash
sugo@wazuh:~$ grep -E "(nonexistent.*nologin)" /etc/passwd
_apt:x:42:65534::/nonexistent:/usr/sbin/nologin
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
messagebus:x:101:102::/nonexistent:/usr/sbin/nologin
tcpdump:x:107:107::/nonexistent:/usr/sbin/nologin
ntpsec:x:108:108::/nonexistent:/usr/sbin/nologin
syslog:x:109:109::/nonexistent:/usr/sbin/nologin
```

```bash
sugo@wazuh:~$ grep -E "(nologin.*nonexistent)" /etc/passwd
sugo@wazuh:~$
```

