## network scanner that lists the ip address of every device on my home network
## only scan your own network

## arping does the scan for us
from scapy.all import arping


## this does the scan
def scan_network():
    print("Scanning... (takes a few seconds)\n")

    ## ask every address from 10.0.0.0 to 10.0.0.255 "who are you?"
    ## answered is the list of devices that replied
    answered, unanswered = arping("10.0.0.0/24", verbose=False)

    ## go through each device that replied and print its ip address
    for sent, received in answered:
        print(received.psrc)


## this is the function that runs when you pick option 3 in the menu in Main.py
def start_network_scanner():
    print("\n---WELCOME TO NETWORK SCANNER---")
    print("1. Scan to see connected devices")
    print("0. Back to main menu")

    match input("Choose an option: "):
        ## 1 runs the scan, then shows this menu again
        case "1":
            scan_network()
            start_network_scanner()
        ## 0 goes back to the menu in Main.py
        case "0":
            print("Back to the main menu...")
            return
        ## anything else also goes back to the main menu
        case _:
            print("Not an option, going back to the main menu.")
