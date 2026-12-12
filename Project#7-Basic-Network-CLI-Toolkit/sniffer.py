# Live packet viewer: prints every packet until you press Ctrl+C.
# Run in an Administrator terminal (capturing packets needs admin rights).

from scapy.all import sniff

packet_count = 0


def handle_packet(packet):
    global packet_count
    packet_count += 1
    print(f"{packet_count}: {packet.summary()}")


def start_sniffer():
    global packet_count
    packet_count = 0  # start from 0 each time the sniffer is run
    print("Sniffing packets... press Ctrl+C to stop.")
    sniff(prn=handle_packet, store=False)
    print(f"Stopped. Captured {packet_count} packets.")


# Only runs when you start this file directly (py sniffer.py),
# not when Main.py imports it.
if __name__ == "__main__":
    start_sniffer()
