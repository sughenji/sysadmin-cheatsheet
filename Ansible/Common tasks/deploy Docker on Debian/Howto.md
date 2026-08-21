```table-of-contents
```
# descrizione

sto scrivendo un playbook per installare Docker su più nodi

# venv

avvio il venv (già creato in precedenza)

```bash
sugo@inversion:~/ansible$ source .venv/bin/activate
(.venv) sugo@inversion:~/ansible$
```
# inventory

nella directory principale `ansible` creo l'inventory

```bash
(.venv) sugo@inversion:~/ansible/playbooks$ cat ../inventory
[dick]
#dick1
dick2
dick3
```

per il momento escludo `dick1`

~~TODO: impostare una condizione per cui, se esiste ad esempio il file `/etc/apt/sources.list.d/docker.sources`, non bisogna fare nulla~~
FATTO nella versione 4 del playbook!

# SSH config

nella mia home (control node) ho già definito hostname->ip:

```bash
$ cat /home/sugo/.ssh/config
Host dick1
        Hostname 192.168.88.40
Host dick2
        Hostname 192.168.88.58
Host dick3
        Hostname 192.168.88.30
```

ci ho copiato le chiavi con `ssh-copy-id`

## ssh-agent

```bash
(.venv) sugo@inversion:~/ansible/playbooks$ eval $(ssh-agent)
Agent pid 10641
```

## carico la mia key privata

```bash
(.venv) sugo@inversion:~/ansible/playbooks$ ssh-add /home/sugo/.ssh/id_ecdsa
Enter passphrase for /home/sugo/.ssh/id_ecdsa:
Identity added: /home/sugo/.ssh/id_ecdsa (sugo@inversion)
```
# guida

https://docs.docker.com/engine/install/debian/

# playbook

## version1

accertarsi che i pacchetti citati nella guida NON siano installati

```yml
---
- name: install Docker
  hosts: dick
  become: true
  
  tasks:
    - name: make sure old packages are not present
      apt:
        pkg:
          - docker.io
          - docker-compose
          - docker-doc
          - podman-docker
          - containerd
          -  runc
        state: absent
```


## errore!

```bash
(.venv) sugo@inversion:~/ansible/playbooks$ ansible-playbook -i ../inventory install-docker-on-debian.yml

PLAY [install Docker] *********************************************************************************************************************************************

TASK [Gathering Facts] ********************************************************************************************************************************************
[WARNING]: Host 'dick2' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
[ERROR]: Task failed: Action failed: The following modules failed to execute: ansible.legacy.setup.

Task failed: Action failed.

<<< caused by >>>

The following modules failed to execute: ansible.legacy.setup.

+--[ Sub-Event 1 of 1 ]---
|
| Module result deserialization failed: No start of json char found See stdout/stderr for the returned output.
|
+--[ End Sub-Event ]---

fatal: [dick2]: FAILED! => {"ansible_facts": {}, "changed": false, "failed_modules": {"ansible.legacy.setup": {"ansible_facts": {"discovered_interpreter_python": "/usr/bin/python3.11"}, "exception": "(traceback unavailable)", "failed": true, "module_stderr": "Shared connection to 192.168.88.58 closed.\r\n", "module_stdout": "/bin/sh: 1: sudo: not found\r\n", "msg": "Module result deserialization failed: No start of json char found", "rc": 127}}, "msg": "The following modules failed to execute: ansible.legacy.setup."}

```

leggendo **bene**, dice che non trova `sudo`

imposto `become_method: su`

## version2

```yml
---
- name: install Docker
  hosts: dick
  become: true
  become_method: su

  tasks:
    - name: make sure old packages are not present
      apt:
        pkg:
          - docker.io
          - docker-compose
          - docker-doc
          - podman-docker
          - containerd
          -  runc
        state: absent

```

fallisce ancora:

```bash
[WARNING]: Host 'dick2' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
[ERROR]: Task failed: Timeout (12s) waiting for privilege escalation prompt:
fatal: [dick2]: UNREACHABLE! => {"changed": false, "msg": "Task failed: Timeout (12s) waiting for privilege escalation prompt:", "unreachable": true}
[WARNING]: Host 'dick3' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
fatal: [dick3]: UNREACHABLE! => {"changed": false, "msg": "Task failed: Timeout (12s) waiting for privilege escalation prompt:", "unreachable": true}
```

...in quanto gli abbiamo detto di usare `su` ma non gli abbiamo dato la password!

ce la possiamo far promptare con `-K`

## version3

..in realtà il playbook è lo stesso di `version2`, ma l'ho lanciato con:

```bash
$ ansible-playbook -i ../inventory install-docker-on-debian.yml  -K
```

## version4: check if Docker is already present!

```yml
---
- name: install Docker
  hosts: dick
  become: true
  become_method: su

  tasks:
    - name: check if Docker is already OK
      stat: path=/etc/apt/sources.list.d/docker.list
      register: docker_installed_true
    - name: make sure old packages are not present
      apt:
        pkg:
          - docker.io
          - docker-compose
          - docker-doc
          - podman-docker
          - containerd
          -  runc
        state: absent
      when: docker_installed_true.stat.exists == false
```

## version5: add repository...

