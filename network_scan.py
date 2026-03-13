import os

def scan():
    subnet = input("Subnet (192.168.1): ")

    for i in range(1,255):
        ip = f"{subnet}.{i}"
        response = os.system(f"ping -c 1 {ip} > /dev/null 2>&1")

        if response == 0:
            print("ACTIVE:", ip)