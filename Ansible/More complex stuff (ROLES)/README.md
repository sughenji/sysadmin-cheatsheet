```table-of-contents
```

# general infos

https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_reuse_roles.html#role-directory-structure

# security

ho il mio file `setup.yml`

creo una directory `security` con dentro: `tasks, files, handlers`

```bash
(venv) sugo@GRAVITY:~/ansible$ mkdir -p security/{tasks,files,handlers}
(venv) sugo@GRAVITY:~/ansible$
```

dentro `tasks` creo `main.yml`

```yaml
- include_tasks: sshd.yml
- include_tasks: iptables.yml
```

## sshd

```
(venv) sugo@GRAVITY:~/ansible/security/tasks$ vi sshd.yml
(venv) sugo@GRAVITY:~/ansible/security/tasks$ cat sshd.yml
- name: sshd_config
  ansible.builtin.copy:
    src: sshd_config
    dest: /etc/ssh/sshd_config
    backup: yes
    owner: root
    group: root
    mode: '644'
  notify: restart sshd
(venv) sugo@GRAVITY:~`

```

## iptables

```
(venv) sugo@GRAVITY:~/ansible/security/tasks$ cat iptables.yml
- name: ensure iptables is started and enabled at boot
  ansible.builtin.systemd:
    name: iptables
    state: started
    enabled: yes

- name: iptables.rules
  ansible.builtin.copy:
    src: iptables.rules
    dest: /etc/iptables/iptables.rules
    owner: root
    group: root
    mode: '644'
    backup: yes
  notify: restart iptables
(venv) sugo@GRAVITY:
```

```
(venv) sugo@GRAVITY:~/ansible/security/files$ cat > iptables.rules
*filter
:INPUT ACCEPT [0:0]
:FORWARD ACCEPT [0:0]
:OUTPUT ACCEPT [0:0]
COMMIT
(venv) sugo@GRAVITY:
```

after this, we need to include `security` role in the main `setup.yml`

```bash
(venv) sugo@GRAVITY:~/ansible$ pwd
/home/sugo/ansible
(venv) sugo@GRAVITY:~/ansible$ cat setup.yml
- hosts: main
  roles:
    - hostname
    - security
(venv) sugo@GRAVITY
```

# sysctl

creo il *ruolo*

```bash
(venv) sugo@GRAVITY:~/ansible$ mkdir -p sysctl/{tasks,handlers,files}
(venv) sugo@GRAVITY:~/ansible$
```

creo il **task**

```bash
(venv) sugo@GRAVITY:~/ansible/sysctl/tasks$ cat main.yml
- name: change ip forward
  ansible.builtin.copy:
    src: local.conf
    dest: /etc/sysctl.d/local.conf
    owner: root
    group: root
    mode: '644'
  notify: reload sysctl
```

notare che c'è la direttiva `notify`: questa richiamerà il seguente *handler*

```bash
$ cat handlers/main.yml
- name: reload sysctl
  ansible.builtin.shell: "sysctl --system"
```

file:

```bash
(venv) sugo@GRAVITY:~/ansible/sysctl$ cat files/local.conf
net.ipv4.ip_forward = 0
(venv) sugo@GRAVITY:~/ansible/sysctl$
```

risultato finale:

```bash
(venv) sugo@GRAVITY:~/ansible/sysctl$ tree
.
├── files
│   └── local.conf
├── handlers
│   └── main.yml
└── tasks
    └── main.yml

4 directories, 3 files
(venv) sugo@GRAVITY:~/ansible/sysctl$
```

per eseguire tutto ciò, includiamo il ruolo appena definito (`sysctl`) nel `setup.yml` iniziale:

(per semplicità commento gli altri, anche se NON sarebbe un problema - `ansible` è *idempotente*)

```bash
(venv) sugo@GRAVITY:~/ansible$ cat setup.yml
- hosts: main
  roles:
    #- hostname
    #- security
    - sysctl
(venv) sugo@GRAVITY:~/ansible$
```

execute:

```bash
(venv) sugo@GRAVITY:~/ansible$ ansible-playbook setup.yml

PLAY [main] *****************************************************************************************************************************************************************************************************

TASK [Gathering Facts] ******************************************************************************************************************************************************************************************
[WARNING]: Host 'dick1' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick1]

TASK [sysctl : change ip forward] *******************************************************************************************************************************************************************************
changed: [dick1]

RUNNING HANDLER [sysctl : reload sysctl] ************************************************************************************************************************************************************************
changed: [dick1]

PLAY RECAP ******************************************************************************************************************************************************************************************************
dick1                      : ok=3    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@GRAVITY:~/ansible$
```

result on the target server:

```bash
[root@dick1 sysctl.d]# sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 0
[root@dick1 sysctl.d]#
```

