## live packet sniffer that prints every packet until you press Ctrl+C
## this needs to be run in an administrator terminal because capturing packets needs admin rights

## sniff is the function from scapy that captures the packets for us
from scapy.all import sniff

## this keeps count of how many packets we have captured
packet_count = 0


## scapy calls this function once for every packet it captures
def handle_packet(packet):
    ## global lets us change the packet_count variable that was made outside the function
    global packet_count
    ## add 1 to the count every time we get a packet
    packet_count += 1
    ## packet.summary() gives us a one line summary of the packet e.g. Ether / IP / TCP
    print(f"{packet_count}: {packet.summary()}")


## this is the function that runs when you pick option 1 in the menu in Main.py
def start_sniffer():
    global packet_count
    ## reset the count to 0 every time the sniffer starts
    packet_count = 0
    print("Sniffing packets... press Ctrl+C to stop.")
    ## this starts capturing packets
    ## prn=handle_packet tells scapy which function to call for each packet
    ## store=False means it doesnt save every packet in memory so it doesnt fill up
    ## it keeps going until you press Ctrl+C
    sniff(prn=handle_packet, store=False)
    ## once you press Ctrl+C it stops and prints how many packets it captured
    print(f"Stopped. Captured {packet_count} packets.")


## this only runs if you start this file on its own with py sniffer.py
## it doesnt run when Main.py imports it
if __name__ == "__main__":
    start_sniffer()
