Questo task esegue alcuni "pre_task", installa il pacchetto java, scarica il tarball di `solr` e ne verifica lo sha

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
      service: name=solr state=restarted
  tasks:
    - name: Install java
      apt: name=openjdk-8-jdk state=present

    - name: Download Solr
      get_url:
        url: "https://www.apache.org/dyn/closer.lua/solr/solr/{{ solr_version }}/solr-{{ solr_version }}-src.tgz"
        dest: "{{ download_dir }}/solr-{{ solr_version }}.tgz"
        checksum: "{{ solr_checksum }}"
```

# vars.yml

```yml
---
download_dir: /tmp
solr_dir: /opt/solr
solr_version: "10.0.0"
solr_checksum: b3b635943467d6f79027ca0cdd301b8dbee754ceb7b05312a262e0b2ffbda2a917a5ab2567a5e2bbec7f523ceb009e61a96e28177f7296f2935419e343606355
```

