import socket
import threading
import datetime

host = '0.0.0.0'
port = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = {}

# Save messages to chat log
log_file = "chat_log.txt"
def log(message):
    timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(log_file, 'a') as f:
        f.write(f"{timestamp} {message}\n")

# Broadcast messages to everyone (except sender if needed)
def broadcast(message, sender_sock=None):
    log(message.decode())
    for client_sock in clients:
        if client_sock != sender_sock:
            try:
                client_sock.send(message)
            except:
                client_sock.close()

# Handle a single client

def handle(client_sock):
    nickname = clients[client_sock]
    welcome_msg = f"✅ {nickname} joined the chat!\n".encode()
    broadcast(welcome_msg, sender_sock=client_sock)
    print(welcome_msg.decode().strip())
    log(welcome_msg.decode().strip())

    try:
        while True:
            msg = client_sock.recv(1024)
            if not msg:
                break
            msg_decoded = msg.decode().strip()

            if msg_decoded.lower() == "/exit":
                break

            if msg_decoded.lower() == "/who":
                online = ", ".join(clients.values())
                client_sock.send(f"🟢 Online: {online}\n".encode())
                continue

            if msg_decoded.startswith("/dm "):
                parts = msg_decoded.split(' ', 2)
                if len(parts) < 3:
                    client_sock.send("⚠️ Usage: /dm <user> <message>\n".encode())
                    continue
                target_nick, dm_message = parts[1], parts[2]
                found = False
                for sock, nick in clients.items():
                    if nick == target_nick:
                        sock.send(f"📩 [DM from {nickname}]: {dm_message}\n".encode())
                        client_sock.send(f"✅ [DM to {target_nick}]: {dm_message}\n".encode())
                        log(f"[DM] {nickname} -> {target_nick}: {dm_message}")
                        found = True
                        break
                if not found:
                    client_sock.send(f"❌ User {target_nick} not found.\n".encode())
                continue

            broadcast(f"{nickname}: {msg_decoded}\n".encode(), sender_sock=client_sock)

    except:
        pass

    print(f"❌ {nickname} disconnected.")
    log(f"❌ {nickname} disconnected.")
    client_sock.close()
    del clients[client_sock]
    broadcast(f"❌ {nickname} left the chat.\n".encode())

# Accept clients
def receive():
    print("🚀 Server running. Waiting for clients...")
    while True:
        client_sock, addr = server.accept()
        print(f"🔌 Connection from {addr}")
        client_sock.send("NICKNAME".encode())
        nickname = client_sock.recv(1024).decode().strip()
        clients[client_sock] = nickname

        thread = threading.Thread(target=handle, args=(client_sock,))
        thread.start()

receive()