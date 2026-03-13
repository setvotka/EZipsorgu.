import socket

def lookup():
    domain = input("Domain: ")
    ip = socket.gethostbyname(domain)
    print("IP:", ip)