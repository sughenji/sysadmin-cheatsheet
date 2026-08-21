```table-of-contents
```
# role directory structure

to create a role, create a directory with the name of role, eg `hostname` (perché il suo scopo dovrebbe essere quello di impostare l'hostname del target)

inside that directory, create a subfolder `tasks`

```bash
(venv) sugo@GRAVITY:~/ansible$ mkdir -p hostname/tasks
(venv) sugo@GRAVITY:~/ansible$
```

```bash
hostname
    tasks
        main.yml
```
# main.yml

inside `tasks`, define the tasks in `main.yml`

```yml
- name: set hostname
  ansible.builtin.hostname:
    name: dick1
    use: systemd

- name: google-dns
  ansible.builtin.lineinfile:
    path: /etc/hosts
    line: 4.4.4.4 google-dns

- name: opendns-dns
  ansible.builtin.lineinfile:
    path: /etc/hosts
    line: 208.67.222.222 opendns
```
# create a playbook

```bash
(venv) sugo@GRAVITY:~/ansible$ cat setup.yml
- hosts: main
  roles:
    - hostname
(venv) sugo@GRAVITY:~/ansible
```

sarà applicato agli hosts definiti in `main` (ossia SOLO `dick1)

il ruolo sarà `hostname`
# execute playbook

```bash
(venv) sugo@GRAVITY:~/ansible$ ansible-playbook  setup.yml

PLAY [main] *****************************************************************************************************************************************************************************************************

TASK [Gathering Facts] ******************************************************************************************************************************************************************************************
[WARNING]: Host 'dick1' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick1]

TASK [hostname : set hostname] **********************************************************************************************************************************************************************************
ok: [dick1]

TASK [hostname : google-dns] ************************************************************************************************************************************************************************************
changed: [dick1]

TASK [hostname : opendns-dns] ***********************************************************************************************************************************************************************************
changed: [dick1]

PLAY RECAP ******************************************************************************************************************************************************************************************************
dick1                      : ok=4    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@GRAVITY:~/ansible$ 
```
# result:

```bash
[root@dick1 ~]# cat /etc/hosts
127.0.0.1       localhost
127.0.1.1       lesbian

# The following lines are desirable for IPv6 capable hosts
::1     localhost ip6-localhost ip6-loopback
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
4.4.4.4 google-dns
208.67.222.222 opendns
```



