# Chapter 15: Try it: let Python cut the cake

import ipaddress

def same(a, b, mask):
    one = ipaddress.ip_interface(f"{a}/{mask}")
    two = ipaddress.ip_interface(f"{b}/{mask}")
    return one.network == two.network

print(same("192.168.1.70", "192.168.1.100", 26))
print(same("192.168.1.70", "192.168.1.60", 26))
