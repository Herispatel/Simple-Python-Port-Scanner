import socket

def scan_port(ip, port):
    try:
        # Create a socket object
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5) # Fast scanning
        result = sock.connect_ex((ip, port))
        if result == 0:
            print(f"Port {port}: Open")
        sock.close()
    except:
        pass

target = input("Enter target IP (e.g., 127.0.0.1): ")
print(f"Scanning {target}...")

# Scan common ports
for port in [21, 22, 80, 443, 8080]:
    scan_port(target, port)

print("Scan complete.")
