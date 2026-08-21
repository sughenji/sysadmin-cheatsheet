```table-of-contents
```
# add line to file 

```yaml
$ cat add-line-to-file.yml
---
- name: add line to file
  hosts: dick1
  gather_facts: no

  tasks:
    - name: command1
      ansible.builtin.lineinfile:
        path: /etc/hosts
        line: blaaaaa
    - name: command2
      ansible.builtin.lineinfile:
        path: /tmp/file <======= THIS SHOULD BE ALREADY PRESENT!
        line: bleeee
```
# remove line from file

```bash
---
- name: del line to file
  hosts: dick1
  gather_facts: no

  tasks:
    - name: command1
      ansible.builtin.lineinfile:
        path: /etc/hosts
        state: absent
        line: blaaaaa
    - name: command2
      ansible.builtin.lineinfile:
        path: /tmp/file
        state: absent
        line: bleeee
```
# copy file to remote host

```bash
$ cat copy-file-to-dest.yml
- name: copy file to directory
  hosts: dick1

  tasks:
    - name: command
      ansible.builtin.copy:
        src: ./test.txt
        dest: /root/test.txt
        owner: root
        group: root
        mode: '755'
```

# create directory

```bash
$ cat create-directory.yml
- name: create directory
  hosts: dick1

  tasks:
    - name: create directory
      ansible.builtin.file:
        path: /root/exhale
        state: directory
        owner: root
        group: root
        mode: '755'

(venv) sugo@GRAVITY:~/ansible/playbooks$
```

```bash
$ ansible-playbook create-directory.yml  -i ../hosts
```

# create an (empty) file



