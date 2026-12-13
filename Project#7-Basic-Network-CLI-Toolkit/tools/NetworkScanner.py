
import socket

from scapy.all import get_if_addr, conf

def start_network_scanner():
    # Write your network scanner here
    print("---WELCOME TO NETWORK SCANNER---")
    print("1. Scan TO SEE CONNECTED DEVICES")
    print("0. Back to main menu")

    match input("Choose an option: "):
            ## 1 calls this same function again so it starts a new scan
            case "1":
                start_network_scanner()
            ## return leaves this function and goes back to the menu in Main.py
            ## we cant use break here because break only works inside a loop
            case "0":
                print("Back to the main menu...")
                return
            ## anything else also goes back to the main menu
            case _:
                print("Not an option, going back to the main menu.")

def start_network_scanner():

     print(f"Your IP address: {get_if_addr(conf.iface)}")
     ## get the local network address 
     ## get_if_addr(conf.iface) gets the ip address of the interface we are using
    