```table-of-contents
```

# only-syn

to see only traffic which *starts* (SYN) from this machine (ip: 1.2.3.4)

```bash
tcpdump -nn 'tcp[tcpflags] == tcp-syn' and src host 1.2.3.4
```

# split a single PCAP file to multiple pcap

```bash
$ tcpdump -r maccdc2012_00000.pcap -C 100 -w mac-file.pcap
```

result:

```bash
[sugo@dick1 split]$ ls -l
total 2097076
-rw-r--r-- 1 sugo sugo 1073676747 Apr 10  2022 maccdc2012_00000.pcap
-rw-r--r-- 1 sugo sugo  100000468 Oct  1 17:52 mac-file.pcap
-rw-r--r-- 1 sugo sugo  100000037 Oct  1 17:52 mac-file.pcap1
-rw-r--r-- 1 sugo sugo   73676006 Oct  1 17:52 mac-file.pcap10
-rw-r--r-- 1 sugo sugo  100000092 Oct  1 17:52 mac-file.pcap2
-rw-r--r-- 1 sugo sugo  100000037 Oct  1 17:52 mac-file.pcap3
-rw-r--r-- 1 sugo sugo  100000072 Oct  1 17:52 mac-file.pcap4
-rw-r--r-- 1 sugo sugo  100000065 Oct  1 17:52 mac-file.pcap5
-rw-r--r-- 1 sugo sugo  100000051 Oct  1 17:52 mac-file.pcap6
-rw-r--r-- 1 sugo sugo  100000050 Oct  1 17:52 mac-file.pcap7
-rw-r--r-- 1 sugo sugo  100000096 Oct  1 17:52 mac-file.pcap8
-rw-r--r-- 1 sugo sugo  100000013 Oct  1 17:52 mac-file.pcap9
```





