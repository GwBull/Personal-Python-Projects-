# Slice 1 – See packets
# Captures network packets and prints one line for each.
# Run in a terminal opened "as Administrator" (capturing needs admin rights).

from datetime import datetime

from scapy.all import ICMP, IP, TCP, UDP, sniff

# Which network interface to listen on. None means scapy picks the default one.
# If you see nothing, list your interfaces with:
#   py -c "from scapy.all import show_interfaces; show_interfaces()"
# and put the name here, e.g. INTERFACE = "Wi-Fi"
INTERFACE = None


def describe_packet(packet):
    """Turn a packet into one readable line, or None if it isn't an IP packet."""
    # Skip anything without an IP layer (e.g. ARP), we only care about IP for now
    if IP not in packet:
        return None

    src_ip = packet[IP].src
    dst_ip = packet[IP].dst

    # Work out the protocol and the ports (ICMP/ping has no ports)
    if TCP in packet:
        protocol = "TCP"
        src = f"{src_ip}:{packet[TCP].sport}"
        dst = f"{dst_ip}:{packet[TCP].dport}"
    elif UDP in packet:
        protocol = "UDP"
        src = f"{src_ip}:{packet[UDP].sport}"
        dst = f"{dst_ip}:{packet[UDP].dport}"
    elif ICMP in packet:
        protocol = "ICMP"
        src = src_ip
        dst = dst_ip
    else:
        protocol = "OTHER"
        src = src_ip
        dst = dst_ip

    time = datetime.now().strftime("%H:%M:%S")
    return f"{time}  {protocol:<5}  {src:<22} -> {dst}"


def handle_packet(packet):
    """Called by scapy once for every packet it captures."""
    line = describe_packet(packet)
    if line:
        print(line)


if __name__ == "__main__":
    print("Sniffing packets... press Ctrl+C to stop.\n")
    # prn = the function to call for each packet
    # store=False = don't keep every packet in memory (it would fill up fast)
    sniff(iface=INTERFACE, prn=handle_packet, store=False)
