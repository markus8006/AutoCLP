import subprocess
import re
import json

dados = {}

def escanear_portas(ip):
    if ip not in dados:
        dados[ip] = {}
    print(f"Escaneando {ip} de 1 a 10000...")
    try:
        resultado = subprocess.check_output(
            ['nmap', '-p', '1-10000', ip],
            universal_newlines=True
        )

        # Procura por linhas com "open"
        portas_abertas = re.findall(r'(\d+)/tcp\s+open', resultado)

        if portas_abertas:
            print(f"Portas abertas encontradas em {ip}: {', '.join(portas_abertas)}")
            

           
            dados[ip] = [int(p) for p in portas_abertas]
            with open("dados.json", "w") as f:
                print(f"{ip}: Salvo no json")
                json.dump(dados, f, indent=4)  # indent=4 deixa o JSON legível (formatado)
        else:
            print(f"Nenhuma porta aberta encontrada em {ip}.")
    except subprocess.CalledProcessError as e:
        print("Erro ao executar o Nmap:", e)
