from scapy.all import *


for port in range(10000, 65536):
    pkt = IP(dst="127.0.0.1")/TCP(dport=port, flags="S")
    print(port)
    # send here listen in sniff.py
    send(pkt)
    
    
    
    
from scapy.all import IP, TCP, sr1
import sys

# Target IP (adjust if needed)
target_ip = "127.0.0.1"

# Port range > 10000
start_port = 10001
end_port = 65535

# Timeout for response
timeout = 1

open_ports = []

print(f"Scanning TCP ports > 10000 on {target_ip}...")

for port in range(start_port, end_port + 1):
    pkt = IP(dst=target_ip)/TCP(dport=port, flags="S")
    response = sr1(pkt, timeout=timeout, verbose=0)

    if response and response.haslayer(TCP):
        if response[TCP].flags == 0x12:  # SYN-ACK
            open_ports.append(port)
            # Send RST to close connection
            sr1(IP(dst=target_ip)/TCP(dport=port, flags="R"), timeout=timeout, verbose=0)

print(f"Number of open TCP ports > 10000: {len(open_ports)}")

# Write result to answers.txt
with open("answers.txt", "w") as f:
    f.write(str(len(open_ports)))
