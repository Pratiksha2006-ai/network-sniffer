import socket

# UDP socket create
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("0.0.0.0", 9999))  # Listen on port 9999

print("UDP Sniffer started... Waiting for packets")

try:
    while True:
        packet, addr = s.recvfrom(65535)
        print(f"Packet received from {addr}: {packet.decode()}")

except KeyboardInterrupt:
    print("\nSniffer stopped")
