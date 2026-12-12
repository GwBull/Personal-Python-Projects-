# Project #7 – Mini IDS with Live Dashboard 🚧 *(In progress)*

A small **Intrusion Detection System (IDS)** written in Python. It watches network traffic on my own machine, flags suspicious activity (starting with port scans), saves the alerts to a database and shows them on a live web dashboard.

I'm building it to learn how packets, detection rules, databases and web APIs fit together. It isn't meant to replace a real IDS like Suricata, Snort or Wazuh.

> ⚠️ Only use this on machines and networks you own or have permission to test.

## How it works

```
 network ──► sniffer.py ──► detector.py ──► database.py ──► server.py ──► browser
            (capture)      (rules/alerts)   (SQLite)       (FastAPI)     (dashboard)
```

| File | Job |
|------|-----|
| `sniffer.py` | Captures network packets with scapy |
| `detector.py` | `Detector` class that checks packets against rules and creates alerts |
| `database.py` | Saves and loads alerts in a SQLite database |
| `server.py` | FastAPI server that sends alerts to the dashboard |
| `static/index.html` | Web page that shows alerts live |

## Progress

- [ ] **Slice 1** – Capture and print packets
- [ ] **Slice 2** – Detect port scans
- [ ] **Slice 3** – Save alerts to SQLite
- [ ] **Slice 4** – Live web dashboard
- [ ] **Slice 5** – More rules and polish

The full plan is in [PLAN.md](PLAN.md).

## Requirements

- Windows with **Python 3**
- **[Npcap](https://npcap.com)**: lets Python capture packets on Windows. When installing, tick *"Support loopback traffic"*.
- Python libraries: `scapy` (Slice 1), plus `fastapi` and `uvicorn` (Slice 4)

## Setup

1. Install Npcap (see above).
2. Open a terminal **as Administrator** in this folder. Capturing packets needs admin rights.
3. Create and activate a virtual environment:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. Install the libraries:

   ```
   pip install scapy
   ```

## How to run

*Coming soon, once Slice 1 is built.*

## What I'm learning

- How network packets work (IP addresses, ports, TCP vs UDP)
- Writing detection rules with a class (same pattern as `QuizBrain` in Project #5)
- Storing data with SQLite and SQL
- Building an API with FastAPI and showing its data on a web page
