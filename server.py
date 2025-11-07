
import socket

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Your server's IP and port
SERVER_IP = "10.43.121.52"   # <--- Your server IP
PORT = 9999

# Connect to the server
try:
    client_socket.connect((SERVER_IP, PORT))
    print(f"Connected to chatbot server at {SERVER_IP}:{PORT} 🤖")
except Exception as e:
    print(f"Connection failed: {e}")
    exit()

# Chat loop
while True:
    message = input("ashok: ")
    client_socket.send(message.encode())

    if message.lower() == "bye":
        print("ashok ended the chat.")
        break

    reply = client_socket.recv(1024).decode()
    print("Bot:", reply)

client_socket.close()

import socket
import threading

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024).decode()
            if not data or data.lower() == "bye":
                print("Server ended chat.")
                break
            print(f"\nBot: {data}\nashok: ", end="")
        except:
            break

def send_messages(sock):
    while True:
        msg = input("ashok: ")
        sock.send(msg.encode())
        if msg.lower() == "bye":
            break

SERVER_IP = "10.43.121.52"  # your server IP
PORT = 9999

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))
print(f"Connected to chatbot server at {SERVER_IP}:{PORT} 🤖")

t1 = threading.Thread(target=receive_messages, args=(client_socket,))
t2 = threading.Thread(target=send_messages, args=(client_socket,))

t1.start()
t2.start()

t1.join()
t2.join()

client_socket.close()

import socket

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Your server's IP and port
SERVER_IP = "10.43.121.52"   # Your server IP
PORT = 9999

# Connect to the server
try:
    client_socket.connect((SERVER_IP, PORT))
    print(f"Connected to chatbot server at {SERVER_IP}:{PORT} 🤖")
    print("Type 'bye' to end the chat.\n")
except Exception as e:
    print(f"Connection failed: {e}")
    exit()

# Infinite chat loop
while True:
    # Get user input
    message = input("ashok: ")
    
    # Send message to server
    client_socket.send(message.encode())
    
    # Check if user wants to exit
    if message.lower() == "bye":
        print("ashok ended the chat.")
        break
    
    # Receive reply from server
    try:
        reply = client_socket.recv(1024).decode()
        if not reply:
            print("Server disconnected.")
            break
        print(f"Bot: {reply}\n")
    except:
        print("Connection lost.")
        break

client_socket.close()

import socket

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Your server's IP and port
SERVER_IP = "10.43.121.52"   # Your server IP
PORT = 9999

# Connect to the server
try:
    client_socket.connect((SERVER_IP, PORT))
    print(f"Connected to chatbot server at {SERVER_IP}:{PORT} 🤖")
    print("Chat started! You can message infinitely.\n")
except Exception as e:
    print(f"Connection failed: {e}")
    exit()

# Infinite chat loop - NEVER BREAKS
while True:
    # Get user input
    message = input("ashok: ")
    
    # Send message to server
    try:
        client_socket.send(message.encode())
    except:
        print("Failed to send. Reconnecting...")
        continue
    
    # Receive reply from server
    try:
        reply = client_socket.recv(1024).decode()
        if reply:
            print(f"Bot: {reply}\n")
        else:
            print("Waiting for server response...\n")
    except:
        print("Error receiving message. Continuing...\n")
        continue


