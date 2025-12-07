import argparse, socket, sys, threading

s = socket.socket()
s.bind(("0.0.0.0", 42042))
s.listen(1)
conn, addr = s.accept()
data = conn.recv(1024)
print(data.decode())
conn.close()
s.close()
