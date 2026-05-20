from scapy.all import *
from scapy.layers.inet import *

def capture(packet):
    if TCP in packet:
        print("Source Port:",packet[TCP].sport)
        print("Destination Port:",packet[TCP].dport)

sniff(prn=capture,store=False)