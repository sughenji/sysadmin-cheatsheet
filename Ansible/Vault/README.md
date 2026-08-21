```table-of-contents
```
# ansible global configuration

define in ansible's configuration the file that contains the vault's encryption password 

```bash
(venv) sugo@GRAVITY:~/ansible$ cat ansible.cfg
[defaults]
inventory = hosts
vault_password_file = .vault_password
(venv) sugo@GRAVITY:~/ansible$
```
# vault

## password to encrypt vault 

creiamo la password **per cifrare il vault**

```bash
(venv) sugo@GRAVITY:~/ansible$ openssl rand -base64 15 | tr -d /=+ > .vault_password
(venv) sugo@GRAVITY:~/ansible$ cat .vault_password
ugEpxxxxxxxxxx
```

## store a password into vault

now we are going to create a new password, and define a variable `mariadb_root_password` that we will use maybe later

```bash
(venv) sugo@GRAVITY:~/ansible$ ansible-vault encrypt_string --name 'mariadb_root_password'
Reading plaintext input from stdin. (ctrl-d to end input, twice if your content does not already have a newline)


(ho scritto `mammete`) 
Encryption successful
!vault |
          $ANSIBLE_VAULT;1.1;AES256
          32303561613130323061306665373730303162383138373433326164643962616463313565303537
          6534333538396339373632623366616231666137393838330a313266363663653530656238386462
          39366439363265643065616535653533666266386364633238316266396239353766613133666266
          6461653332623865300a366661626531303763393663373663343262363461666366396236616538
          3130
(venv) sugo@GRAVITY:~/ansible$
```

creo un'altra password e definisco un'altra variabile (`mariadb_backup_script_password`)

```bash
(venv) sugo@GRAVITY:~/ansible$ openssl  rand -base64 15 | tr -d /=+ > .mysql_backup_script
(venv) sugo@GRAVITY:~/ansible$ ansible-vault encrypt_string --name 'mariadb_backup_script_password'
Reading plaintext input from stdin. (ctrl-d to end input, twice if your content does not already have a newline)
(ho scritto `sorete`)
Encryption successful
!vault |
          $ANSIBLE_VAULT;1.1;AES256
          30623335613939646631343333363837336262636562333033333331633237623037653135616133
          6365653064376138326433386265313165343030333266640a666133643566353765643334643530
          62666663393365393438623165653031636265373461393631376464383766663535346532633462
          3633656561343064310a333466356633613131303966333163376337343463386666373237383233
          3461
(venv) sugo@GRAVITY:~/ansible$
```

## use stored secrets in our playbook

now, we are going to define these credentials in `mariadb/defaults/main.yml`

```bash
(venv) sugo@GRAVITY:~/ansible$ cat mariadb/defaults/main.yml
mariadb_root_password: !vault |
          $ANSIBLE_VAULT;1.1;AES256
          32303561613130323061306665373730303162383138373433326164643962616463313565303537
          6534333538396339373632623366616231666137393838330a313266363663653530656238386462
          39366439363265643065616535653533666266386364633238316266396239353766613133666266
          6461653332623865300a366661626531303763393663373663343262363461666366396236616538
          3130

mariadb_backup_script_password: !vault |
          $ANSIBLE_VAULT;1.1;AES256
          30623335613939646631343333363837336262636562333033333331633237623037653135616133
          6365653064376138326433386265313165343030333266640a666133643566353765643334643530
          62666663393365393438623165653031636265373461393631376464383766663535346532633462
          3633656561343064310a333466356633613131303966333163376337343463386666373237383233
          3461
(venv) sugo@GRAVITY:~/ansible$
```

or

```bash
(venv) sugo@GRAVITY:~/ansible/mariadb/tasks$ cat main.yml
- name: check if mariadb is initialized
  stat: path=/root/mariadb_initialized_true
  ignore_errors: true
  register: mariadb_initialized_true

..
..
..

- name: set root user password
  community.mysql.mysql_user:
    login_user: root
    login_unix_socket: "/run/mysqld/mysqld.sock"
    name: root
    password: "{{ mariadb_root_password }}" <======
    host_all: yes
    state: present
  when: mariadb_initialized_true.stat.exists == false
```
## other way: create a vault file

```bash
(venv) sugo@GRAVITY:~/ansible/bsdmailserver/defaults$ ansible-vault create secrets.yml
New Vault password:
Confirm New Vault password:
```

after, edit the file and create the wanted secrets:

```python
(venv) sugo@GRAVITY:~/ansible/bsdmailserver/defaults$ ansible-vault view secrets.yml
Vault password:
ssh_sugo_maiden: enxxxxxx
ssh_root_maiden: Pexxxxxxxx
(venv) sugo@GRAVITY:~/ansible/bsdmailserver/defaults$
```




