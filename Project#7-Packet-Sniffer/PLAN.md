# Packet Sniffer — Plan

Small steps. Finish one and check it works before starting the next.

## Step 1 — See packets ✅ (code written)
Print a numbered summary of every packet until Ctrl+C, then show how many were captured.

**Done when:** I run `py sniffer.py` as Administrator, open a website, and see lines scroll by.

## Step 2 — Only show what I care about (optional)
Add `filter="tcp"` (or `"udp"`, `"icmp"`) to `sniff()` to show just one kind of packet.

**Done when:** I can switch between TCP-only and UDP-only by changing one word.

## Step 3 — Save to a file (optional)
Also write each summary line to `packets.txt` so I can read it after the program stops.

**Done when:** `packets.txt` has the same lines that were printed.

## Things I might trip on
- **"No libpcap provider available"** → Npcap isn't installed, or the terminal isn't Administrator.
- **Nothing prints** → scapy is listening on the wrong network adapter. List them with
  `py -c "from scapy.all import show_interfaces; show_interfaces()"`, then pass `iface="Wi-Fi"`
  (or whatever yours is called) to `sniff()`.
