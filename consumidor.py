import socket
import portas
from concurrent.futures import ThreadPoolExecutor

HOST = "127.0.0.1"
PORT = 5000

ips_coletados = open("ips_coletados.txt", "a")

def escanear(ip):
    print(f"Iniciando escaneamento para {ip}")
    portas.escanear_portas(ip)
    print(f"Escaneamento finalizado para {ip}")

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
print("Conectado ao coletor!")

max_threads = 10

with ThreadPoolExecutor(max_workers=max_threads) as executor:
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            ips = data.decode().strip().split("\n")
            for ip in ips:
                if ip:
                    print(f"Recebido: {ip}")
                    ips_coletados.write(ip + "\n")
                    ips_coletados.flush()
                    executor.submit(escanear, ip)
    except KeyboardInterrupt:
        print("\nEncerrando...")
    finally:
        client_socket.close()