```yml
---
- name: install Docker
  hosts: dick
  become: true
  become_method: su

  tasks:
    - name: check if Docker is already OK
      stat: path=/etc/apt/sources.list.d/docker.list
      register: docker_installed_true
    - name: make sure old packages are not present
      apt:
        pkg:
          - docker.io
          - docker-compose
          - docker-doc
          - podman-docker
          - containerd
          -  runc
        state: absent
      when: docker_installed_true.stat.exists == false
    - name: install ca-certificates curl
      apt:
        pkg:
          - ca-certificates
          - curl
        state: present
        update_cache: true
      when: docker_installed_true.stat.exists == false
    - name: create keyrings directory
      ansible.builtin.file:
        path: /etc/apt/keyrings
        mode: '0755'
      when: docker_installed_true.stat.exists == false
    - name: copy gpg key
      ansible.builtin.copy:
        src: files/gpg
        dest: /etc/apt/keyrings/docker.asc
        mode: '0644'
      when: docker_installed_true.stat.exists == false
    - name: add Docker repository
      ansible.builtin.copy:
        src: files/docker.sources
        dest: /etc/apt/sources.list.d/docker.sources
        owner: root
        group: root
        mode: '0644'
      when: docker_installed_true.stat.exists == false
```

(ho creato la directory `files/` con dentro: `gpg` e `docker.sources`)

## version5

come condizione, verifico sia la presenza di `docker.sources` che `docker.list` tramite altro modulo (`find`)

## version6

finale, alcuni ritocchi

### docker.sourcs

```bash
(.venv) sugo@inversion:~/ansible/playbooks$ cat files/docker.sources
Types: deb
URIs: https://download.docker.com/linux/debian
Suites: bookworm
Components: stable
Architectures: amd64
Signed-By: /etc/apt/keyrings/docker.asc
```

tutto statico, senza usare variabili per ora

### playbook

```yml
---
- name: install Docker
  hosts: dick
  become: true
  become_method: su

  tasks:
    - name: check if Docker is already OK
      find:
        paths: /etc/apt/sources.list.d/
        patterns: 'docker.*'
      register: docker_source_files
    - name: Set docker_installed_true
      set_fact:
        docker_installed_true: "{{ docker_source_files.matched > 0 }}"
    - name: make sure old packages are not present
      apt:
        pkg:
          - docker.io
          - docker-compose
          - docker-doc
          - podman-docker
          - containerd
          - runc
        state: absent
      when: not docker_installed_true
    - name: install ca-certificates curl
      apt:
        pkg:
          - ca-certificates
          - curl
        state: present
        update_cache: true
      when: not docker_installed_true
    - name: create keyrings directory
      ansible.builtin.file:
        path: /etc/apt/keyrings
        mode: '0755'
      when: not docker_installed_true
    - name: copy gpg key
      ansible.builtin.copy:
        src: files/gpg
        dest: /etc/apt/keyrings/docker.asc
        mode: '0644'
      when: not docker_installed_true
    - name: add Docker repository
      ansible.builtin.copy:
        src: files/docker.sources
        dest: /etc/apt/sources.list.d/docker.sources
        owner: root
        group: root
        mode: '0644'
      when: not docker_installed_true
    - name: install Docker packages
      apt:
        pkg:
          - docker-ce
          - docker-ce-cli
          - containerd.io
          - docker-buildx-plugin
          - docker-compose-plugin
        state: present
        update_cache: true
      when: not docker_installed_true
```

risultato?

```bash
(.venv) sugo@inversion:~/ansible/playbooks$ ansible-playbook -i ../inventory install-docker-on-debian.yml -K
BECOME password:

PLAY [install Docker] *********************************************************************************************************************************************

TASK [Gathering Facts] ********************************************************************************************************************************************
[WARNING]: Host 'dick3' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick3]
[WARNING]: Host 'dick2' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick2]
[WARNING]: Host 'dick1' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick1]

TASK [check if Docker is already OK] ******************************************************************************************************************************
ok: [dick1]
ok: [dick3]
ok: [dick2]

TASK [Set docker_installed_true] **********************************************************************************************************************************
ok: [dick1]
ok: [dick2]
ok: [dick3]

TASK [make sure old packages are not present] *********************************************************************************************************************
skipping: [dick1]
ok: [dick2]
ok: [dick3]

TASK [install ca-certificates curl] *******************************************************************************************************************************
skipping: [dick1]
ok: [dick3]
ok: [dick2]

TASK [create keyrings directory] **********************************************************************************************************************************
skipping: [dick1]
ok: [dick3]
ok: [dick2]

TASK [copy gpg key] ***********************************************************************************************************************************************
skipping: [dick1]
ok: [dick2]
ok: [dick3]

TASK [add Docker repository] **************************************************************************************************************************************
skipping: [dick1]
changed: [dick3]
changed: [dick2]

TASK [install Docker packages] ************************************************************************************************************************************
skipping: [dick1]
changed: [dick3]
changed: [dick2]

PLAY RECAP ********************************************************************************************************************************************************
dick1                      : ok=3    changed=0    unreachable=0    failed=0    skipped=6    rescued=0    ignored=0
dick2                      : ok=9    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
dick3                      : ok=9    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
```




