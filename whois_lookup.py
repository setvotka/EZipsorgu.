import subprocess

def lookup():
    ip = input("IP / Domain: ")
    subprocess.run(["whois", ip])