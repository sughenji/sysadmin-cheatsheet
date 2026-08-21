```table-of-contents
```

# run shell command (Linux)

```bash
$ cat execute-command.yml
- name: create directory
  hosts: dick1

  tasks:
    - name: create directory
      ansible.builtin.shell: touch /root/exhale/antani
```

# adhoc

```bash
ansible -i inventory multi -a "hostname"
```

verrà eseguito il comando `hostname` su tutti gli hosts del gruppo `multi`

**è implicito il modulo command, come se avessimo usato `-m command`**

