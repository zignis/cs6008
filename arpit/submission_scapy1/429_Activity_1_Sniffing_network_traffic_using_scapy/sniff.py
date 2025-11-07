from scapy.all import *

interfaces = get_if_list()
print("Available interfaces:", interfaces)


pkts = sniff(iface=interfaces, timeout=10)

for pkt in pkts:
    
    # if ICMP in pkt:
    #     print(pkt.summary())

    if pkt.haslayer(Raw):
        if b"secret_flag" in pkt[Raw].load:
            print(pkt.show())
            print(pkt[Raw].load)        
            
    
    # if pkt.haslayer(TCP):
    #     if pkt[TCP].sport ==22 or pkt[TCP].dport == 22:
    #         if pkt[TCP].flags == "S":
    #             print(pkt.summary())

    # if pkt.haslayer(Raw):
    #     if b"username=admin&password" in pkt[Raw].load:
    #         pass_pkt=pkt
    #         #print(pkt.show())
    #         print(pkt[Raw].load)
    #         print(pkt.show())
    
    
    # run curl --user admin:pF3PieQHxfaqjTGAzP0ZNWUi4p8OcAb3 http://localhost:30000/index.php 
    # to get the last flag

    


