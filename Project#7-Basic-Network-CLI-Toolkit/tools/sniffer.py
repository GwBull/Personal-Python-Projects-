## live packet sniffer that prints every packet until you press Ctrl+C
## this needs to be run in an administrator terminal because capturing packets needs admin rights

## a packet is a small piece of data sent over the network
## everything you do online like loading a website is split up into lots of packets

## sniff is the function from scapy that captures the packets for us
## scapy isnt built into python so it has to be installed with pip install -r requirements.txt
from scapy.all import sniff

## this keeps count of how many packets we have captured
## its made outside the functions so both functions can use it
packet_count = 0


## scapy calls this function once for every packet it captures
## we dont call it ourselves, scapy does it and passes the packet in as the parameter
def handle_packet(packet):
    ## global lets us change the packet_count variable that was made outside the function
    global packet_count
    ## add 1 to the count every time we get a packet
    packet_count += 1
    ## packet.summary() gives us a one line summary of the packet e.g. Ether / IP / TCP
    ## Ether is the local network, IP is the address it came from and is going to
    ## TCP or UDP is the type of connection, then it shows the ports
    print(f"{packet_count}: {packet.summary()}")


## this is the function that runs when you pick option 1 in the menu in Main.py
def start_sniffer():
    ## global again because we change packet_count in this function too
    global packet_count
    ## reset the count to 0 every time the sniffer starts
    ## otherwise the second time you run it from the menu it would carry on from the last count
    packet_count = 0
    print("Sniffing packets... press Ctrl+C to stop.")
    ## this starts capturing packets
    ## prn=handle_packet tells scapy which function to call for each packet
    ## store=False means it doesnt save every packet in memory so it doesnt fill up
    ## there is no count so it keeps going until you press Ctrl+C
    sniff(prn=handle_packet, store=False)
    ## scapy catches the Ctrl+C itself so the program doesnt crash, it just moves on to the next line
    ## then it prints how many packets it captured and goes back to the menu
    print(f"Stopped. Captured {packet_count} packets.")


## this only runs if you start this file on its own with py tools/sniffer.py
## it doesnt run when Main.py imports it
if __name__ == "__main__":
    start_sniffer()
