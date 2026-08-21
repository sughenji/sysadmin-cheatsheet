```table-of-contents
```

# blockers attuali (2025-08-04)

```bash
root@arcady:~# cat elevate-check-logs.txt 
root@arcady:~# /scripts/elevate-cpanel --check
* 2025-08-04 10:05:43 [INFO] Running: /usr/local/cpanel/scripts/check_cpanel_pkgs --list-only
* 2025-08-04 10:05:43 [INFO] 
* 2025-08-04 10:06:41 [INFO] 
* 2025-08-04 10:06:45 [INFO] Successfully verified signature for cpanel (key types: release).
* 2025-08-04 10:06:45 [INFO] Running: /usr/bin/imunify360-agent version --json
* 2025-08-04 10:06:45 [INFO] 
* 2025-08-04 10:06:47 [INFO] Running: /usr/bin/dnf list extras
* 2025-08-04 10:06:47 [INFO] 
* 2025-08-04 10:06:58 [ERROR] 23 package(s) installed from unsupported YUM repo 'alt-common' from /etc/yum.repos.d/alt-common-els.repo
* 2025-08-04 10:06:58 [INFO] Running: /usr/bin/dnf makecache
* 2025-08-04 10:06:58 [INFO] 
* 2025-08-04 10:06:59 [INFO] EA4 ( EasyApache 4 - c8 )                       5.4 kB/s | 2.9 kB     00:00    
* 2025-08-04 10:07:00 [INFO] cPanel Addons Production Feed                   5.4 kB/s | 2.9 kB     00:00    
* 2025-08-04 10:07:00 [INFO] cPanel Plugins project                          5.4 kB/s | 2.9 kB     00:00    
* 2025-08-04 10:07:01 [INFO] AlmaLinux 8 - BaseOS                            9.7 kB/s | 3.8 kB     00:00    
* 2025-08-04 10:07:01 [INFO] AlmaLinux 8 - AppStream                          12 kB/s | 4.3 kB     00:00    
* 2025-08-04 10:07:02 [INFO] AlmaLinux 8 - Extras                            9.0 kB/s | 3.3 kB     00:00    
* 2025-08-04 10:07:02 [INFO] AlmaLinux 8 - PowerTools                         11 kB/s | 4.2 kB     00:00    
* 2025-08-04 10:07:02 [INFO] alt common Extended Lifecycle Support by TuxCar  18 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:02 [INFO] Extra Packages for Enterprise Linux 8 - x86_64  120 kB/s | 9.7 kB     00:00    
* 2025-08-04 10:07:03 [INFO] Imunify360 - Gradual Rollout Slot 5              18 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:03 [INFO] Imunify360 - Gradual Rollout Slot                19 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:03 [INFO] Imunify360 - Gradual Rollout Slot 7              19 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:04 [INFO] Imunify360 - Gradual Rollout Slot 8              19 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:04 [INFO] Imunify360 - Gradual Rollout Slot 1              19 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:04 [INFO] Imunify360 - Gradual Rollout Slot 1             792  B/s | 257  B     00:00    
* 2025-08-04 10:07:04 [INFO] Imunify360 - Gradual Rollout Slot 2              20 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] Imunify360 - Gradual Rollout Slot 3              19 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] Imunify360 - Gradual Rollout Slot 4              19 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] EL-8 - Imunify360                                21 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] MySQL 8.0 Community Server                      350 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] MySQL Connectors Community                      813 kB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] MySQL Tools Community                           1.0 MB/s | 3.0 kB     00:00    
* 2025-08-04 10:07:05 [INFO] WP Toolkit for cPanel                            90 kB/s | 2.9 kB     00:00    
* 2025-08-04 10:07:05 [INFO] WP Toolkit third parties                         99 kB/s | 2.9 kB     00:00    
* 2025-08-04 10:07:08 [INFO] Metadata cache created.
* 2025-08-04 10:07:09 [INFO] 
* 2025-08-04 10:07:11 [INFO] Checking EasyApache profile compatibility with AlmaLinux 9.
* 2025-08-04 10:07:13 [INFO] Running: /usr/local/bin/ea_current_to_profile --target-os=CentOS_9 --output=/tmp/MWZErPNxcG/ea_profile.json
* 2025-08-04 10:07:18 [INFO] Backed up EA4 profile to /tmp/MWZErPNxcG/ea_profile.json
* 2025-08-04 10:07:20 [ERROR] *** Elevation Blocker detected: ***
  One or more EasyApache 4 package(s) are not compatible with AlmaLinux 9.
  Please remove these packages before continuing the update.
  - ea-php72
  - ea-php72-build
  - ea-php72-libc-client
  - ea-php72-pear
  - ea-php72-php-bcmath
  - ea-php72-php-bz2
  - ea-php72-php-calendar
  - ea-php72-php-cli
  - ea-php72-php-common
  - ea-php72-php-curl
  - ea-php72-php-dba
  - ea-php72-php-devel
  - ea-php72-php-enchant
  - ea-php72-php-exif
  - ea-php72-php-fileinfo
  - ea-php72-php-fpm
  - ea-php72-php-ftp
  - ea-php72-php-gd
  - ea-php72-php-gettext
  - ea-php72-php-gmp
  - ea-php72-php-iconv
  - ea-php72-php-imap
  - ea-php72-php-intl
  - ea-php72-php-ldap
  - ea-php72-php-litespeed
  - ea-php72-php-mbstring
  - ea-php72-php-mysqlnd
  - ea-php72-php-odbc
  - ea-php72-php-pdo
  - ea-php72-php-pgsql
  - ea-php72-php-posix
  - ea-php72-php-process
  - ea-php72-php-pspell
  - ea-php72-php-soap
  - ea-php72-php-sockets
  - ea-php72-php-tidy
  - ea-php72-php-xml
  - ea-php72-php-xmlrpc
  - ea-php72-php-zip
  - ea-php72-runtime
  - ea-php74
  - ea-php74-build
  - ea-php74-pear
  - ea-php74-php-bcmath
  - ea-php74-php-bz2
  - ea-php74-php-calendar
  - ea-php74-php-cli
  - ea-php74-php-common
  - ea-php74-php-curl
  - ea-php74-php-dba
  - ea-php74-php-devel
  - ea-php74-php-enchant
  - ea-php74-php-exif
  - ea-php74-php-fileinfo
  - ea-php74-php-fpm
  - ea-php74-php-ftp
  - ea-php74-php-gd
  - ea-php74-php-gettext
  - ea-php74-php-gmp
  - ea-php74-php-iconv
  - ea-php74-php-imap
  - ea-php74-php-intl
  - ea-php74-php-ldap
  - ea-php74-php-litespeed
  - ea-php74-php-mbstring
  - ea-php74-php-memcache
  - ea-php74-php-memcached
  - ea-php74-php-mysqlnd
  - ea-php74-php-odbc
  - ea-php74-php-opcache
  - ea-php74-php-pdo
  - ea-php74-php-pgsql
  - ea-php74-php-posix
  - ea-php74-php-process
  - ea-php74-php-pspell
  - ea-php74-php-soap
  - ea-php74-php-sockets
  - ea-php74-php-tidy
  - ea-php74-php-xml
  - ea-php74-php-xmlrpc
  - ea-php74-php-zip
  - ea-php74-runtime
  - ea-php82-libc-client
  
* 2025-08-04 10:07:27 [WARN] Please fix the detected issues before performing the elevation process.
  Read More: https://cpanel.github.io/elevate/blockers/
```

