```table-of-contents
```
# provider

https://developer.hashicorp.com/vagrant/docs/providers/default

the default is: Virtualbox
# deploy VM with Virtualbox

Vagrantfile:

```bash
# -*- mode: ruby -*-
# vi: set ft=ruby :

Vagrant.configure("2") do |config|
  config.vm.box = "luminositylabsllc/almalinux9"
  config.vm.box_version = "20241125.01"
  config.vm.synced_folder '.', '/vagrant', disabled: true
end
```

**se si è sotto WSL, credo sia importante mettere il Vagrantfile in un percorso tipo /mnt/c/bla.. altrimenti VirtualBox non potrà creare cose**

es.

```bash
(.venv) sugo@GRAVITY:~/ansible/Ansible101/solr$ vagrant up
Bringing machine 'default' up with 'virtualbox' provider...
==> default: Importing base box 'ubuntu/xenial64'...
==> default: Matching MAC address for NAT networking...
==> default: Checking if box 'ubuntu/xenial64' version '20211001.0.5' is up to date...
==> default: Setting the name of the VM: solr_default_1779203583217_22651
==> default: Clearing any previously set network interfaces...
==> default: Preparing network interfaces based on configuration...
    default: Adapter 1: nat
==> default: Forwarding ports...
    default: 22 (guest) => 2222 (host) (adapter 1)
==> default: Running 'pre-boot' VM customizations...
==> default: Booting VM...
There was an error while executing `VBoxManage`, a CLI used by Vagrant
for controlling VirtualBox. The command and stderr is shown below.

Command: ["startvm", "e91cc2f5-e8b0-4834-b96d-e463d388cd85", "--type", "headless"]

Stderr: VBoxManage.exe: error: RawFile#0 failed to create the raw output file /home/sugo/ansible/Ansible101/solr/ubuntu-xenial-16.04-cloudimg-console.log (VERR_PATH_NOT_FOUND)
VBoxManage.exe: error: Details: code E_FAIL (0x80004005), component ConsoleWrap, interface IConsole
```
# ssh access

## handy ssh access to your vm

```bash
vagrant ssh
```

to show the current ssh client's config:

```bash
$ vagrant ssh-config
Host default
  HostName 127.0.0.1
  User vagrant
  Port 2222
  UserKnownHostsFile /dev/null
  StrictHostKeyChecking no
  PasswordAuthentication no
  IdentityFile /home/sugo/ansible/Sites/chapter2/alma9/.vagrant/machines/default/virtualbox/private_key
  IdentitiesOnly yes
  LogLevel FATAL
  PubkeyAcceptedKeyTypes +ssh-rsa
  HostKeyAlgorithms +ssh-rsa
```

## disable SSH public key?

```yml
  config.ssh.insert_key = false
```

https://developer.hashicorp.com/vagrant/docs/vagrantfile/ssh_settings

If set to `false`, Vagrant will not automatically add a keypair to the guest.
# avoid issue within WSL

## cannot deploy vm

error:

> Vagrant is unable to use the VirtualBox provider from the Windows Subsystem for
Linux without access to the Windows environment.

per risolvere:

```bash
export VAGRANT_WSL_ENABLE_WINDOWS_ACCESS="1"
```

esportare anche il path di Virtualbox

```bash
export PATH="$PATH:/mnt/c/Program Files/Oracle/VirtualBox"
```

## cannot use chmod properly

add this to Vagrantfile

```bash
config.vm.synced_folder '.', '/vagrant', disabled: true
```


# orchestration

https://github.com/geerlingguy/ansible-for-devops/blob/master/orchestration/Vagrantfile

# manage VM

## power up

```bash
vagrant up
```

## graceful shutdown

```bash
(venv) sugo@GRAVITY:~/ansible/Sites/adhoc$ vagrant halt
==> db: Attempting graceful shutdown of VM...
==> app2: Attempting graceful shutdown of VM...
==> app1: Attempting graceful shutdown of VM...
(venv) sugo@GRAVITY:~/ansible/Sites/adhoc$
```