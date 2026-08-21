```table-of-contents
```


# basic usage

Simple host/port discovery (TCP)

```bash
nmap -iL host_list.txt -T4 -Pn -n -p- -oA scan_output
```

Simple host/port discovery (UDP only)

```bash
nmap -T4 -Pn -n -sU -p- -oA scan_output 192.168.88.242
```

For faster UDP scan:

```bash
nmap -sU --min-rate 10000 <target>
```

Some tips:

```bash
-ddd (for intense debug)
--max-retries 0 (if you are pretty confident on your network
```

Scan both TCP and most common UDP ports at one:

```bash
nmap -Pn -sSU -p T:1-65535,U:53,67,68,111,123,161,162,514,631,1701,1812,1813 -iL ips.txt -oA scan_20260521
```
# Generate random host list

```bash
nmap -iR 10 -sL -n
```

# scripts

list of installed scripts:

```bash
grep categories /usr/share/nmap/scripts/*.nse |grep default | awk -F: '{ print $1 }' | sed -e 's/\/usr\/share\/nmap\/scripts\///g'
```

## categories

To only select "safe" scripts:

```bash
nmap -Pn -p445 10.10.10.40 --script "safe"
```

For "safe and vulnerabilities":

```bash
nmap -Pn -p445 10.10.10.40 --script "safe and vuln"
```

## vulners NSE

> It is important to note that the database containing the CVEs is not local, and this script will send traffic out of a network to the Vulners API.

https://www.blackhillsinfosec.com/vulnerability-scanning-with-nmap/
## NSE scripts for DNS

```
nmap -v -PN -sU -p53 -T4 --script=dns-test-open-recursion,dns-safe-recursion-port.nse,dns-safe-recursion-txid.nse host1 ... host2...
```

# NMAP methodology

Start with `-T4` and tune some parameters:

`--max-retries` is 6 by default (with -T4 timing template), we can go with 1 or 2

`--max-rtt-timeout` check first with `ping` or `nping` and set it accordingly

`--host-timeout` you should limit the maximum time that nmap will spend on a single host, possibly with no services at all. Set to 5 o 10 minutes

rif.

https://www.youtube.com/watch?v=okCNbKSdmDA

# statistics

## ports

```bash
nmap -Pn -p- 192.168.88.0/24 -oA nmap-scan
```

to sort list of open ports:

```
grep " open " nmap-scan.nmap | sed -r 's/ +/ /g' | sort | uniq -c | sort -nr


     3 80/tcp open http
      3 22/tcp open ssh
      2 9010/tcp open sdr
      2 8000/tcp open http-alt
      2 443/tcp open https
      1 9000/tcp open cslistener
      1 8443/tcp open https-alt
      1 8291/tcp open unknown
      1 8009/tcp open ajp13
      1 8008/tcp open http
      1 554/tcp open rtsp
      1 53/tcp open domain
      1 5357/tcp open wsdapi
      1 445/tcp open microsoft-ds
      1 3389/tcp open ms-wbt-server
      1 23/tcp open telnet
      1 21/tcp open ftp
      1 2000/tcp open cisco-sccp
      1 139/tcp open netbios-ssn
      1 135/tcp open msrpc
      1 10001/tcp open scp-config
```

## services

```bash
nmap -n -Pn -sSU -p-  -iL targets.txt -sV -oA full_service_scan
```

```bash
egrep -v "^#|Status: Up" full_service_scan.gnmap | cut -d ' ' -f4- | tr ',' '\n' | sed -e 's/^[ \t]*//' | awk -F '/' '{print $7}' | grep -v "^$" | sort | uniq -c | sort -k 1 -nr
   6 Apache httpd
   3 Pure-FTPd
   2 OpenSSH 7.4 (protocol 2.0)
   2 Exim smtpd 4.95
   2 Dovecot pop3d
   1 Postfix smtpd
   1 OpenSSH 6.0p1 Debian 4+deb7u7 (protocol 2.0)
```

## generate a more selection target/port list 

...you need the "greppable" (`-oG`) format:

