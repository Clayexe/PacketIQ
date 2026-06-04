from collections import Counter
from scapy.layers.inet import IP

def analyze_packets(packets):

    protocols = []
    source_ips = []

    for packet in packets:
        if packet.haslayer(IP):

            protocols.append(packet.proto)
            source_ips.append(packet[IP].src)

    return {
        "protocols": Counter(protocols),
        "source_ips": Counter(source_ips)
    }