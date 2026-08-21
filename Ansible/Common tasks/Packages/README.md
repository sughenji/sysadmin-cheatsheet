```table-of-contents
```

# debian

## install a single package

```yaml
- name: install Postfix
  hosts: dick1

  tasks:
    - name: install postfix
      ansible.builtin.apt:
        update_cache: yes
        name: postfix
```

più stringato:

```yml
tasks:
  - name: Install java
    apt: name=openjdk-8-jdk state=present
```

## install list of packages

```yml
 $ cat install_multiple_packages.yml
- name: install multiple packages
  hosts: dick1

  tasks:
    - name: command
      ansible.builtin.apt:
        pkg:
        - nmap
        - htop
        - lrzsz
```

# cross distribution

si può usare `package`

```yml
tasks:
  - name: install nmap
    package: name=nmap state=present
```

(vale su Ubuntu, Centos, FreeBSD...)
