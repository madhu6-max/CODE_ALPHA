# Real-Time Network Traffic Monitoring and Threat Detection System

- A Python-based cybersecurity project designed to capture, analyze, monitor, and log network traffic in real time using packet sniffing techniques. The system helps understand packet structures, network protocols, traffic flow, and potential suspicious activity.


---


## Features

### 1.Basic Packet Capture

- Real-time packet sniffing using Scapy
- Capture incoming and outgoing packets

### 2.Protocol Analysis

Supports detection of:

- TCP
- UDP
- ICMP
- DNS

### 3.IP Monitoring

Displays:

- Source IP
- Destination IP
- TTL values

### 4.Port Analysis

Monitors:

- Source ports
- Destination ports
- Common service ports

Examples:

 Port - Service 
----------------
 80 - HTTP 
 443 - HTTPS 
 53 - DNS 
 22 - SSH 
 3389 - RDP 

---

### 5.DNS Monitoring

Tracks:

- DNS queries
- Requested domains

Example:


- google.com
- github.com
- youtube.com


---

### 6.Payload Inspection

Analyzes:

- Raw payload data
- HTTP requests
- Packet contents

---

### 7.Suspicious Activity Detection

Detects traffic involving:

- SSH (22)
- FTP (21)
- SMB (445)
- RDP (3389)
- Telnet (23)

---

### 8.Logging

Exports:

- CSV logs
- PCAP files

Output:

```text
logs/
packet_log.csv

captured_packets/
packets.pcap
```

---

### 9.Visualization

Generates:

- Protocol distribution graphs
- Traffic statistics

---

### 10. Reporting

Creates:

- Network reports
- Traffic summaries

---

## Project Structure


Network_Monitor/

- basic_sniffer.py
- ip_analyzer.py
- protocol_detector.py
- port_monitor.py
- dns_monitor.py
- payload_analyzer.py
- suspicious_port_detector.py
- packet_logger.py
- pcap_saver.py
- advanced_monitor.py
- traffic_graph.py
- report_generator.py

- logs/
- reports/
- graphs/
- screenshots/
- captured_packets/

- README.md
- requirements.txt


---

## Technologies Used

- Python
- Scapy
- Pandas
- Matplotlib
- Rich

---

## Installation

Clone repository:

```bash

git clone <https://github.com/madhu6-max>

cd Network_Monitor
```

Install dependencies:

```bash

pip install -r requirements.txt
```

---

## Run Examples

1. Packet Capture:

```bash

python basic_sniffer.py
```

## Preview

![code](screenshots/basic_network_sniff/code_ss.png)

![output](screenshots/basic_network_sniff/output_ss.png)


---


2. Advanced Monitoring:

```bash

python advanced_monitor.py
```

## Preview

![code](screenshots/adv_monitor/code_ss.png)

![output](screenshots/adv_monitor/output_ss.png)


---


3. DNS Monitoring:

```bash

python dns_monitor.py
```

## Preview

![code](screenshots/dns_monitor/code_ss.png)

![output](screenshots/dns_monitor/output_ss.png)


---


4. Ip Analyzer:

```bash

python ip_analyzer.py
```

## Preview

![code](screenshots/Ip_analyze/code_ss.png)

![output](screenshots/Ip_analyze/output_ss.png)

---


5. Packet Logger:

```bash

python packet_logger.py
```

## Preview

![code](screenshots/Packet_logs/code_ss.png)

![output](screenshots/Packet_logs/output_ss.png)

![output](screenshots/Packet_logs/output_logs_ss.png)

---


6. Payload Analyzer:

```bash

python payload_analyzer.py
```

## Preview

![code](screenshots/payload_analyze/code_ss.png)

![output](screenshots/payload_analyze/output_ss.png)


---


7. Packet Saver:

```bash

python pcap_saver.py
```

## Preview

![code](screenshots/packet_saver/code_ss.png)

![output](screenshots/packet_saver/output_ss.png)

![packets](screenshots/packet_saver/saved_pkts.png)


---

8. Port Monitor:

```bash

python port_monitor.py
```

## Preview

![code](screenshots/port_monitor/code_ss.png)

![output](screenshots/port_monitor/output_ss.png)


---


9. Protocol Detector:

```bash

python protocol_detector.py
```

## Preview

![code](screenshots/protocol_detector/code_ss.png)

![output](screenshots/protocol_detector/output_ss.png)


---


10. Suspicious Port Detector:

```bash

python suspicious_port_detector.py
```

## preview

![code](screenshots/suspicious_port_detect/output_ss.png)

![output](screenshots/suspicious_port_detect/output_ss.png)

---


11. Network Traffic:

```bash

python traffic_graph.py
```

## Preview

![code](screenshots/Network_traffic/code_ss.png)

![graph](screenshots/Network_traffic/graph_ss.png)

![graph](screenshots/Network_traffic/Traffic_graph.png)


---


12. Reports:

```bash

python report_generator.py
```

---

## Learning Outcomes

This project demonstrates understanding of:

- Network traffic analysis
- Packet structures
- TCP/IP protocols
- DNS monitoring
- Traffic logging
- Threat detection
- PCAP analysis
- Cybersecurity monitoring concepts

---


## Future Improvements

Planned:

- Live dashboard
- Threat scoring
- Interface selection
- SIEM integration
- Machine learning anomaly detection

---

## Author

*Madhu veera kumar*
Cybersecurity student focused on network analysis, Python automation, and practical security monitoring.