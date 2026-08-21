```table-of-contents
```
# wep

```bash
cat > wep.conf
network={
	ssid="Collider"
    key_mgmt=NONE
    wep_key0=3C1C3A3BAB
    wep_tx_keyidx=0
}
```

```bash
wpa_supplicant -c wep.conf -i wlan0
```

# wpa/wpa2

```bash
cat > wpa.conf
network={
	ssid="ILLUMINATI"
    psk="password123"
}
```

`wpa_supplicant -c wpa.conf -i wlan0`

# wpa3

same as wpa, but with: `key_mgmt=SAE`
# wpa enterprise

```bash
network={
  ssid="Company"
  key_mgmt=WPA-EAP
  identity="DOMAIN\Administrator"
  password="Password@123"
}
```

