#!/usr/bin/env python3
"""Authorized-lab packet summary tool. Payload previews are opt-in."""
import argparse
import csv
from datetime import datetime, timezone

from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, DNS, Raw, get_if_list


def describe(packet, show_payload=False):
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    src = dst = "non-IP"
    if IP in packet:
        src, dst = packet[IP].src, packet[IP].dst
    elif IPv6 in packet:
        src, dst = packet[IPv6].src, packet[IPv6].dst

    proto, sport, dport = "OTHER", "", ""
    if TCP in packet:
        proto, sport, dport = "TCP", packet[TCP].sport, packet[TCP].dport
    elif UDP in packet:
        proto, sport, dport = "UDP", packet[UDP].sport, packet[UDP].dport
    elif ICMP in packet:
        proto = "ICMP"
    elif DNS in packet:
        proto = "DNS"

    payload = ""
    if show_payload and Raw in packet:
        payload = bytes(packet[Raw].load[:48]).hex()

    return {
        "timestamp_utc": timestamp,
        "source": src,
        "destination": dst,
        "protocol": proto,
        "source_port": sport,
        "destination_port": dport,
        "length_bytes": len(packet),
        "payload_preview_hex": payload,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-i", "--interface", help="Interface to capture on")
    parser.add_argument("-c", "--count", type=int, default=20, help="Maximum packets (default: 20)")
    parser.add_argument("--show-payload", action="store_true", help="Show first 48 payload bytes as hex")
    parser.add_argument("--csv", help="Optional CSV output path")
    parser.add_argument("--list", action="store_true", help="List available interfaces and exit")
    args = parser.parse_args()

    if args.list:
        for iface in get_if_list():
            print(iface)
        return
    if args.count < 1:
        parser.error("--count must be at least 1")

    rows = []
    def handle(packet):
        row = describe(packet, args.show_payload)
        rows.append(row)
        print(
            f"{row['timestamp_utc']}  {row['source']}:{row['source_port']} -> "
            f"{row['destination']}:{row['destination_port']}  "
            f"{row['protocol']}  {row['length_bytes']} bytes"
        )
        if row["payload_preview_hex"]:
            print(f"  payload[hex, first 48 bytes]: {row['payload_preview_hex']}")

    print("Starting capture. Press Ctrl+C to stop. Use only on an authorized network.")
    try:
        sniff(iface=args.interface, prn=handle, store=False, count=args.count)
    except PermissionError:
        parser.error("Permission denied: run with appropriate capture privileges.")
    except KeyboardInterrupt:
        print("\nCapture stopped.")

    if args.csv and rows:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        print(f"Saved {len(rows)} summaries to {args.csv}")


if __name__ == "__main__":
    main()
