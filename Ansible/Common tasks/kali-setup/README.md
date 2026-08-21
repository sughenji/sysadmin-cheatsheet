```table-of-contents
```
# descrizione generale

piccolo playbook per setuppare kali (host: `fugazi`)

# playbook

```yml
$ cat setup-kali.yml
---
- name: Initial kali setup
  hosts: fugazi
  become: true
  become_method: su
  gather_facts: no
  roles:
    - kali-setup
```

# host_vars

(per i parametri di connessione)

```bash
(venv) sugo@GRAVITY:~/ansible$ tree host_vars/
host_vars/
└── fugazi
    └── vault.yml

2 directories, 1 file
(venv) sugo@GRAVITY:~/ansible$
```

```bash
(venv) sugo@GRAVITY:~/ansible$ ansible-vault view host_vars/fugazi/vault.yml
ansible_user: sugo
ansible_password: xxxxxxx
ansible_become_password: xxxxxxxx
(venv) sugo@GRAVITY:~/ansible$
```

# role


```yml
(venv) sugo@GRAVITY:~/ansible$ tree kali-setup/
kali-setup/
└── tasks
    └── main.yml

2 directories, 1 file
(venv) sugo@GRAVITY:~/ansible$
```

# task

```bash
(venv) sugo@GRAVITY:~/ansible$ cat kali-setup/tasks/main.yml
- name: install my favorite packages
  ansible.builtin.apt:
    pkg:
      - nmap
      - tshark
      - net-tools
      - whois
    state: present
    update_cache: true
(venv) sugo@GRAVITY:~/ansible$
```


