import socket

s = socket.socket()
s.connect(("127.0.0.1", 42042))

while True:
    msg = input("client> ")
    s.send(msg.encode())
