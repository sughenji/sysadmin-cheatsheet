```table-of-contents
```

# reverse proxy

frontend: `nginx`
backend: `apache` (ip: 1.2.3.4)

```
  # Specific location for /frank aka sugo
      location ~^/frank(/.*)?$ {
          proxy_pass http://1.2.3.4;
          proxy_set_header Host $host;
          add_header 'Access-Control-Allow-Origin' '*' always;
          add_header 'Access-Control-Allow-Methods' 'GET, POST, OPTIONS' always;
          add_header 'Access-Control-Allow-Headers' '*' always;
      }
```

