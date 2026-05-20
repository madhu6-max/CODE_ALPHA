from scapy.all import *
from scapy.layers.inet import IP

def capture(packet):
    if IP in packet:
        print("Source:",packet[IP].src)
        print("Destination:",packet[IP].dst)

sniff(prn=capture,store=False)