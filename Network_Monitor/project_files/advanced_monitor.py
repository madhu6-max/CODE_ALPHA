from scapy.all import *
from collections import Counter
stats=Counter()

def capture(packet):
    if IP in packet:
        print("\nSource:",packet[IP].src)
        print("\nDestination:",packet[IP].dst)

        if TCP in packet:
            stats["TCP"]+=1
            print("TCP")
        
        elif UDP in packet:
            stats["UDP"]+=1
            print("UDP")
        
        elif ICMP in packet:
            stats["ICMP"]+=1
            print("ICMP")

            print("stats:",dict(stats))

sniff(prn=capture,store=False)