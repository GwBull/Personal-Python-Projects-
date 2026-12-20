> 📦 **This project has moved to its own repo: [Network CLI Toolkit](https://github.com/GwBull/Network-CLI-Toolkit).** The code here is an older copy and won't be updated.

# Project #8 – Basic Network CLI Toolkit 🚧 *(In progress)*

A beginner command-line network toolkit in Python. A menu lets you pick a tool, run it, and come back to the menu when it's done.

> ⚠️ Only sniff or scan networks and computers you own or have permission to test.

## Tools

| # | Tool | What it does | Needs Administrator? |
|---|------|--------------|----------------------|
| 1 | **Packet sniffer** | Captures live network traffic with scapy and prints a numbered one-line summary of each packet until you press Ctrl+C | Yes |
| 2 | **Port scanner** | Checks a short list of well-known ports on a host and says which are open | No |
| 3 | **Network scanner** 🚧 | Will find the devices on my local network  | – |

## Example

```
=== Network Toolkit ===
1. Packet sniffer
2. Port scanner
3. Network scanner
0. Quit
Choose an option: 2
Host to scan (press Enter for this computer):

Scanning 127.0.0.1...
Port 21 (FTP) is closed
Port 22 (SSH) is closed
Port 23 (Telnet) is closed
Port 25 (SMTP) is closed
Port 53 (DNS) is closed
Port 55 (SMTP) is closed
Port 80 (HTTP) is closed
Port 135 (Windows) is OPEN
Port 443 (HTTPS) is closed
Port 3389 (Remote Desktop) is closed
Done!
```

Packet sniffer output (made-up addresses):

```
Sniffing packets... press Ctrl+C to stop.
1: Ether / IP / TCP 192.168.1.10:51000 > 142.250.1.1:https S
2: Ether / IP / UDP / DNS Qry "b'example.com.'"
3: Ether / IP / TCP 142.250.1.1:https > 192.168.1.10:51000 SA
Stopped. Captured 3 packets.
```

## Project structure

```
Project#7-Basic-Network-CLI-Toolkit/
├── Main.py                # the menu – start here
├── README.md              # this file
├── requirements.txt       # libraries the project needs
├── tools/                 # one file for each tool
│   ├── NetworkSniffer.py  # tool 1: packet sniffer
│   ├── port_scanner.py    # tool 2: port scanner
│   └── NetworkScanner.py  # tool 3: network scanner
├── docs/
│   └── PLAN.md            # ideas for next steps
└── TESTS/
    └── TESTSCAPY.py       # my practice scripts
```

`Main.py`, `README.md` and `requirements.txt` stay in the main folder. `Main.py` is the file you run, GitHub shows the README on the folder's page, and `pip` looks for `requirements.txt` there. Everything else lives in its own folder. `Main.py` imports each tool from the `tools` folder, for example `from tools.NetworkSniffer import start_sniffer`.

## Setup (Windows)

1. **Install Python 3** from [python.org](https://www.python.org/downloads/).
2. **Install [Npcap](https://npcap.com).** The packet sniffer needs it to capture packets on Windows.
3. Open a terminal in this folder. Use **Run as administrator** if you want to use the packet sniffer.
4. Create and activate a virtual environment, then install the libraries:

   ```
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

   If PowerShell says running scripts is disabled, run
   `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

## How to run

```
py Main.py
```

Pick a tool by typing its number. Press **Ctrl+C** to stop the packet sniffer and go back to the menu. Type **0** to quit.

The tools only run from the menu in `Main.py`, not on their own.

## How it works

- **The menu** is a `while True` loop with a `match`/`case` statement (Python's version of a switch). `case "0"` uses `break` to leave the loop.
- **The packet sniffer** calls scapy's `sniff()` with `prn=handle_packet`, so scapy calls `handle_packet` once for every packet it captures.
- **The port scanner** keeps the ports in a dictionary (`port: name`) and loops over it. For each port it uses Python's built-in `socket` module to try to connect. `connect_ex()` returns `0` when the connection works, which means the port is open.

## What I'm learning

- What a network packet is (IP addresses, ports, TCP vs UDP)
- Using a library (scapy) and a callback function
- Sockets and how a port scan works
- Splitting a program into files and folders, and importing functions from them
- Menus with `while True`, `match`/`case` and `break`
