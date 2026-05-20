from datetime import datetime
report=open("reports/report.txt","w")
report.write("Network_Monitor Report\n")
report.write(f"generate:{datetime.now()}\n")
report.write("\nProtocols:\n")
report.write("TCP:50\n")
report.write("UDP:20\n")
report.write("ICMP:10\n")

report.close()
print("Report Generated")