# stefanocampetta.it

ha attualmente `php 7.4`
wordpress: `WordPress 6.2.6`

se metto `php 8.2` il PHP logga questo errore:

```bash
[04-Aug-2025 08:12:48 UTC] PHP Fatal error:  Uncaught Error: Call to undefined function create_function() in /home/stefanocampetta/public_html/wp-content/plugins/organization-schema-widget/organization-schema-widget.php:849
```

EDIT: ho aggiornato **TUTTO** ma il problema rimane. il problema è proprio con quel plugin (organization-schema-widget)

```json
a:11:{i:0;s:19:"akismet/akismet.php";i:1;s:35:"cookie-law-info/cookie-law-info.php";i:2;s:53:"facebook-like-box-widget/facebook-like-box-widget.php";i:3;s:25:"formidable/formidable.php";i:4;s:50:"google-analytics-for-wordpress/googleanalytics.php";i:5;s:19:"jetpack/jetpack.php";i:6;s:57:"organization-schema-widget/organization-schema-widget.php";i:7;s:27:"redirection/redirection.php";i:8;s:23:"sz-google/sz-google.php";i:9;s:24:"wordpress-seo/wp-seo.php";i:10;s:28:"wysija-newsletters/index.php";}
```

lo tolgo direttamente dal database
fatto, ma ho un nuovo errore

```bash
[04-Aug-2025 09:05:24 UTC] PHP Fatal error:  Uncaught Error: Call to undefined function create_function() in /home/stefanocampetta/public_html/wp-content/plugins/sz-google/classes/module/SZGoogleModule.php:210
Stack trace:

```

tolgo ANCHE quel plugin.... (sz-google)

ok, mo' il sito funziona.
ma trolls mi ha detto che vuole cancellare tutto (anche dominio)

pazienza :)



# peromelo.it

ha php 7.4 
## vecchio.peromelo.it

non ha contenuti, elimino il subdomain

## guidojump.peromelo.it

aveva 7.4
aggiornato a 8.2

# paolofalasca.com

ha php 7.4

```php
root@arcady:/home/paolofalasca/www/wp-includes# head -n 20 version.php
<?php
/**
 * WordPress Version
 *
 * Contains version information for the current WordPress release.
 *
 * @package WordPress
 * @since 1.2.0
 */

/**
 * The WordPress version string.
 *
 * Holds the current version number for WordPress core. Used to bust caches
 * and to enable development mode for scripts when running from the /src directory.
 *
 * @global string $wp_version
 */
$wp_version = '6.8.2';
```

ha una versione recente di Wordpress. provo  a mettergli php 8.2

..fatto, pare che il sito si veda ugualmente

# ritafiorentino.it

php 7.2

```bash
<meta name="generator" content="WordPress 6.5.5" />
```

mi aggiungo un utente

plugin attuali

```json
a:9:{i:0;s:19:"akismet/akismet.php";i:1;s:47:"cryout-serious-slider/cryout-serious-slider.php";i:2;s:31:"eu-cookie-law/eu-cookie-law.php";i:3;s:59:"force-regenerate-thumbnails/force-regenerate-thumbnails.php";i:4;s:25:"formidable/formidable.php";i:5;s:50:"google-analytics-for-wordpress/googleanalytics.php";i:6;s:19:"jetpack/jetpack.php";i:7;s:24:"wordpress-seo/wp-seo.php";i:8;s:28:"wysija-newsletters/index.php";}
```

ho tolto il debug.. nel wp-config.php

```php
define('WP_DEBUG', false);
```

