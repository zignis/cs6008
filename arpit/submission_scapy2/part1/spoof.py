from scapy.all import *

# Create IP Packet
ippacket = IP()
# Put IP address to spoof here
ippacket.src = "192.168.14.12"

# Your ethernet IP address, typically the one with interface eth0, ensXX, wlan0, or equivalent.

# ippacket.dst = "172.17.0.3"
ippacket.dst = "127.0.0.1"

# Create ICMP Packet
# icmp_layer = ICMP()
udppacket = UDP(sport=12345, dport=30001)

#Create Final packet
packetToSend = ippacket/udppacket/Raw(load="Hello")

# Send the packet
send(packetToSend)
