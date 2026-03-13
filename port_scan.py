import socket

def scan():
    target = input("Target IP: ")

    print("Scanning...")

    for port in range(1,1001):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)

        result = s.connect_ex((target, port))

        if result == 0:
            print("OPEN:", port)

        s.close()