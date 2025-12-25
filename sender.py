import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.sendto(b"Hello from sender", ("127.0.0.1", 9999))
print("Packet sent")
