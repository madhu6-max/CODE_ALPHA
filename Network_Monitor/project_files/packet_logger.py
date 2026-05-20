from scapy.all import *
import csv
import datetime


file = open("logs/packet_log.csv","w",newline="")
writer = csv.writer(file)
writer.writerow(["Time","Source","Destination","Protocol"])


def capture(packet):
    if IP in packet:
        protocol = "Unknown"

        if TCP in packet:
            protocol="TCP"

        elif UDP in packet:
            protocol="UDP"

        elif ICMP in packet:
            protocol="ICMP"

        writer.writerow([datetime.datetime.now(),packet[IP].src,packet[IP].dst,protocol])


        print("Saved")
try:
    sniff(prn=capture,store=False)

except KeyboardInterrupt:

  file.close()
  print("CSV Saved")