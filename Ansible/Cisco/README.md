```table-of-contents
```

# inventory

in questo caso l'utente è già "root"

```
sugo@POLITI-PC:~/ansible/cisco$ cat inventory.ini
[ios]
sw-itivu1 ansible_host=192.168.250.15 ansible_user=admin ansible_ssh_pass=xxxxxxxxx ansible_network_os=cisco.ios.ios
```

# playbook

```bash
sugo@POLITI-PC:~/ansible/cisco$ cat show_interfaces.yml
---
- name: Mostra lo stato delle interfacce di uno switch Cisco
  hosts: sw-itivu1
  gather_facts: no
  connection: ansible.netcommon.network_cli

  tasks:
    - name: Esegui il comando show interfaces
      cisco.ios.ios_command:
        commands:
          - show interfaces status
      register: output

    - name: Mostra l'output delle interfacce
      debug:
        var: output.stdout_lines
```

# problemi con ssh

per funzionare con roba vecchia:

```bash
sugo@POLITI-PC:~/ansible/cisco$ cat /home/sugo/.ssh/config

Host sw-itivu1, 192.168.1.15
        KexAlgorithms +diffie-hellman-group1-sha1
        HostKeyAlgorithms=+ssh-rsa
        Ciphers +aes256-cbc,aes192-cbc,aes128-cbc,3des-cbc
```

# first run

```bash
sugo@POLITI-PC:~/ansible/cisco$ ansible-playbook -i inventory.ini show_interfaces.yml

PLAY [Mostra lo stato delle interfacce di uno switch Cisco] *******************************************************************************************************************************************************

TASK [Esegui il comando show interfaces] **************************************************************************************************************************************************************************
ok: [sw-itivu1]

TASK [Mostra l'output delle interfacce] ***************************************************************************************************************************************************************************
ok: [sw-itivu1] => {
    "output.stdout_lines": [
        [
            "Port      Name               Status       Vlan       Duplex  Speed Type",
            "Gi0/1     sw2-blahconnect    connected    trunk      a-full a-1000 10/100/1000BaseTX",
            "Gi0/2     abcdeStreaming     notconnect   14           auto   auto 10/100/1000BaseTX",
            "Gi0/3     nas-xxxx          connected    14         a-full a-1000 10/100/1000BaseTX",
            "Gi0/4     abcdeStreaming     notconnect   14           auto   auto 10/100/1000BaseTX",
            "Gi0/5     abcdeStreaming     connected    14         a-full a-1000 10/100/1000BaseTX",
            "Gi0/6     abcdeStreaming     notconnect   14           auto   auto 10/100/1000BaseTX",
            "Gi0/7     abcdeStreaming     connected    14         a-full a-1000 10/100/1000BaseTX",
            "Gi0/8     abcdeStreaming     notconnect   14           auto   auto 10/100/1000BaseTX",
            "Gi0/9     abcdeStreaming     notconnect   14           auto   auto 10/100/1000BaseTX",
  ..
  ..
  ..
  ..
  ..
            "Gi0/24    Telefono_Andrea_Di notconnect   82           auto   auto Not Present"
        ]
    ]
}

PLAY RECAP ********************************************************************************************************************************************************************************************************
sw-itivu1                  : ok=2    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
```





