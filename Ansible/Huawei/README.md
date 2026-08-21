```table-of-contents
```

# requirements


```bash
sugo@POLITI-PC:~/ansible/huawei$ ansible-galaxy collection install community.network
Starting galaxy collection install process
Nothing to do. All requested collections are already installed. If you want to reinstall them, consider using `--force`.
```

Questa collection include moduli come:

- `community.network.ce_command` → per eseguire comandi CLI
    
- `community.network.ce_config` → per configurare il router
    
- `community.network.ce_facts` → per raccogliere facts dal router

## nnclient

```bash
pip install ncclient
```

# inventory

```bash
sugo@POLITI-PC:~/ansible/huawei$ cat inventory.yml
all:
  hosts:
    huawei-ne40e:
      ansible_host: 192.168.250.53     # IP del NE40E
      ansible_user: root
      ansible_password: blaaaaaaaaaaaaaaaaaaa
      ansible_connection: network_cli
      ansible_network_os: community.network.ce
      #ansible_network_os: ansible.netcommon.network_cli
```

# display version

```bash
sugo@POLITI-PC:~/ansible/huawei$ cat get_ne40e_version.yml
---
- name: Huawei NE40E - Recupero versione firmware via SSH
  hosts: huawei-ne40e
  gather_facts: no

  tasks:
    - name: Esegui comando "display version"
      #community.network.ce_command:
      ansible.netcommon.cli_command:
        command: display version
      register: version_output

    - name: Mostra versione firmware
      debug:
        var: version_output.stdout_lines
```

![](Pasted%20image%2020250731100807.png)