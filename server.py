import socket
import time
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
INTERVAL = int(config["INTERVAL"])

# Socket setup
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((SERVER_IP, SERVER_PORT))

client_addr = (SERVER_IP, CLIENT_PORT)

seq = 1
rtt_list = []

print("Server started...\n")

def get_time():
    return datetime.now().strftime("%H:%M:%S:%f")[:-3]

try:
    while True:
        # Send request every INTERVAL seconds
        timestamp = get_time()
        message = f"R {seq:05d} {timestamp}"
        send_time = time.time()

        server.sendto(message.encode(), client_addr)
        print(f"Sent     : {message}")

        # Receive ACK
        data, addr = server.recvfrom(1024)
        recv_time = time.time()

        reply = data.decode()
        print(f"Received : {reply}")

        # RTT
        rtt = round((recv_time - send_time) * 1000, 3)
        rtt_list.append(rtt)
        print(f"RTT      : {rtt} ms\n")

        seq += 1

        # Non-blocking exit check
        if input("Press Enter to continue or type E to exit: ").lower() == "e":
            timestamp = get_time()
            exit_msg = f"E {seq:05d} {timestamp}"
            server.sendto(exit_msg.encode(), client_addr)

            data, addr = server.recvfrom(1024)
            print(f"Received : {data.decode()}")

            # Final ACK
            final_ack = f"ACK {seq:05d} {get_time()}"
            server.sendto(final_ack.encode(), client_addr)

            break

        time.sleep(INTERVAL)

except KeyboardInterrupt:
    print("\nInterrupted!")

# Stats
if rtt_list:
    print("\nAll RTT values:", rtt_list)
    print("Average RTT:", round(sum(rtt_list)/len(rtt_list), 3), "ms")

server.close()
print("Server exiting...")