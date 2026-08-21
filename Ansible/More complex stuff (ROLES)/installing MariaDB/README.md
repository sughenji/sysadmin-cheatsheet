```table-of-contents
```

# role

```yml
(venv) sugo@GRAVITY:~/ansible$ mkdir -p mariadb/{tasks,files,handlers,defaults}
(venv) sugo@GRAVITY:~/ansible$

```

the **default** folder is for storing variables that don't require user input
# install mariadb and some other stuff

**note**

the playbook is divided in few parts:

- the "main" part which handles the packages installation, cronjobs, and so on...
- the "databases" part which handles the creation of databases...
- the "users" part which handles the privileges...

```bash
(venv) sugo@GRAVITY:~/ansible$ cat mariadb/tasks/main.yml
- name: check if mariadb is initialized
  stat: path=/root/mariadb_initialized_true
  ignore_errors: true
  register: mariadb_initialized_true

- name: install mariadb
  ansible.builtin.apt:
    update_cache: yes
    name:
      - mariadb-server
      - python3-pymysql
    state: present

- name: initialize mariadb
  ansible.builtin.shell: "mariadb-install-db --user=mysql --basedir=/usr --datadir=/var/lib/mysql"
  when: mariadb_initialized_true.stat.exists == false

- name: ensure mariadb is started and enabled at boot
  ansible.builtin.systemd:
    name: mariadb
    state: started
    enabled: yes

- name: set root user password
  community.mysql.mysql_user:
    login_user: root
    login_unix_socket: "/run/mysqld/mysqld.sock"
    name: root
    password: "{{ mariadb_root_password }}"
    host_all: yes
    state: present
  when: mariadb_initialized_true.stat.exists == false

- name: removes anonymous user account
  community.mysql.mysql_user:
    login_user: root
    login_password: "{{ mariadb_root_password }}"
    name: ""
    host_all: yes
    state: absent
    login_unix_socket: "/run/mysqld/mysqld.sock"
  when: mariadb_initialized_true.stat.exists == false

- name: set up databases
  include_tasks: databases.yml

- name: set up users
  include_tasks: users.yml

- name: backup script
  ansible.builtin.copy:
    src: files/mariadb-dump-all-databases.sh
    dest: /root/scripts/mariadb-dump-all-databases.sh
    owner: root
    group: root
    mode: '700'

- name: add backup to crontab
  ansible.builtin.cron:
    name: mariadb dump all databases
    minute: "01"
    hour: "3"
    user: root
    job: "/root/scripts/mariadb-dump-all-databases.sh > /dev/null 2>&1"

- name: create mariadb_initialized_true
  ansible.builtin.file:
    path: /root/mariadb_initialized_true
    state: touch
  when: mariadb_initialized_true.stat.exists == false

- name: set immutable attribute
  ansible.builtin.file:
    path: /root/mariadb_initialized_true
    attributes: i
  when: mariadb_initialized_true.stat.exists == false
(venv) sugo@GRAVITY:~/ansible$
```

## troubleshooting

ottengo questo errore:

```
TASK [mariadb : set root user password] *************************************************************************************************************************************************************************
[ERROR]: Task failed: Module failed: unable to connect to database, check login_user and login_password are correct or /root/.my.cnf has the credentials. Exception message: (1045, "Access denied for user 'root'@'localhost' (using password: NO)")
Origin: /home/sugo/ansible/mariadb/tasks/main.yml:24:3

22     enabled: yes
23
24 - name: set root user password
     ^ column 3

fatal: [dick1]: FAILED! => {"changed": false, "msg": "unable to connect to database, check login_user and login_password are correct or /root/.my.cnf has the credentials. Exception message: (1045, \"Access denied for user 'root'@'localhost' (using password: NO)\")"}
```

evidentemente la password NON è quella che io speravo.

carico `mariadb` senza la tabella `grant`, rilevo che il database `backups` è stato persino creato:

