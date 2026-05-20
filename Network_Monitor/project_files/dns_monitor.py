from scapy.all import *
from scapy.layers.dns import *

def capture(packet):
    if DNS in packet:
        try:
            print("DNS Query:",packet[DNSQR].qname.decode())

        except:
            pass

sniff(prn=capture,store=False)