import socket

# Base custom DNS server for LosSantos-RePort (Real PS3 & Android crossplay)
DNS_IP = "0.0.0.0"
DNS_PORT = 53

def start_dns():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((DNS_IP, DNS_PORT))
    print(f"[LosSantos-RePort] Custom DNS listening on {DNS_IP}:{DNS_PORT}...")
    while True:
        data, addr = sock.recvfrom(512)
        print(f"Incoming query from {addr[0]}:{addr[1]}")

if __name__ == "__main__":
    start_dns()
    
