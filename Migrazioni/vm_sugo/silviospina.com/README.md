server di origine:

![](Pasted%20image%2020240505162648.png)

temo che questa roba NON funzionerà su php > 5.6...

```php
root@vm:/home/silviospina/grafica/include# cat dbconn.php
<?php

$connessione = mysql_connect("localhost","silviosp_silvio","Mh0tBa2wy6xE")or die("Connessione non riuscita: " . mysql_error());
$dbsel = mysql_select_db("silviosp_silvio", $connessione) or die("Errore nella selezione del database");
```

