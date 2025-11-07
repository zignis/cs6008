from scapy.all import *

# Put the interface(s) of loopback interface.
interfaces = ['eth0']

# to listen to syn ack in portscanner.py
# interfaces = ['lo']
# def tcp_rec(pkt):
#     if pkt.haslayer(TCP):
#         if pkt[TCP].flags == 0x12:
#             print(pkt[TCP].sport)
# pkt = sniff(iface=interfaces, filter='tcp', prn=tcp_rec)

# pkt = sniff(iface=interfaces, filter='udp or host 192.168.14.12', count=10, prn=lambda x: x.show())

pkt = sniff(iface=interfaces, filter='udp and host 192.168.14.12', count=10, prn=lambda x: x.show())

for p in pkt:
    print(p.summary)
    if p.haslayer(Raw):
        print("here\n")
        print(p[Raw].load)
        print(p[Raw].load.decode('utf-8'))

