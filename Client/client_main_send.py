import socket

HOST = '127.0.0.1'
PORT = 4000
SAVE_PATH = 'test.txt'

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    sock.connect((HOST, PORT))
    print(f"[+] Подключён к серверу {HOST}:{PORT}")

    data = b''
    while True:
        chunk = sock.recv(1024)
        if not chunk:
            break
        data += chunk

    with open(SAVE_PATH, 'wb') as f:
        f.write(data)

    print(f"[+] Файл получен и сохранён как '{SAVE_PATH}'")
    print(f"[+] Содержимое: {data.decode('utf-8')}")

except Exception as e:
    print(f"[!] Ошибка: {e}")
finally:
    sock.close()