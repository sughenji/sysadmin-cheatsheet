```table-of-contents
```
# important node for server maiden

home directory for user `sugo` uses **ZFS encryption**

because of this, before launching any playbook, keep in mind that `/home/sugo` should be *unleashed* (if you want to gain initial access as user `sugo`, of course)

```bash
root@maiden:~# zfs mount -l zroot/home/sugo
Enter passphrase for 'zroot/home/sugo':
```

# directory structure

```bash
(venv) sugo@GRAVITY:~/ansible$ tree bsdmailserver/
bsdmailserver/
├── defaults
│   └── main.yml
├── tasks
│   └── main.yml
└── vars
    └── main.yml

4 directories, 3 files
(venv) sugo@GRAVITY:~/ansible$
```
# defaults

put credentials in vault:

```bash
$ ansible-vault encrypt_string --name 'sugo@maiden'
$ ansible-vault encrypt_string --name 'root@maiden'
```

put data blobs in file `bsdmailserver/defaults/main.yml`

```bash
(venv) sugo@GRAVITY:~/ansible/bsdmailserver$ cat defaults/main.yml
ansible_ssh_user: sugo
ansible_ssh_pass: !vault |
          $ANSIBLE_VAULT;1.1;AES256
          6666664..........
          
ansible_become_pass: !vault |
          $ANSIBLE_VAULT;1.1;AES256
          64............
          6338
(venv) sugo@GRAVITY:~/ansible/bsdmailserver$
```

# vars

just for domain name:

```bash
(venv) sugo@GRAVITY:~/ansible/bsdmailserver/vars$ cat main.yml
domain_name: sugodipesce.net
(venv) sugo@GRAVITY:~/ansible/bsdmailserver/vars$
```
# playbook

metto nel playbook le direttive "become", per evitare di ripeterle dentro ogni task

```bash
(venv) sugo@GRAVITY:~/ansible$ cat setup-bsdmailserver.yml
- hosts: mail
  become: true
  become_method: su
  gather_facts: no
  roles:
    - bsdmailserver
(venv) sugo@GRAVITY:~/ansible$
```

# task

il task presuppone che non vi sia ancora `python` installato sul target...

questa configurazione usa gli utenti **locali** del sistema..

```bash
(venv) sugo@GRAVITY:~/ansible/bsdmailserver/tasks$ cat main.yml
- name: raw script to install Python
  ansible.builtin.raw: pkg install -y python3
- name: Dovecot install
  pkgng:
    name: dovecot
    state: latest
- name: Postfix install
  pkgng:
    name: postfix
    state: latest
- name: Postfix create service in rc.conf
  ansible.builtin.blockinfile:
    path: /etc/rc.conf
    block: |
      postfix_enable="YES"
      sendmail_enable="NONE"
- name: Dovecot create service in rc.conf
  lineinfile:
    dest: /etc/rc.conf
    line: 'dovecot_enable="YES"'
- name: Postfix configure mydomain in main.cf
  ansible.builtin.lineinfile:
    path: /usr/local/etc/postfix/main.cf
    regexp: '^#mydomain'
    line: 'mydomain = {{ domain_name }}'
- name: Postfix configure mydestination in main.cf
  ansible.builtin.lineinfile:
    path: /usr/local/etc/postfix/main.cf
    regexp: '^#mydestination'
    line: 'mydestination = {{ domain_name }}'
- name: Postfix start service
  ansible.builtin.raw: postfix start
- name: Postfix run newaliases
  ansible.builtin.raw: newaliases
- name: Postfix configure maildir format
  ansible.builtin.lineinfile:
    path: /usr/local/etc/postfix/main.cf
    regexp: '^#home_mailbox'
    line: 'home_mailbox = Maildir/'
- name: Dovecot initial configuration
  ansible.builtin.raw: cp -R /usr/local/etc/dovecot/example-config/* /usr/local/etc/dovecot/
- name: Dovecot disable SSL configuration
  command: mv /usr/local/etc/dovecot/conf.d/10-ssl.conf /usr/local/etc/dovecot/conf.d/10-ssl.conf.disabled
- name: Dovecot enable plaintext authentication
  ansible.builtin.lineinfile:
    path: /usr/local/etc/dovecot/conf.d/10-auth.conf
    regexp: '^#disable_plaintext_auth'
    line: 'disable_plaintext_auth = no'
- name: Dovecot start service
  ansible.builtin.raw: /usr/local/etc/rc.d/dovecot start
```

# uninstall

```bash
(venv) sugo@GRAVITY:~/ansible/undobsdmailserver/tasks$ cat main.yml
- name: Delete services in rc.conf
  ansible.builtin.lineinfile:
    path: /etc/rc.conf
    regexp: '(^postfix|^sendmail|^dovecot|ANSIBLE)'
    state: absent
- name: Postfix restore conf
  command: cp /usr/local/etc/postfix/main.cf.sample /usr/local/etc/postfix/main.cf
- name: Stopping Postfix
  ansible.builtin.raw: postfix stop
- name: Stopping Dovecot
  ansible.builtin.raw: /usr/local/etc/rc.d/dovecot stop
- name: Dovecot remove conf
  command: rm -rf /usr/local/etc/dovecot/*
- name: Dovecot uninstalling
  pkgng:
    name: dovecot
    state: absent
- name: Postfix uninstalling
  pkgng:
    name: postfix
    state: absent  
(venv) sugo@GRAVITY:~/ansible/undobsdmailserver/tasks$
```

to undo every operation:

```bash
(venv) sugo@GRAVITY:~/ansible$ cat uninstall-bsdmailserver.yml
- hosts: mail
  become: true
  become_method: su
  roles:
    - undobsdmailserver
(venv) sugo@GRAVITY:~/ansible$
```


