cambiati i dns  con quelli di CF

spostato su arcady

installato wp-cli

```bash
root@arcady:/home/ritafiorentino/www# curl -O https://raw.githubusercontent.com/wp-cli/builds/gh-pages/phar/wp-cli.phar
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 6831k  100 6831k    0     0  26.7M      0 --:--:-- --:--:-- --:--:-- 26.6M
```

```bash
root@arcady:/home/ritafiorentino/www# chown ritafiorentino:ritafiorentino wp-cli.phar
root@arcady:/home/ritafiorentino/www# chmod +x wp-cli.phar
root@arcady:/home/ritafiorentino/www# mv wp-cli.phar /usr/local/bin/wp
```

check

```php
[ritafiorentino@arcady www]$ wp --info
OS:     Linux 4.18.0-513.24.1.el8_9.x86_64 #1 SMP Mon Apr 8 11:23:13 EDT 2024 x86_64
Shell:  /bin/bash
PHP binary:     /opt/cpanel/ea-php81/root/usr/bin/php
PHP version:    8.1.28
php.ini used:   /opt/cpanel/ea-php81/root/etc/php.ini
MySQL binary:   /usr/bin/mysql
MySQL version:  mysql  Ver 8.0.37 for Linux on x86_64 (MySQL Community Server - GPL)
SQL modes:
WP-CLI root dir:        phar://wp-cli.phar/vendor/wp-cli/wp-cli
WP-CLI vendor dir:      phar://wp-cli.phar/vendor
WP_CLI phar path:       /home/ritafiorentino/public_html
WP-CLI packages dir:
WP-CLI cache dir:       /home/ritafiorentino/.wp-cli/cache
WP-CLI global config:
WP-CLI project config:
WP-CLI version: 2.10.0
```

aggiornato il core

```php
[ritafiorentino@arcady www]$  wp core update
Deprecated: Optional parameter $content declared before required parameter $post is implicitly treated as a required parameter in /home/ritafiorentino/public_html/wp-includes/functions.php on line 816
Deprecated: Return type of WP_Theme::offsetExists($offset) should either be compatible with ArrayAccess::offsetExists(mixed $offset): bool, or the #[\ReturnTypeWillChange] attribute should be used to temporarily suppress the notice in /home/ritafiorentino/public_html/wp-includes/class-wp-theme.php on line 550
..
..
..
e 327
Cleaning up files...
File removed: licenza.html
1 files cleaned up.
Success: WordPress updated successfully.
```

c'erano ancora problemi con qualcosa, pertanto ho dato

- più memoria RAM (da 32 a 128)
- messo PHP 7.4 al posto di 8.1


