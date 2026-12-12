# Project #7 – Packet Sniffer 🚧 *(In progress)*

A simple command-line packet sniffer in Python. It uses the **scapy** library to capture network traffic on my computer and prints a one-line summary of every packet until I press Ctrl+C.

> ⚠️ Only sniff traffic on networks you own or have permission to monitor.

## What it does

- Captures packets live from my network connection
- Prints a numbered one-line summary of each packet
- Stops when I press **Ctrl+C** and tells me how many packets it captured

Example output (made-up addresses):

```
Sniffing packets... press Ctrl+C to stop.
1: Ether / IP / TCP 192.168.1.10:51000 > 142.250.1.1:https S
2: Ether / IP / UDP / DNS Qry "b'example.com.'"
3: Ether / IP / TCP 142.250.1.1:https > 192.168.1.10:51000 SA
Stopped. Captured 3 packets.
```

## Project structure

```
Project#7-Packet-Sniffer/
├── sniffer.py         # the packet sniffer
├── requirements.txt   # libraries the project needs
├── PLAN.md            # small next steps
├── TESTS/             # my practice scripts
└── README.md          # this file
```

## Setup

1. **Install Python 3** from [python.org](https://www.python.org/downloads/).
2. **Install [Npcap](https://npcap.com).** Windows needs it before Python can capture packets.
3. Open a terminal **as Administrator** in this folder. Capturing packets needs admin rights.
4. Create and activate a virtual environment, then install the libraries:

   ```
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## How to run

```
py sniffer.py
```

Open a website to make some traffic, then press **Ctrl+C** to stop.

## What I'm learning

- What a network packet is (IP addresses, ports, TCP vs UDP)
- Using a library (scapy) and a callback function (`prn=handle_packet`)
- Using a global variable to keep a count between function calls
