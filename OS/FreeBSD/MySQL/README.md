```table-of-contents
```

# reset mysql password

```bash
root@maiden:# /usr/local/etc/rc.d/mysql-server stop
Stopping mysql.
Waiting for PIDS: 4951.
root@maiden:#
root@maiden:# mysqld_safe --skip-grant-tables &
```

```bash
root@localhost [(none)]> use mysql;
Database changed
root@localhost [(none)]> ALTER USER 'root'@'localhost' IDENTIFIED WITH caching_sha2_password BY 'XXXXXXXXXXXXXXXXX';
Query OK, 0 rows affected (0.02 sec)
root@localhost [(none)]> exit
```

```bash
root@maiden:# /usr/local/etc/rc.d/mysql-server stop
Stopping mysql.
Waiting for PIDS: 5696.
root@maiden:# /usr/local/etc/rc.d/mysql-server start
Starting mysql.
```

