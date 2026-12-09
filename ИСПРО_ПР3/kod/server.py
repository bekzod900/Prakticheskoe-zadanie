import socket, os, json, msgpack
import profile_pb2

HOST, PORT = "127.0.0.1", 9999
FORMAT_BY_BYTE = {b"J": "json", b"M": "msgpack", b"C": "cbor", b"P": "protobuf"}
EXT_MAP = {"json": "json", "msgpack": "msgpack", "cbor": "cbor", "protobuf": "pb"}

def recv_exact(conn, count):
    chunks = bytearray()
    while len(chunks) < count:
        chunk = conn.recv(count - len(chunks))
        if not chunk:
            raise ConnectionError("Соединение закрыто до получения всех данных")
        chunks.extend(chunk)
    return bytes(chunks)

def handle(data: bytes, fmt: str):
    if fmt == "json": return json.loads(data.decode("utf-8"))
    if fmt == "msgpack": return msgpack.unpackb(data, raw=False)
    if fmt == "cbor": return cbor2.loads(data)
    if fmt == "protobuf":
        p = profile_pb2.Profile(); p.ParseFromString(data)
        return {"id": p.id, "name": p.name, "courses": list(p.courses)}
    raise ValueError("Неизвестный формат")

def save_message(payload, fmt):
    os.makedirs("received", exist_ok=True)
    path = f"received/message_{fmt}.{EXT_MAP[fmt]}"
    with open(path, "wb") as f: f.write(payload)
    print(f"[СОХРАНЕНО] {path} ({len(payload)} байт)")

def print_message(payload, fmt):
    print(f"\n=== Получено {len(payload)} байт, формат: {fmt} ===")
    print("HEX:", payload.hex())
    try: print("TEXT:", payload.decode("utf-8"))
    except UnicodeDecodeError: print("TEXT: <не текст, бинарные данные>")
    print("DATA:", handle(payload, fmt))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT)); server.listen(1)
    print(f"Сервер слушает {HOST}:{PORT}...")
    conn, addr = server.accept()
    with conn:
        print("Подключился:", addr)
        fmt_byte = recv_exact(conn, 1)
        fmt = FORMAT_BY_BYTE[fmt_byte]
        length = int.from_bytes(recv_exact(conn, 4), "big")
        payload = recv_exact(conn, length)
        print_message(payload, fmt)
        save_message(payload, fmt)
