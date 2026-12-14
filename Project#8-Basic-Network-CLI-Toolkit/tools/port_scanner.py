## simple port scanner that checks a few well known ports to see which ones are open
## only scan computers you own or have permission to scan

## socket is built into python and lets us make network connections
## we dont need to pip install it like scapy
import socket

## this creates a dictionary of port numbers and what they are usually used for
## the port number is the key and the name is the value so we can print both
## a port is like a door on a computer, each program listens on its own door number
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    55: "SMTP",
    80: "HTTP",
    135: "Windows",
    443: "HTTPS",
    3389: "Remote Desktop",
}


## this is the function that runs when you pick option 2 in the menu in Main.py
def start_port_scanner():

    ## prompt user for the host they want to scan
    ## a host can be an ip address like 192.168.1.1 or a name like example.com
    host = input("Host to scan IPV4 (press Enter for this computer): ")
    ## if the user just presses enter, input gives back an empty string ""
    ## so we scan this computer instead
    ## 127.0.0.1 always means this computer
    if host == "":
        host = "127.0.0.1"
        ### print the host we are scanning so the user knows what is happening
        print("Scanning this computer...")
        ## all computers have a name too, we can get it with gethostname
        print(f"Computer name: {socket.gethostname()}")
        ## every computer loops back to itself on 127.0..0.1 so we can check that too
    else:
        ## if the user typed a host name we can get the ip address with gethostbyname
        print(f"IP address: {socket.gethostbyname(host)}")
        ## we can also get the host name from the ip address with gethostbyaddr
        print(f"Host name: {socket.gethostbyaddr(host)[0]}")
        ## this line prints the host we are scanning so the user knows what is happening
        ## it prints out the host name and the ip address in brackets
        print("Scanning Host...")

    ## loop through each port in the common_ports dictionary
    ## looping over a dictionary gives us the keys which are the port numbers
    for port in common_ports:
        ## this creates a new socket which is like one end of a network connection
        sock = socket.socket()
        ## give up on the port after half a second so the scan doesnt get stuck
        ## waiting on a port that never answers
        sock.settimeout(0.5)
        ## try to connect to the host on this port
        ## the host and port go in brackets together because connect_ex needs them as one thing (a tuple)
        ## connect_ex gives back 0 if the connection worked and a different number if it didnt
        result = sock.connect_ex((host, port))
        ## close the connection now that we know the answer
        ## so we dont leave lots of connections open
        sock.close()

        ## if the result is 0 the port is open, if not its closed
        ## common_ports[port] gets the name of the port from the dictionary e.g. 80 = HTTP
        if result == 0:
            print(f"Port {port} ({common_ports[port]}) is OPEN")
        else:
            print(f"Port {port} ({common_ports[port]}) is closed")

    ## once the loop has checked every port we print done
    print("Done!")

    ## ask the user if they want to scan another host or go back to the main menu
    print("\n=== Port Scanner ===")
    print("1. Enter a new host to scan")
    print("0. Back to main menu")

    match input("Choose an option: "):
        ## 1 calls this same function again so it starts a new scan
        case "1":
            start_port_scanner()
        ## return leaves this function and goes back to the menu in Main.py
        ## we cant use break here because break only works inside a loop
        case "0":
            print("Back to the main menu...")
            return
        ## anything else also goes back to the main menu
        case _:
            print("Not an option, going back to the main menu.")