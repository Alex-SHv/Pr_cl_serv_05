import socket

HOST = '127.0.0.1'
PORT = 4000
SAVE_PATH = 'received_result.png'

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect((HOST, PORT))
    print("[*] Соединение установлено. Начинаю загрузку...")

    with open(SAVE_PATH, 'wb') as f:
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            f.write(chunk)

    print(f"[+] Готово! Файл сохранен как: {SAVE_PATH}")

except Exception as e:
    print(f"[!] Ошибка: {e}")
finally:
    client_socket.close()