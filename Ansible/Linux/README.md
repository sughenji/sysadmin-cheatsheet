```
sugo@POLITI-PC:~/ansible/linux/debian$ cat inventory.yml
smtp_cluster:
  hosts:
    relay01:
      ansible_host: 192.168.69.91
    relay02:
      ansible_host: 192.168.69.73
    relay03:
      ansible_host: 192.168.69.77
    relay04:
      ansible_host: 192.168.96.14
    relay05:
      ansible_host: 192.168.96.15
```

```bash
sugo@POLITI-PC:~/ansible/linux/debian$ cat apt_debian_update.yml
---
- hosts: smtp_cluster
  tasks:
    - name: Run apt update
      apt: update_cache=yes force_apt_get=yes cache_valid_time=3600
```

```bash
$ ansible-playbook apt_debian_update.yml  -i inventory.yml --extra-vars "ansible_user=root"
```

(autenticazione tramite chiave SSH)

