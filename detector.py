from collections import Counter
from scapy.layers.inet import IP

def detect_port_scan(packets):

    ip_ports = {}

    for packet in packets:

        if packet.haslayer(IP):

            src = packet[IP].src

            if hasattr(packet, "dport"):

                port = packet.dport

                if src not in ip_ports:
                    ip_ports[src] = set()

                ip_ports[src].add(port)

    alerts = []

    for ip, ports in ip_ports.items():

        if len(ports) > 20:
            alerts.append(
                f"Possible Port Scan Detected from {ip}"
            )

    return alerts