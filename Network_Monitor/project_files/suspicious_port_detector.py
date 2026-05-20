from scapy.all import *
from scapy.layers.inet import *

SUSPICIOUS_PORTS=[21,22,23,3389,445,4444]

def capture(packet):
    if TCP in packet:

        sport=packet[TCP].sport
        dport=packet[TCP].dport

        if(sport in SUSPICIOUS_PORTS or dport in SUSPICIOUS_PORTS):
            print("\n[ALERT]Suspicious_Port")
            print("Source:",sport)
            print("Destination:",dport)

sniff(prn=capture,store=False)