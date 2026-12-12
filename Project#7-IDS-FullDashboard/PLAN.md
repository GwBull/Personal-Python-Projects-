# Mini IDS — Plan

## What I'm building

A small **Intrusion Detection System (IDS)** in Python. It watches network traffic on my
own machine, spots suspicious behaviour (starting with port scans), saves what it finds,
and shows the alerts on a live web dashboard.

**Goal:** learn how networks, detection rules, databases and web APIs fit together.
This isn't meant to replace a real IDS like Suricata, Snort or Wazuh.

**Rule:** only monitor and scan machines and networks I own or have permission to test.

---

## How it works (the big picture)

```
 network ──► sniffer.py ──► detector.py ──► database.py ──► server.py ──► browser
            (capture)      (rules/alerts)   (SQLite)       (FastAPI)     (dashboard)
```

Each box is one file with one job. Data flows left to right. Each one only talks to its
neighbours.

---

## Folder layout

```
Project#7-IDS-FullDashboard/
├── PLAN.md          # this file
├── README.md        # what it is + how to run it
├── requirements.txt # pip packages (scapy, fastapi, uvicorn)
├── sniffer.py       # captures packets              (Slice 1)
├── detector.py      # Detector class: the rules       (Slice 2)
├── database.py      # save/load alerts in SQLite      (Slice 3)
├── server.py        # FastAPI app serving alerts      (Slice 4)
└── static/
    └── index.html   # the dashboard page              (Slice 4)
```

Files only get created once their slice starts. Don't make empty files ahead of time.

---

## Setup (do once, before Slice 1)

- [ ] Install **Npcap** (https://npcap.com). Windows needs it before Python can capture packets.
      During install, tick *"Support loopback traffic"* so traffic to `127.0.0.1` can be seen too.
- [ ] Create a virtual environment: `python -m venv .venv`, then activate it.
- [ ] `pip install scapy` (the others come later).
- [ ] Capturing packets needs admin rights, so run the terminal **as Administrator**.
- [ ] Add `.venv/` and `*.db` to `.gitignore`.

---

## The slices

Finish each slice and make sure it runs before starting the next one.

### Slice 1 — See packets
**Build:** `sniffer.py` uses scapy's `sniff()` to capture packets and print one line per
packet: time, source IP, destination IP, protocol, destination port.

**Learn:** what a packet is, IP addresses vs ports, TCP vs UDP, callback functions.

**Done when:** I run it, open a website, and watch lines scroll by.

---

### Slice 2 — Detect one thing (port scan)
**Build:** `detector.py` with a `Detector` class (same idea as `QuizBrain`):
- it keeps a dictionary `{source_ip: set of ports touched}` with timestamps
- method `check(packet)` → returns an alert if one IP hits **more than 20 different ports
  within 10 seconds**
- `sniffer.py` hands each packet to the detector and prints any alert

**Learn:** keeping state in a class, dictionaries of sets, time windows, thresholds,
false positives.

**Done when:** I scan my own machine (e.g. `nmap 127.0.0.1` or from another device I own)
and see a `PORT SCAN from x.x.x.x` alert. Normal browsing does **not** trigger it.

---

### Slice 3 — Remember it
**Build:** `database.py` using Python's built-in `sqlite3`:
- table `alerts(id, timestamp, rule, source_ip, details)`
- functions `save_alert(alert)` and `get_alerts(limit=50)`

**Learn:** SQL basics (CREATE TABLE, INSERT, SELECT), parameterised queries (`?`) instead of
string formatting.

**Done when:** I trigger an alert, close the program, reopen it, and the alert is still in
the database.

---

### Slice 4 — Show it
**Build:**
- `server.py` with a FastAPI app: `GET /api/alerts` returns alerts as JSON
- `static/index.html` fetches `/api/alerts` every few seconds and shows them in a table
- `pip install fastapi uvicorn`, then run with `uvicorn server:app --reload`

**Learn:** what an API is, JSON, HTTP GET, how a web page asks a server for data.

**Done when:** sniffer running in one terminal, server in another, and a new scan shows
up in the browser without me refreshing.

---

### Slice 5 — Polish (pick any, in any order)
- [ ] More rules, each its own method on `Detector`:
  - SYN flood (lots of SYN packets, few completed connections)
  - ICMP/ping sweep (one IP pinging many hosts)
  - Traffic to a "blocklist" of IPs loaded from a text file
- [ ] Severity levels (low / medium / high) and colours on the dashboard
- [ ] Stop repeat alerts (don't alert on the same IP + rule more than once a minute)
- [ ] Config file for thresholds instead of hard-coded numbers
- [ ] Desktop or Discord notification for high-severity alerts
- [ ] Charts: alerts per hour, top source IPs
- [ ] Unit tests for `Detector` using fake packets (no network needed)

---

## Things I expect to trip on
- **"No libpcap provider available"** → Npcap isn't installed, or the terminal isn't admin.
- **Seeing nothing** → scapy may be listening on the wrong network interface; list them
  with `scapy.all.get_if_list()` and pass `iface=` to `sniff()`.
- **Too many alerts** → thresholds too low; tune them and write down why.
- **Two programs, one database** → sniffer writes, server reads; SQLite handles this fine
  at this size.

## Progress log
| Date | Slice | What I did / learned |
|------|-------|----------------------|
|      |       |                      |
