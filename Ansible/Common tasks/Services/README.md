```table-of-contents
```
# almalinux

## install and enable service

```yaml
---
- hosts: all
  become: yes
  tasks:
    - name: Ensure CHRONY is installed
      yum: name=chrony state=present
    - name: Ensure CHRONY is running
      service: name=chronyd state=started enabled=yes
```