```bash
grep "Ports:" /tmp/servernet1.gnmap | awk '{
    ip=$2; tcp=""; udp=""
    for(i=1;i<=NF;i++) {
        if($i ~ /\/open\/tcp/) { split($i,a,"/"); tcp=tcp (tcp?",":"") a[1] }
        if($i ~ /\/open\/udp/) { split($i,a,"/"); udp=udp (udp?",":"") a[1] }
    }
    if(tcp || udp) print ip "\t" tcp "\t" udp
}' > /tmp/targets.txt
```

## run services scan ONLY for open ports

```bash
while IFS=$'\t' read ip tcp udp; do
    args="-Pn -sV"
    ports=""
    [ -n "$tcp" ] && ports="T:$tcp"
    [ -n "$udp" ] && ports="${ports}${ports:+,}U:$udp"
    echo "Scanning $ip on ports $ports"
    nmap $args -p "$ports" ${udp:+-sU} ${tcp:+-sT} "$ip" -oA "/tmp/sV_${ip}"
done < /tmp/targets.txt
```

## merge multiple XML

this will generate multiple reports, one for each IP.
To aggregate results:

```python
import glob
from lxml import etree

files = sorted(glob.glob("/tmp/sV_*.xml"))
base = etree.parse(files[0]).getroot()

for f in files[1:]:
    tree = etree.parse(f)
    for host in tree.findall("host"):
        base.append(host)

etree.ElementTree(base).write(
    "/tmp/sV_all.xml",
    pretty_print=True,
    xml_declaration=True,
    encoding="UTF-8"
)
print(f"Merged {len(files)} files into /tmp/sV_all.xml")
```
# Fyodor against Microsoft

```
nmap -v -O -sV -T4 --osscan-guess -oA ms-smbscan --script=smb-enum-domains,smb-enum-processes,smb-enum-sessions,smb-enum-shares,smb-enum-users,smb-os-discovery-smb-security-mode,smb-system-info [TARGET]
```

# Better options for host discovery

```
nmap -sP -PE -PP -PS21,22,23,25,80,113,31339 -PA80,113,443,100432 --source-port 53 -T4 -iL 50K_IPs
```

example for MY company:

```bash
root@wazuh:~# nmap -sP -T4 192.168.69.0/25
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-06-14 16:48 CEST
..
..
Nmap done: 128 IP addresses (16 hosts up) scanned in 10.24 seconds
```

let's change options a bit:

```bash
root@wazuh:~# nmap -sn -T4 192.168.69.0/25 -PS21,22,23,25,80
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-06-14 16:55 CEST
..
..
Nmap done: 128 IP addresses (17 hosts up) scanned in 3.19 seconds
```

we got one more host thanks to `-PS25` (mail servers)
# ndiff

to show "diff" between two nmap scan output

# inventory of our network

Run `nmap` with `-p-` (we want ALL ports) and `-sV` for version details. 

Save output in all supported formats (we are mostly interested in XML).

```
$ sudo nmap -p- 192.168.88.0/24 --open -sV -oA inventory
```

`--open` to avoid filling our inventory with unreacheable ips.

To create a pretty HTML report of our scan:

```
$ xsltproc inventory.xml -o inventory.html
```

![](scan-xsltproc.png)
# insert nmap output into Excel

We need this:

https://github.com/NetsecExplained/Nmap-XML-to-CSV

the nmap's output should be in XML format.

```bash
python3 /home/kali/xml2csv.py -f full_service_scan.xml -csv full_service_scan.csv
```

Then, load csv file into an empty Excel sheet:

Open Excel, Data, import "From text/CSV"
Data with headers
Delimiters -> comma
if IP addresses aren't showing correctly, select "non rilevare tipi di dati" during CSV import.
Remove unwanted columns 

![](_attachments/Pasted%20image%2020251005101410.png)


# maxmind

Download files:

GeoLite2-ASN_

GeoLite2-City_

GeoLite2-Country

Go to Preferences -> Name Resolution -> MaxMind Database Directories

Go to Statistics -> Endpoints -> map

# binary static

Static `nmap` binary (useful on target hosts)

https://github.com/andrew-d/static-binaries/blob/master/binaries/linux/x86_64/nmap