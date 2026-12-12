# Network Toolkit – main menu
# Run in an Administrator terminal (the packet sniffer needs admin rights).

from port_scanner import start_port_scanner
from sniffer import start_sniffer
from Scanner import start_network_scanner

logo = r"""
  ╔═══════════════════════════════════════════╗
  ║                                           ║
  ║   _   _ ______ _______          _____     ║
  ║  | \ | |  ____|__   __|        / ____|    ║
  ║  |  \| | |__     | | ___  ___ | |  __     ║
  ║  | . ` |  __|    | |/ _ \/ _ \| | |_ |    ║
  ║  | |\  | |____   | | (_) | (_) | |__| |   ║
  ║  |_| \_|______|  |_|\___/ \___/ \_____|   ║
  ║                                           ║
  ║        N E T W O R K   T O O L K I T      ║
  ║      [o]---[o]---[o]   cli edition   •     ║
  ╚═══════════════════════════════════════════╝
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
