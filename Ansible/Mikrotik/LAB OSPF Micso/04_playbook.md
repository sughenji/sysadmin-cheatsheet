```
(venv) sugo@POLITI-PC:~/ansible$ cat print-system-identity.yml
- hosts: mikrotik
  vars_files:
    - secrets.yml
  gather_facts: no
  tasks:
    - name: Printa il system identity
      routeros_command:
        commands: /system identity print
(venv) sugo@POLITI-PC:~/ansible$
```

```bash
(venv) sugo@POLITI-PC:~/ansible$ ansible-playbook print-system-identity.yml -i inventory.yml

PLAY [mikrotik] ***************************************************************************************************************************************************************************************************

TASK [Printa il system identity] **********************************************************************************************************************************************************************************
changed: [r-mikrotik]
changed: [x-mini]

PLAY RECAP ********************************************************************************************************************************************************************************************************
r-mikrotik                 : ok=1    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
x-mini                     : ok=1    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@POLITI-PC:~/ansible$
```

