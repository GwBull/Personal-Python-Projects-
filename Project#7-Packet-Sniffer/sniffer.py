# Live packet viewer: prints every packet until you press Ctrl+C.
# Run in an Administrator terminal (capturing packets needs admin rights).

from scapy.all import sniff

packet_count = 0


def handle_packet(packet):
    global packet_count
    packet_count += 1
    print(f"{packet_count}: {packet.summary()}")


print("Sniffing packets... press Ctrl+C to stop.")
sniff(prn=handle_packet, store=False)
print(f"Stopped. Captured {packet_count} packets.")
