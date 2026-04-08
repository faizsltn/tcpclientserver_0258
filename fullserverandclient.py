import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

# ================= SERVER =================
def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT}....")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break

                message = data.decode()
                print(f"[SERVER] Diterima: {message}")

                if message.lower() == "exit":
                    print("[SERVER] Client keluar")
                    break

                conn.sendall(b"Pesan Diterima dari server!")

# ================= CLIENT =================
def run_client():
    time.sleep(1)  # kasih waktu server hidup dulu
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        while True:
            msg = input("Ketik pesan: ")
            s.sendall(msg.encode())

            if msg.lower() == "exit":
                print("[CLIENT] Keluar...")
                break

            data = s.recv(1024)
            print(f"[CLIENT] Diterima: {data.decode()}")

# ================= MAIN =================
if __name__ == "__main__":
    threading.Thread(target=run_server).start()
    threading.Thread(target=run_client).start()