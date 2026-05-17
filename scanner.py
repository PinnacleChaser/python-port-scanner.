#!/usr/bin/env python3
import socket
import sys

TARGET = "127.0.0.1"
PORTS_TO_SCAN = [21, 22, 80, 443]

print(f"\n[+] Starting Recon Scan on target: {TARGET}")
print("-" * 60)

try:
    for port in PORTS_TO_SCAN:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2.0)  # Giving it slightly more time to respond with data
        
        result = s.connect_ex((TARGET, port))
        
        if result == 0:
            print(f"[!] Port {port}: OPEN")
            
            # --- BANNER GRABBING LAYER ---
            try:
                # Some services talk first (like SSH). We try to read their greeting.
                banner = s.recv(1024).decode().strip()
                if banner:
                    print(f"    --> Service Banner: {banner}")
                else:
                    # Web servers (Port 80) usually wait for you to speak first.
                    # We send a standard HTTP HEAD request to poke it.
                    s.send(b"HEAD / HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n")
                    banner = s.recv(1024).decode().strip()
                    if banner:
                        # Grab just the first line of the server response
                        first_line = banner.split('\n')[0]
                        print(f"    --> Service Response: {first_line}")
            except socket.timeout:
                print("    --> Service Banner: [No response / Timed out]")
            except Exception:
                print("    --> Service Banner: [Undetectable]")
            # ------------------------------
            
        else:
            print(f"[-] Port {port}: Closed")
            
        s.close()

except KeyboardInterrupt:
    print("\n[-] Exiting script.")
    sys.exit()

print("-" * 60)
print("[+] Scan complete.\n")
