import socket
from datetime import datetime

# Read config
config = {}
with open("config.txt") as f:
    for line in f:
        key, value = line.strip().split("=")
        config[key] = value

SERVER_IP = config["SERVER_IP"]
SERVER_PORT = int(config["SERVER_PORT"])
CLIENT_PORT = int(config["CLIENT_PORT"])

# Socket setup
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.bind((SERVER_IP, CLIENT_PORT))

print("Client started...\n")

def get_time():
    return datetime.now().strftime("%H:%M:%S:%f")[:-3]

while True:
    data, addr = client.recvfrom(1024)
    message = data.decode()

    print(f"Received: {message}")

    parts = message.split()

    if parts[0] == "R":
        seq = parts[1]
        ack = f"ACK R {seq} {get_time()}"
        client.sendto(ack.encode(), addr)

    elif parts[0] == "E":
        seq = parts[1]
        ack = f"ACK E {seq} {get_time()}"
        client.sendto(ack.encode(), addr)

        # Final ACK receive
        data, addr = client.recvfrom(1024)
        print(f"Final ACK: {data.decode()}")
        break

client.close()
print("Client exiting...")