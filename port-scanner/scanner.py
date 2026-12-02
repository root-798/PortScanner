import socket

HOST = "127.0.0.1"
PORT = 8000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(2.0)
result = client.connect_ex((HOST, PORT))
client.close()

if result == 0:
   print(f"Port {PORT} on {HOST} is OPEN")
else:
   print(f"Port {PORT} on {HOST} is closed (code {result})")
   