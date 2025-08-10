import socket
import threading

host = input("Enter server IP (e.g. 192.168.1.100): ")
port = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

nickname = input("Choose your nickname: ")

stop_thread = False

# Receive messages from server
def receive():
    global stop_thread
    while True:
        try:
            msg = client.recv(1024).decode()
            if msg == 'NICKNAME':
                client.send(nickname.encode())
            else:
                print("\n" + msg + "\n> ", end="")
        except:
            print("❌ Connection closed.")
            client.close()
            stop_thread = True
            break

# Send messages to server
def write():
    global stop_thread
    while not stop_thread:
        try:
            message = input("> ")
            if message.strip() == '':
                continue
            client.send(message.encode())
            if message.lower() == "/exit":
                stop_thread = True
                client.close()
                break
        except:
            print("❌ Failed to send message.")
            client.close()
            break

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()