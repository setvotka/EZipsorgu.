import random

def calculate():
    ip = input("IP: ")

    score = random.randint(1,100)

    print("Risk Score:", score)

    if score > 70:
        print("High risk IP")
    elif score > 40:
        print("Medium risk")
    else:
        print("Low risk")