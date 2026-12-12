# Simple port scanner: tries to connect to each port and reports the open ones.
# Only scan computers you own or have permission to scan.

import socket


def scan_port(host, port):
    """Return True if the port is open, False if not."""
    # A socket is one end of a network connection
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # IPv4 + TCP
    sock.settimeout(0.5)  # give up on a port after half a second
    result = sock.connect_ex((host, port))  # 0 means the connection worked
    sock.close()
    return result == 0


def start_port_scanner():
    host = input("Host to scan (press Enter for this computer): ") or "127.0.0.1"

    try:
        start_port = int(input("Start port (e.g. 1): "))
        end_port = int(input("End port (e.g. 1024): "))
    except ValueError:
        print("Ports must be numbers.")
        return

    print(f"\nScanning {host} from port {start_port} to {end_port}...")
    open_ports = []

    try:
        for port in range(start_port, end_port + 1):
            if scan_port(host, port):
                print(f"Port {port} is OPEN")
                open_ports.append(port)
    except socket.gaierror:
        print(f"Couldn't find a host called '{host}'.")
        return

    print(f"Done. Found {len(open_ports)} open port(s).")


# Only runs when you start this file directly (py port_scanner.py)
if __name__ == "__main__":
    start_port_scanner()
