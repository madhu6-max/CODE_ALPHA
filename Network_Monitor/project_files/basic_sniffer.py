from scapy.all import sniff
def capture(packet):
    print(packet.summary())

print("Starting packet capture..")

sniff(prn=capture,store=False)