from scapy.all import sniff

captured_packets = []

def process_packet(packet):
    captured_packets.append(packet)

def start_capture(count=100):
    sniff(prn=process_packet, count=count)
    return captured_packets