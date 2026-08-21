```table-of-contents
```

# topology

io: `192.168.1.69`
minihap: `192.168.1.1` (`admin/mammete`)

# inventory

```bash
sugo@POLITI-PC:~/ansible$ cat inventory.ini
[routers]
minihap ansible_host=192.168.1.1

[routers:vars]
ansible_connection=ansible.netcommon.network_cli
ansible_network_os=community.routeros.routeros
ansible_user=admin
ansible_ssh_pass=mammete

sugo@POLITI-PC:~/ansible$ cat check-version.yml
---
- name: "check mikrotik os version"
  hosts: routers
  gather_facts: no

  tasks:
    - name: Get system information
      routeros_command:
        commands: /system package print
      register: version_output
    - name: Print system information
      debug:
        var: version_output
```

esito:

```
sugo@POLITI-PC:~/ansible$ ansible-playbook -i inventory.ini check-version.yml -v
No config file found; using defaults

PLAY [check mikrotik os version] ************************************************************************************************************************************************************************************************************

TASK [Get system information] ***************************************************************************************************************************************************************************************************************
[WARNING]: ansible-pylibssh not installed, falling back to paramiko
fatal: [minihap]: FAILED! => {"changed": false, "msg": "paramiko is not installed: No module named 'paramiko'"}

PLAY RECAP **********************************************************************************************************************************************************************************************************************************
minihap                    : ok=0    changed=0    unreachable=0    failed=1    skipped=0    rescued=0    ignored=0
```

# requirements

installo paramiko

```bash
pip install ansible ansible-pylibssh

```


# check version

![](Pasted%20image%2020250730163558.png)

# print first ip

```bash
sugo@POLITI-PC:~/ansible$ cat first-ip-address.yml
---
- name: RouterOS test with network_cli connection
  hosts: routers
  gather_facts: false
  tasks:

  - name: Gather system resources
    community.routeros.command:
      commands:
        - /system resource print
    register: system_resource_print

  - name: Show system resources
    debug:
      var: system_resource_print.stdout_lines

  - name: Gather facts
    community.routeros.facts:

  - name: Show a fact
    debug:
      msg: "First IP address: {{ ansible_net_all_ipv4_addresses[0] }}"
```

# print users

```
---
- name: "print users"
  hosts: routers
  gather_facts: no

  tasks:
    - name: Get system information
      routeros_command:
        commands: /user print detail
      register: version_output
```

..questo NON printa nulla (a meno che non si metta `-v`)

# add user 


```bash
sugo@POLITI-PC:~/ansible/mikrotik$ cat add-user.yml
---
- name: "add user"
  hosts: routers
  vars:
    user:
      name: "sugo2"
      pass: "vaffanculo"
  gather_facts: no

  tasks:
    - name: add user
      routeros_command:
        commands: /user add name={{ user.name }} password={{ user.pass }} group=full
```

