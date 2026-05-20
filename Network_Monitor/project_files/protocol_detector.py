from scapy.all import *
from scapy.layers.inet import *

def capture(packet):
    if TCP in packet:
        print("TCP")
    elif UDP in packet:
        print("UDP")
    elif ICMP in packet:
        print("ICMP")

sniff(prn=capture,store=False)