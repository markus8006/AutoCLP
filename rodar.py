import subprocess
import time

# Inicia o coletor
subprocess.Popen(["python", "coletor.py"])


time.sleep(4)

subprocess.Popen(["python", "consumidor.py"])
