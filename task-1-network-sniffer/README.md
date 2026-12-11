# Task 1 — Basic Network Sniffer

A Python + Scapy command-line sniffer that reports timestamps, source/destination IPs, protocol, ports, packet size, and an optional short payload preview.

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
```

Packet capture usually requires administrator/root privileges and a supported capture driver (Npcap on Windows).

## Run

List interfaces:

```bash
python sniffer.py --list
```

Capture up to 30 packets on a permitted interface:

```bash
sudo python sniffer.py --interface eth0 --count 30
```

On Windows, run the terminal as Administrator and use an interface name shown by `--list`.

Optional payload preview (disabled by default):

```bash
sudo python sniffer.py --interface eth0 --count 10 --show-payload
```

Write a packet summary to a CSV file:

```bash
sudo python sniffer.py --interface eth0 --count 50 --csv packets.csv
```

## Safety and privacy

Capture only your own lab traffic or traffic covered by explicit authorization. Payloads can contain passwords, tokens, messages, or personal data. Keep payload display off unless required for a controlled test, and never publish PCAPs or sensitive captures.
