```table-of-contents
```
# vault password

```bash
(venv) sugo@POLITI-PC:~/ansible$ openssl rand -base64 15
xxxxxxxxxxxxxxxxxxxxxxxx
```

```bash
(venv) sugo@POLITI-PC:~/ansible$ cat .vault_password
07egxxxxxxxx
```
# creo il vault con le credenziali dentro

```bash
(venv) sugo@POLITI-PC:~/ansible$ ansible-vault create group_vars/mikrotik/secrets.yml
New Vault password:
Confirm New Vault password:
(venv) sugo@POLITI-PC:~/ansible$
```


# cleartext

```bash
(venv) sugo@POLITI-PC:~/ansible$ ansible-vault view group_vars/mikrotik/secrets.yml
Vault password:
mikrotik_user: admin
mikrotik_password: Admin@huawei
(venv) sugo@POLITI-PC:~/ansible$
```


