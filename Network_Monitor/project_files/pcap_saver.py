from scapy.all import *
packets=[]
def capture(pkt):
    packets.append(pkt)
    print(pkt.summary())

try:
    sniff(prn=capture,store=False)

except KeyboardInterrupt:
        pass
wrpcap("captured_packets/packets.pcap",packets)
print("PCAP Saved")