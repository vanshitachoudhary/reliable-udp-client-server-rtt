# 🚀 Reliable UDP Client-Server System

## 📌 Overview
This project implements a UDP-based Client-Server system with an application-layer ACK mechanism to ensure reliable communication.

## 🛠 Features
- UDP Socket Programming
- Application-layer ACK mechanism
- Sequence Number Handling
- Timestamping (milliseconds)
- Round Trip Time (RTT) Calculation
- 3-way handshake termination
- Configuration file support
- Logging of communication

## 📁 Project Structure
client_server_project/
│── server.py
│── client.py
│── config.txt
│── log.txt
│── README.md

## ⚙️ Configuration
Edit `config.txt`:

SERVER_IP=127.0.0.1  
SERVER_PORT=9999  
CLIENT_PORT=9998  
INTERVAL=3  

## ▶️ How to Run

### Step 1: Start Client
python client.py

### Step 2: Start Server
python server.py

## 🔁 Communication Flow
1. Server sends: R seqno timestamp  
2. Client replies: ACK R seqno timestamp  
3. Server calculates RTT  
4. Exit uses 3-way handshake  

## 📊 Sample Output
Sent     : R 00001 18:08:32:368  
Received : ACK R 00001 18:08:32:370  
RTT      : 0.723 ms  

## 📈 Logs
All communication is stored in `log.txt`.

## 💼 Resume Description
Reliable UDP Client-Server System with RTT Analysis  
- Implemented UDP-based communication  
- Designed ACK mechanism for reliability  
- Calculated RTT for performance analysis  
- Used configuration file for dynamic setup  

## 👩‍💻 Author
Vanshita Choudhary