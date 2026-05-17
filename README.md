# Custom Python TCP Port Scanner & Recon Tool

A lightweight, native Python 3 command-line security tool designed to conduct localized network reconnaissance. This tool demonstrates core networking principles by mapping open ports and performing basic banner grabbing to identify running services.

## Features
- **TCP Connect Scanning:** Utilizes full TCP three-way handshakes via the native `socket` library to accurately determine port status.
- **Service Banner Grabbing:** Intercepts raw application layer responses (such as SSH version strings) to identify the specific software, version, and operating system running on open ports.
- **Error Handling:** Features graceful exits for user interruptions (`Ctrl+C`) and network socket anomalies.

## Technical Details & Architecture
The scanner operates by attempting an explicit socket connection across targeted TCP ports. If a port is open, the handshake is completed, registering a success state. It then immediately attempts to read the initial socket buffer to extract banner signatures.

## Usage
> ⚠️ **Disclaimer:** This tool is built strictly for authorized educational and local testing purposes. Always ensure you have explicit permission before scanning any target network infrastructure.

1. Ensure the script is executable:
   ```bash
   chmod +x scanner.py
