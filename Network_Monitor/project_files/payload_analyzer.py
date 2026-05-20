from scapy.all import *

def capture(packet):
    if Raw in packet:
         payload=packet[Raw].load

         print("===== RAW PAYLOAD =====")
         print(payload[:100])
         
         try:
            print("===== DECODED =====")
            print(payload(errors="ignore"))

         except:
             print("cannot be decode")

sniff(prn=capture,store=False)