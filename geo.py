import requests

def lookup():
    ip = input("IP: ")

    url = f"http://ip-api.com/json/{ip}"
    r = requests.get(url)
    data = r.json()

    print("Country:", data["country"])
    print("City:", data["city"])
    print("ISP:", data["isp"])
    print("Lat:", data["lat"])
    print("Lon:", data["lon"])