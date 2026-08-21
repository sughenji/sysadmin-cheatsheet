```table-of-contents
```

# install

## venv

```python
mkdir ansible
cd ansible
python3 -m venv .venv . && source .venv/bin/activate && python3 -m pip install --upgrade pip
```
## install ansible

```python
pip3 install ansible
```

# basic configuration

```bash
[defaults]
inventory = hosts
vault_password_file = .vault_password
```

# inventory

```
sugo@zak:~/ansible-labs$ cat /etc/hosts
127.0.0.1 localhost
127.0.1.1 zak
192.168.88.40   dick1
192.168.88.52   dick2
```

```bash
sugo@zak:~/ansible-labs$ cat dicks.ini
[dicks]
dick1
dick2
```

## print hosts in inventory

```bash
sugo@zak:~/ansible-labs$ ansible-inventory -i dicks.ini --list
{
    "_meta": {
        "hostvars": {}
    },
    "all": {
        "children": [
            "dicks",
            "ungrouped"
        ]
    },
    "dicks": {
        "hosts": [
            "dick1",
            "dick2"
        ]
    }
}

```

## put authentication credentials in inventory

```bash
(venv) sugo@GRAVITY:~/ansible$ cat hosts
[main]
dick1

[databases]
trixie

[webservers]
ws1
ws2
ws3

[mail]
maiden ansible_user=sugo ansible_password=zawszaws <============
```

## execute playbook without inventory

you have to put this in your playbook:

```yml
- hosts: all
```

and then:

```bash
$ ansible-playbook create-empty-files.yml -i dick2,
```

(`dick2` should be resolved with DNS)

## groups of groups

```yaml
# Applications servers
[app]
app1
app2

# Database
[db]
db1

# Groups has all servers
[multi:children]
app
db
```

In questo caso, il gruppo `multi` contiene gli hosts presenti all'interno dei 2 gruppi: `app` e `db`

# ping

```bash
sugo@zak:~/ansible-labs$ ansible dicks -m ping -i dicks.ini
dick1 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": false,
    "ping": "pong"
}
dick2 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python3"
    },
    "changed": false,
    "ping": "pong"
}
```

# print content of file

```bash
sugo@zak:~/ansible-labs$ cat print-file-content.yml
-
  name: Display content of resolv.conf
  hosts: dicks
  tasks:
    - name: Display resolv.conf contents
      command: cat resolv.conf chdir=/etc
      register: command_output

    - name: Print to console
      debug:
        msg: "{{command_output.stdout}}"

```


```bash
sugo@zak:~/ansible-labs$ ansible-playbook print-file-content.yml -i dicks.ini

PLAY [Display content of resolv.conf] ********************************************************************************************************************************************************

TASK [Gathering Facts] ***********************************************************************************************************************************************************************
ok: [dick2]
ok: [dick1]

TASK [Display resolv.conf contents] **********************************************************************************************************************************************************
changed: [dick2]
changed: [dick1]

TASK [Print to console] **********************************************************************************************************************************************************************
ok: [dick1] => {
    "msg": "nameserver 8.8.8.8\nnameserver 8.8.4.4"
}
ok: [dick2] => {
    "msg": "nameserver 8.8.8.8\nnameserver 8.8.4.4"
}

PLAY RECAP ***********************************************************************************************************************************************************************************
dick1                      : ok=3    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
dick2                      : ok=3    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
```

# date

```bash
sugo@zak:~/ansible-labs$ cat date.yaml
-
  name: Play 1
  hosts: localhost
  tasks:
    - name: execute date
      command: date

```

per vedere l'output ci vuole `-v`

![](Pasted%20image%2020250729163139.png)

