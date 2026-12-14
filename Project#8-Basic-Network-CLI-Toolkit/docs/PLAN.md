# Basic Network CLI Toolkit — Plan

Small steps. Finish one and check it works before starting the next.

## Done
- ✅ **Menu** – `while True` + `match`/`case`, `0` quits with `break`
- ✅ **Tool 1: Packet sniffer** – prints every packet until Ctrl+C, then the total
- ✅ **Tool 2: Port scanner** – checks a short list of well-known ports and says which are open

## Ideas for next tools (pick any)
- **Ping a host** – check whether a computer is online
- **Look up a website's IP** – `socket.gethostbyname("example.com")`
- **Show my IP address** – the IP address of this computer
- **Sniffer filter** – add `filter="tcp"` (or `"udp"`, `"icmp"`) to `sniff()` to show only one kind of packet

**Adding a tool:** write a `start_...()` function in its own file, import it in `Main.py`,
then add a `print("3. ...")` line and a `case "3":` that calls it.

## Things I might trip on
- **"No libpcap provider available"** → Npcap isn't installed, or the terminal isn't Administrator.
- **Sniffer prints nothing** → scapy is listening on the wrong network adapter. List them with
  `py -c "from scapy.all import show_interfaces; show_interfaces()"`, then pass `iface="Wi-Fi"`
  (or whatever yours is called) to `sniff()`.
- **Port scan is slow** → ports blocked by a firewall wait the full 0.5 s timeout. Scan small ranges.
