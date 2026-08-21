
la mia istanza attuale su Netsons è **ns2.shared3**

![](Pasted%20image%2020250812101450.png)

![](Pasted%20image%2020250812102058.png)

# prima

```bash
root@arcady:~# hostnamectl 
   Static hostname: arcady.sugodipesce.net
         Icon name: computer-vm
           Chassis: vm
        Machine ID: 579f6b2422414668b15daeef5cbbf684
           Boot ID: 37a86b37d3534bca96d73d24a56fba14
    Virtualization: kvm
  Operating System: AlmaLinux 8.10 (Cerulean Leopard)
       CPE OS Name: cpe:/o:almalinux:almalinux:8::baseos
            Kernel: Linux 4.18.0-553.64.1.el8_10.x86_64
      Architecture: x86-64
```

# dopo

```bash
root@horseman:~# hostnamectl
 Static hostname: horseman
       Icon name: computer-vm
         Chassis: vm 🖴
      Machine ID: 148ad95238c651f6ac4cd03dd0658821
         Boot ID: 3b2fc7fa348d4b18a7aacc0458ced17c
  Virtualization: kvm
Operating System: AlmaLinux 9.6 (Sage Margay)
     CPE OS Name: cpe:/o:almalinux:almalinux:9::baseos
          Kernel: Linux 5.14.0-570.24.1.el9_6.x86_64
    Architecture: x86-64
 Hardware Vendor: Virtuozzo <================================
  Hardware Model: OpenStack Compute
Firmware Version: 1.16.1-1.vz9.2

```



# olografix.org/frank

secondo me la configurazione su `nginx` sul server `vampiro` dovrebbe essere così

```bash
root@vampiro:/var/olografix-redirect# head -n20 nginx.conf
worker_processes 4;

events {
  worker_connections 1024;
}

http {
  map $request_uri $backend {
      default             "https://metro-olografix.github.io";
      "~^/frank"          "http://81.28.9.18";
      "~^/sugo"           "http://81.28.9.18";
      "~^/byron"          "http://81.28.9.18";
  }

```


..intendo dire: `http` NON `https`

se provo ad aprire il mio blocco, non carica il css:

![](Pasted%20image%2020250813104115.png)

![](Pasted%20image%2020250813104136.png)

# prova con dick1

ora sto facendo delle prove editando il file `/etc/hosts` facendolo puntare direttamente su `192.168.88.40` (vm `dick01` su proxmox)
lì ho già installato nginx e sto facendo delle prove

con questa conf:

```bash
[root@dick1 sites-enabled]# cat olografix
server {
    listen 80;
    server_name olografix.org;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name olografix.org;

    ssl_certificate /etc/letsencrypt/live/olografix.org/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/olografix.org/privkey.pem;

    location / {
        proxy_pass http://81.28.9.18;
        #add_header Content-Security-Policy "default-src 'self'; style-src 'self'  *.olografix.org" always;
        #proxy_hide_header Content-Security-Policy;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

```

NON carica il css, ma carica il video youtube

![](Pasted%20image%2020250813123149.png)

se attivo queste

```bash
add_header Content-Security-Policy "default-src 'self'; style-src 'self'  *.olografix.org" always;
        proxy_hide_header Content-Security-Policy;

```

NON carica il video (e nemmeno il css, of course)

alla fine ho risolto con Claude.

https://claude.ai/chat/a1a1a37b-12a6-44d4-94ad-4b07e6164eaa

file `wp-content/themes/mushblue-10/functions.php` ho aggiunto in cima questo:

```php
<?php
// Rimuovi CSP header che potrebbero interferire
function remove_csp_headers() {
    header_remove('Content-Security-Policy');
    header_remove('X-Content-Security-Policy');
    header_remove('X-WebKit-CSP');
}
add_action('send_headers', 'remove_csp_headers');

// Assicurati che gli URL siano corretti per i reverse proxy
function fix_wp_urls_for_reverse_proxy() {
    if (isset($_SERVER['HTTP_X_FORWARDED_PROTO']) && $_SERVER['HTTP_X_FORWARDED_PROTO'] === 'https') {
        $_SERVER['HTTPS'] = 'on';
    }
}
add_action('init', 'fix_wp_urls_for_reverse_proxy');
..
..
..
..
..

```

# configurazione finale che mi ha funzionato

su cPanel, ho impostato il parked domain `olografix.org` (non so se è realmente necessario)

sul container su `vampiro`, la configurazione è questa:

```bash
# Specific location for /frank aka sugo
      location ~^/frank(/.*)?$ {
          proxy_pass http://81.28.9.18;
          proxy_set_header Host $host;
          add_header 'Access-Control-Allow-Origin' '*' always;
          add_header 'Access-Control-Allow-Methods' 'GET, POST, OPTIONS' always;
          add_header 'Access-Control-Allow-Headers' '*' always;
      }

```

