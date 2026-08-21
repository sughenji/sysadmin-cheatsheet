```table-of-contents
```

Come specificare le credenziali?
# farsi promptare le password via CLI:

```bash
$ ansible-playbook -i hosts setup-kali.yml --ask-pass --ask-become-pass
SSH password:
BECOME password[defaults to SSH password]:
```

giusto come riferimento, il playbook è così:

```yml
(venv) sugo@GRAVITY:~/ansible$ cat setup-kali.yml
---
- name: Initial kali setup
  hosts: fugazi <==============
  become: true
  become_method: su
  gather_facts: no
  roles:
    - kali-setup
(venv) sugo@GRAVITY:~/ansible$
```

# sudo/su

di default viene usato `sudo`. Se invece il pacchetto `sudo` non è installato, bisogna specificare che si vuole usare `su -` con la direttiva: `become_method: su`
# put credentials in hosts inventory

sono ovviamente in chiaro...

```bash
(venv) sugo@GRAVITY:~/ansible/working_with_files$ cat ../hosts
[main]
dick1
dick2 ansible_user=sugo ansible_password=blaaaaah
```

# use .ssh/config

è implicito che la chiave ssh è stata già installata nel target

```bash
(venv) sugo@GRAVITY:~$ cat .ssh/config
Host dick1
        User root
        Hostname 192.168.88.40
Host trixie
        User sugo
        Hostname 192.168.88.64
Host maiden
        User sugo
        Hostname 192.168.88.57
Host dick2
        User sugo
```

# ask ssh password explicitly

```bash
$ ansible-playbook create-empty-files.yml  -i ../hosts --ask-pass
SSH password:
```

(l'esempio di cui sopra userà di default lo stesso utente del "control node" o, in alternativa, quello specificato in `.ssh/config`)


# DNS / hostname

you can edit your `/etc/hosts` file or configure the ip address of a particular host, like:

```bash
Host dick2
        Hostname 192.168.88.58
```

so, `ping dick2` will not resolve, but `ssh dick2` will.

# vault

creo un vault "apposta", usando la password di cifratura già esistente in `.vault_password`

```bash
$ ansible-vault create vars.yml --vault-password-file ../.vault_password
```

il contenuto del file è

```bash
(ansible) sugo@inversion:~/ansible/working_with_files$ ansible-vault view vars.yml
Vault password:
ansible_user: antani
ansible_password: sblinda

```

una volta cifrato, il file appare così:

```yml
(ansible) sugo@inversion:~/ansible/working_with_files$ cat vars.yml
$ANSIBLE_VAULT;1.1;AES256
38653564643533323465663731646363623732633533633766653734396330396132333939303934
3462343465356662396332613233316161633839613539390a363537303365623533333531323232
63363662306366313435343765366139663330383936616435636161336139343838343831656462
3835356130396366370a326165346331633532366635313361663430306463303235373033353763
38383937663531306139373137363535653737623933653938343766613338666637643562393566
6662306362353135616634303835313066336263316566373637
(ansible) sugo@inversion:~/ansible/working_with_files$
```

per referenziare le credenziali nel mio playbook:

```bash
(ansible) sugo@inversion:~/ansible/working_with_files$ cat create-empty-file.yml
- name: Playbook for creating empty file
  hosts: dick2
  vars_files:
    - vars.yml


  tasks:
  - name: create an empty file
    ansible.builtin.file:
      path: /tmp/testsugo
      state: touch

```

run the playbook (and enter the vault's pass!)

```bash
$ ansible-playbook create-empty-file.yml -i ../inventory.yml --ask-vault-pass
Vault password:
```

# put both credentials in variables

put password in inventory

```
(ansible) sugo@inversion:~/ansible/working_with_files$ cat ../inventory.yml
ungrouped:
  hosts:
    dick2:
      ansible_password: '{{ dick2_pass }}'

```

the playbook has a reference to vars_files:

```
(ansible) sugo@inversion:~/ansible/working_with_files$ cat vars2.yml
dick2_user: antani
dick2_pass: sblinda
```

the actual playbook

```
(ansible) sugo@inversion:~/ansible/working_with_files$ cat create-empty-file2.yml
- name: Playbook for creating empty file
  hosts: dick2
  remote_user: '{{ dick2_user }}'
  #ansible_password: '{{ dick2_pass }}'
  vars_files:
    - vars2.yml


  tasks:
  - name: create an empty file
    ansible.builtin.file:
      path: /tmp/testsugo
      state: touch

```

# other tips with vars

```
..
..
ansible_ssh_common_args='-o StrictHostKeyChecking=no'
..
..
```
# troubleshooting

## WARNING: Host 'xxx' is using the discovered Python interpreter at

the actual Python binary is, for example, in `/usr/bin/python3`

```bash
antani@dick2:~$ which python
antani@dick2:~$ which python3
/usr/bin/python3
```

put this in Inventory file:

```(venv) sugo@GRAVITY:~/ansible$ cat hosts
[main]
dick1
..
..
dick2 ansible_user=antani ansible_pass=xxxx

..
..
..

[main:vars]
ansible_python_interpreter=/usr/bin/python3 <==================
```