```bash
[root@dick1 scripts]# mysqld_safe --skip-grant-tables --skip-networking &
[1] 12904
Welcome to the MariaDB monitor.  Commands end with ; or \g.
Your MariaDB connection id is 3
Server version: 10.11.14-MariaDB-0+deb12u2 Debian 12

Copyright (c) 2000, 2018, Oracle, MariaDB Corporation Ab and others.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

MariaDB [(none)]> show databases;
+--------------------+
| Database           |
+--------------------+
| backups            |
| information_schema |
| mysql              |
| performance_schema |
| sys                |
+--------------------+
5 rows in set (0.001 sec)

```

```bash
MariaDB [mysql]> select Host,User,Password from user;
+--------------+---------------+-------------------------------------------+
| Host         | User          | Password                                  |
+--------------+---------------+-------------------------------------------+
| localhost    | mariadb.sys   |                                           |
| localhost    | root          | *F722167DE0FFF1AE91819FAD8133848E7545234F |
| localhost    | mysql         | invalid                                   |
| localhost    | backup_script | *FFE7C332E77B0432614E4FE8F163CE9A816A1166 |
| 192.168.88.% | backup_script | *FFE7C332E77B0432614E4FE8F163CE9A816A1166 |
+--------------+---------------+-------------------------------------------+
5 rows in set (0.001 sec)
```

per risolvere, ho modificato a mano le credenziali di `root` e `backup_script`:

```bash
MariaDB [(none)]> flush privileges;
Query OK, 0 rows affected (0.001 sec)

MariaDB [(none)]> alter user 'root'@'localhost' identified by 'mammete';
Query OK, 0 rows affected (0.009 sec)

MariaDB [(none)]> alter user 'backup_script'@'localhost' identified by 'sorete';
Query OK, 0 rows affected (0.002 sec)

MariaDB [(none)]> exit
Bye

```

...e poi il playbook è andato lisco.
# create a database and a table

```bash
(venv) sugo@GRAVITY:~/ansible$ cat mariadb/tasks/databases.yml
- name: copy script for backups
  ansible.builtin.copy:
    src: files/backups.sql
    dest: /tmp/backups.sql
    owner: root
    group: root
    mode: '644'

- name: create databases
  community.mysql.mysql_db:
    login_user: root
    login_password: "{{ mariadb_root_password }}"
    name:
      - backups
    state: import
    target: /tmp/backups.sql
      #  no_log: true
(venv) sugo@GRAVITY:~/ansible$
```

# create users

```bash
(venv) sugo@GRAVITY:~/ansible$ cat mariadb/tasks/users.yml
- name: check for database user 'backup_script@localhost'
  community.mysql.mysql_user:
    login_user: root
    login_password: "{{ mariadb_root_password }}"
    name: backup_script
    password: "{{ mariadb_backup_script_password }}"
    host: "localhost"
    priv: 'backups.*:ALL'
    state: present
      #  no_log: true

- name: check for database user 'backup_script@192.168.88.0/24'
  community.mysql.mysql_user:
    login_user: root
    login_password: "{{ mariadb_root_password }}"
    name: backup_script
    password: "{{ mariadb_backup_script_password }}"
    host: "192.168.88.%"
    priv: 'backups.*:ALL'
    state: present
      #  no_log: true
(venv) sugo@GRAVITY:~/ansible$
```

# test su VM vergine

## trixie

```bash
e$ cat /home/sugo/.ssh/config
Host dick1
        User root
        Hostname 192.168.88.40
Host trixie
        User root
        Hostname 192.168.88.64
```

hosts:

```bash
$ cat hosts
[main]
dick1

[databases]
trixie

[webservers]
ws1
ws2
ws3
```

test with `ping` module:

```bash
$ ansible databases -m ping
[WARNING]: Host 'trixie' is using the discovered Python interpreter at '/usr/bin/python3.13', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
trixie | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3.13"
    },
    "changed": false,
    "ping": "pong"
}
```

edito il file `setup.yml` in modo che contenga solo "databases" e non più  "main"

![](_attachments/Pasted%20image%2020251011103137.png)

