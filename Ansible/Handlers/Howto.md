
Se si ha bisogno di richiamare una certa operazione a seguito di un'altra operazione, si può configurare un "handler"

Esempio di playbook

```yml
---
- hosts: solr
  become: true

  vars_files:
    - vars.yml

  pre_tasks:
    - name: update apt cache if needed.
      apt: update_cache=true cache_valid_time=3600

  handlers:
    - name: restart solr
      service: name=solr state=restarted <====
  tasks:
    - name: change config
      command: some command
      notify: restart solr <===
```

significa che, DOPO il task "change config", il servizio sarà riavviato
