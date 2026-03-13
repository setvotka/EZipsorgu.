import geo
import whois_lookup
import domain_to_ip
import risk_score
import port_scan
import network_scan
import logo

def menu():
    while True:

        logo.logo()

        print("""
1 - IP Geolocation
2 - Whois Lookup
3 - Domain -> IP
4 - Port Scanner
5 - Network Scanner
6 - Risk Score
0 - Exit
""")

        choice = input("Select: ")

        if choice == "1":
            geo.lookup()
        elif choice == "2":
            whois_lookup.lookup()
        elif choice == "3":
            domain_to_ip.lookup()
        elif choice == "4":
            port_scan.scan()
        elif choice == "5":
            network_scan.scan()
        elif choice == "6":
            risk_score.calculate()
        elif choice == "0":
            break

menu()