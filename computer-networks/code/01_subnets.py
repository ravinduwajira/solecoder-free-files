# Chapter 15: Try it: let Python cut the cake

import ipaddress

home = ipaddress.ip_network("192.168.1.0/24")
print(home.num_addresses, "addresses")
print(home.num_addresses - 2, "machines")
