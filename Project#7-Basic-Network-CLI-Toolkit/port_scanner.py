# Simple port scanner: checks a few well-known ports to see which are open.
# Only scan computers you own or have permission to scan.

import socket

# Port number: what it's usually used for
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


def start_port_scanner():
    host = input("Host to scan (press Enter for this computer): ")
    if host == "":
        host = "127.0.0.1"  # 127.0.0.1 always means "this computer"

    print(f"\nScanning {host}...")

    for port in common_ports:
        sock = socket.socket()  # make a new connection
        sock.settimeout(0.5)  # give up after half a second
        result = sock.connect_ex((host, port))  # try to connect, 0 = it worked
        sock.close()

        if result == 0:
            print(f"Port {port} ({common_ports[port]}) is OPEN")
        else:
            print(f"Port {port} ({common_ports[port]}) is closed")

    print("Done!")
