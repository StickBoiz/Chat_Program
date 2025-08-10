# ChatBased

A simple terminal-based chat application using Python sockets and threading. Includes a server and client for real-time messaging, direct messages, and chat logging.

## Features
- Multi-user chat room
- Direct messaging (`/dm <user> <message>`)
- List online users (`/who`)
- Chat log saved to `chat_log.txt`
- Graceful join/leave notifications

## Files
- `server.py`: Chat server. Accepts multiple clients, manages nicknames, broadcasts messages, handles commands, and logs chat.
- `client.py`: Chat client. Connects to server, sends/receives messages, supports commands.
- `chat_log.txt`: Stores chat history (created automatically).
- `README.md`: Project documentation.

## How to Run

### 1. Start the Server
Run on the host machine:
```bash
python server.py
```

### 2. Start the Client
Run on any machine (must be able to reach server IP):
```bash
python client.py
```
- Enter the server IP when prompted (e.g., `192.168.1.100`).
- Choose a nickname.

### 3. Chat Commands
- `/who` — List online users
- `/dm <user> <message>` — Send direct message
- `/exit` — Leave chat

## Requirements
- Python 3.x
- No external dependencies

## Notes
- All messages are logged in `chat_log.txt` on the server.
- Server must be started before clients connect.
- For local testing, use `127.0.0.1` as server IP.
