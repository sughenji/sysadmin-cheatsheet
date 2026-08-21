```table-of-contents
```
# create the files/directory

```bash
(venv) sugo@GRAVITY:~/ansible$ tree crontabs/
crontabs/
├── add-dummy-script-with-his-cron.yml
└── files
    └── dummy.sh

2 directories, 2 files
(venv) sugo@GRAVITY:~/ansible$
```

## dummy.sh

```bash
(venv) sugo@GRAVITY:~/ansible$ cat crontabs/files/dummy.sh
#!/bin/bash
echo "nothing"
(venv) sugo@GRAVITY:~/ansible$
```

# playbook

```bash
(venv) sugo@GRAVITY:~/ansible$ cat crontabs/add-dummy-script-with-his-cron.yml
- name: Playbook for adding a dummy BASH script with his crontab
  hosts: dick2

  tasks:
  - name: copy dummy.sh
    ansible.builtin.copy:
      src: files/dummy.sh
      dest: /home/antani/dummy.sh
      mode: 0700
  - name: add a crontab
    ansible.builtin.cron:
      name: dummy script
      minute: "01"
      hour: "3"
      user: antani
      job: "/home/antani/dummy.sh > /dev/null 2>&1"
(venv) sugo@GRAVITY:~/ansible$
```

# execute

```
(venv) sugo@GRAVITY:~/ansible/crontabs$ ansible-playbook add-dummy-script-with-his-cron.yml -i ../hosts

PLAY [Playbook for adding a dummy BASH script with his crontab] *************************************************************************************************************************************************

TASK [Gathering Facts] ******************************************************************************************************************************************************************************************
[WARNING]: Host 'dick2' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick2]

TASK [copy dummy.sh] ********************************************************************************************************************************************************************************************
ok: [dick2]

TASK [add a crontab] ********************************************************************************************************************************************************************************************
changed: [dick2]

PLAY RECAP ******************************************************************************************************************************************************************************************************
dick2                      : ok=3    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@GRAVITY:~/ansible/crontabs$
```

# result

```bash
root@dick2:/home/antani# cat dummy.sh
#!/bin/bash
echo "nothing"
root@dick2:/home/antani# crontab -l -u antani
#Ansible: dummy script
01 3 * * * /home/antani/dummy.sh > /dev/null 2>&1
root@dick2:/home/antani#
```

# adding crontab as root with become

## secrets

```
(venv) sugo@GRAVITY:~/ansible/crontabs$ cat secrets.yml
become_user: root
become_pass: !vault |
          $ANSIBLE_VAULT;1.1;AES256
          38643936653235316634383733636261313466306639376339643039326236643730396434306532
          3163343766323666333166613532626461353835663738660a623036623861363933346431306233
          65326263626339633565316662336336333439326232383838653737323364356666613537393766
          6535323630646131340a343637303835366636643566393731376335306265363730393434636165
          6535
(venv) sugo@GRAVITY:~/ansible/crontabs$
```

(la pass di cifratura del vault è `mammete`)

## playbook

```yml
(venv) sugo@GRAVITY:~/ansible/crontabs$ cat add-cron-as-root.yml
- name: Playbook for adding a root cronjob
  hosts: dick2
  become: true
  become_method: su
  become_user: '{{ become_user }}'
  vars_files:
    - secrets.yml
  vars:
    ansible_become_pass: '{{ become_pass }}'

  tasks:
  - name: add root crontab
    ansible.builtin.cron:
      name: dummy root job
      minute: "05"
      user: '{{ become_user }}'
      job: "/home/antani/dummy.sh > /dev/null 2>&1"
(venv) sugo@GRAVITY:~/ansible/crontabs$
```

## esecuzione del playbook

```bash
(venv) sugo@GRAVITY:~/ansible/crontabs$ ansible-playbook add-cron-as-root.yml -i ../hosts --ask-vault-pass
Vault password:
[WARNING]: Found variable using reserved name 'become_user'.
Origin: /home/sugo/ansible/crontabs/secrets.yml:1:1

1 become_user: root
  ^ column 1


PLAY [Playbook for adding a root cronjob] ***********************************************************************************************************************************************************************

TASK [Gathering Facts] ******************************************************************************************************************************************************************************************
[WARNING]: Host 'dick2' is using the discovered Python interpreter at '/usr/bin/python3.11', but future installation of another Python interpreter could cause a different interpreter to be discovered. See https://docs.ansible.com/ansible-core/2.19/reference_appendices/interpreter_discovery.html for more information.
ok: [dick2]

TASK [add root crontab] *****************************************************************************************************************************************************************************************
changed: [dick2]

PLAY RECAP ******************************************************************************************************************************************************************************************************
dick2                      : ok=2    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) sugo@GRAVITY:~/ansible/crontabs$
```