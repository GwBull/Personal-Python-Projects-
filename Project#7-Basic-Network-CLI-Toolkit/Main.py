# Network Toolkit – main menu
# Run in an Administrator terminal (the packet sniffer needs admin rights).

from port_scanner import start_port_scanner
from sniffer import start_sniffer
from Scanner import start_network_scanner

logo = r"""
   ____            _        _   
  |  _ \ __ _  ___| | _____| |_ 
  | |_) / _` |/ __| |/ / _ \ __|
  |  __/ (_| | (__|   <  __/ |_ 
  |_|   \__,_|\___|_|\_\___|\__|
   ____        _  __  __
  / ___| _ __ (_)/ _|/ _| ___ _ __
  \___ \| '_ \| | |_| |_ / _ \ '__|
   ___) | | | | |  _|  _|  __/ |
  |____/|_| |_|_|_| |_|  \___|_|

        >> sniffing packets... <<
     [~] ethernet  [~] ip  [~] tcp/udp
"""
print(logo)

while True:
    print("\n=== Network Toolkit ===")
    print("1. Packet sniffer")
    print("2. Port scanner")
    print("3. Network scanner")
    print("0. Quit")

    choice = input("Choose an option: ")

    match choice:
        case "1":
            start_sniffer()
        case "2":
            start_port_scanner()
        case "3":
            start_network_scanner()
        case "0":
            print("Goodbye!")
            break  # leave the while loop, which ends the program
        case _:
            print("Not an option, try again.")
