## length column

In short, _**It is the size of the network packet**_

![](Pasted%20image%2020250208093930.png)

matches this:

![](Pasted%20image%2020250208094007.png)

## ETHERNET MTU

https://www.youtube.com/watch?v=XMcYwr-yJGA

è settato su INTERFACCE, non è negoziato *dinamicamente*

le interfacce di un router NON SANNO chiaramente il valore MTU di altre interfacce attraversate nel path

## IP MTU

questo valore riguarda solo i pacchetti ip, mentre quello di prima (ethernet) riguarda qualsiasi frame che attraversa l'interfaccia

https://learningnetwork.cisco.com/s/question/0D53i00000Kt7jzCAB/tcp-interface-mtu-vs-ip-mtu

## MSS

questo valore è settato a livello TCP, ed è **negoziato tra endpoints!**

generalmente lo troviamo a `1460` perché:

![](Pasted%20image%2020250208094915.png)

![](Pasted%20image%2020250208095128.png)

