import matplotlib.pyplot as plt
protocols=["TCP","UDP","ICMP"]
counts=[50,20,10]
plt.figure(figsize=(6,4))
plt.bar(protocols,counts)
plt.xlabel("Protocols")
plt.ylabel("Packets")
plt.title("Network Traffic")
plt.savefig("traffic.png")
plt.show()