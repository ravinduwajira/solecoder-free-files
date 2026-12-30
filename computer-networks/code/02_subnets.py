# Chapter 15: Try it: let Python cut the cake

import ipaddress

home = ipaddress.ip_network("192.168.1.0/24")

for part in home.subnets(new_prefix=26):
    first, last = part[1], part[-2]
    print(part, "->", first, "to", last)
