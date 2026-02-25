import socket

HOST = '127.0.0.1'
PORT = 4000
FILE_PATH = 'test.txt'

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"Сервер запущен на {HOST}:{PORT}. Ожидание клиентов...")

try:
    while True:
        client_socket, addr = server_socket.accept()
        print(f"[+] Подключился клиент: {addr}")

        try:
            with open(FILE_PATH, 'rb') as f:
                data = f.read()
            client_socket.sendall(data)
            print(f"[+] Файл '{FILE_PATH}' отправлен клиенту {addr}")
        except FileNotFoundError:
            client_socket.sendall(b"ERROR")
        finally:
            client_socket.close()

except KeyboardInterrupt:
    print("\n[СТОП] Сервер выключается...")
finally:
    server_socket.close()