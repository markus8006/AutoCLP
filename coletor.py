import socket
from scapy.all import sniff, IP

HOST = "127.0.0.1"
PORT = 5000

ips_coletados = set()
ips_enviados = open("ips_enviados.txt", "a")

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Aguardando conexão na porta {PORT}...")
conn, addr = server_socket.accept()
print(f"Consumidor conectado: {addr}")

def analisar_pacote(pacote):
    if IP in pacote:
        ip_src = pacote[IP].src
        if ip_src not in ips_coletados:
            ips_enviados.write(ip_src + "\n")
            ips_enviados.flush()
            ips_coletados.add(ip_src)
            try:
                conn.sendall((ip_src + "\n").encode())
                print(f"Enviado: {ip_src}")
            except:
                print("Consumidor desconectado")
                conn.close()
                exit()

print("Coletando IPs (sem repetição)...")
sniff(prn=analisar_pacote, store=False)
