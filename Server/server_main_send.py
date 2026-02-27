import socket
import os

HOST = '127.0.0.1'
PORT = 4000
FILENAME = "image_small.png"
MAX_SIZE = 1 * 1024 * 1024

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Сервер готов к передаче файла {FILENAME}...")

try:
    while True:
        client_socket, addr = server_socket.accept()
        print(f"[+] Подключен: {addr}")

        if os.path.exists(FILENAME):
            filesize = os.path.getsize(FILENAME)
            
            if filesize <= MAX_SIZE:
                with open(FILENAME, 'rb') as f:
                    data = f.read()
                    client_socket.sendall(data)
                print(f"[+] Отправлено {filesize} байт.")
            else:
                print(f"[!] Ошибка: Файл слишком большой ({filesize} байт)!")
        else:
            print(f"[!] Файл {FILENAME} не найден.")
            
        client_socket.close()
except KeyboardInterrupt:
    print("\n[СТОП] Сервер выключен.")
finally:
    server_socket.close()