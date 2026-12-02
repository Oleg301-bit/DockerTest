# app.py
import fcntl
import os
import socket
import struct
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import psycopg
import pymysql


def get_ipv4s():
    ips = []
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        for _, ifname in socket.if_nameindex():
            if ifname == "lo":
                continue
            try:
                ip = socket.inet_ntoa(
                    fcntl.ioctl(
                        s.fileno(),
                        0x8915,
                        struct.pack("256s", ifname[:15].encode()),
                    )[20:24]
                )
                ips.append(f"{ifname}: {ip}")
            except OSError:
                pass
    return ips


def query_db():
    drv = os.environ["DB_DRIVER"]
    host = os.environ["DB_HOST"]
    port = int(os.environ["DB_PORT"])
    db = os.environ["DB_NAME"]
    user = os.environ["DB_USER"]
    pwd = os.environ["DB_PASSWORD"]
    sql = "SELECT id, full_name, group_code FROM student_record"

    if drv == "mysql":
        conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=pwd,
            database=db,
            charset="utf8mb4",
            connect_timeout=4,
            read_timeout=4,
            write_timeout=4,
        )
        try:
            with conn.cursor() as cur:
                cur.execute(sql)
                return cur.fetchall()
        finally:
            conn.close()

    if drv == "postgres":
        conn = psycopg.connect(
            host=host,
            port=port,
            dbname=db,
            user=user,
            password=pwd,
            connect_timeout=4,
            options="-c statement_timeout=4000",
        )
        try:
            with conn.cursor() as cur:
                cur.execute(sql)
                return cur.fetchall()
        finally:
            conn.close()

    raise ValueError(f"Unsupported DB_DRIVER: {drv}")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        t0 = time.monotonic()
        hostname = socket.gethostname()
        ips = ", ".join(get_ipv4s()) or "none"
        drv = os.getenv("DB_DRIVER", "")
        host = os.getenv("DB_HOST", "")
        port = os.getenv("DB_PORT", "")

        try:
            rows = query_db()
            elapsed = time.monotonic() - t0
            items = "".join(
                f"<li>{r[0]} | {r[1]} | {r[2]}</li>" for r in rows
            )
            db_block = (
                f"<p><b>Записи:</b></p><ul>{items}</ul>"
                f"<p>Час відповіді: {elapsed:.2f} с</p>"
            )
        except Exception as exc:
            elapsed = time.monotonic() - t0
            db_block = (
                f"<p style='color:red'><b>Помилка підключення ({elapsed:.2f} с):</b> "
                f"{exc}</p>"
            )

        html = f"""<!doctype html>
<meta charset="utf-8">
<h2>Лабораторна 5 — Maslakov Oleg 6.F2.25-pi-c2 </h2>
<p><b>Hostname:</b> {hostname}</p>
<p><b>IPv4:</b> {ips}</p>
<p><b>СКБД та адреса:</b> {drv} @ {host}:{port}</p>
{db_block}""".encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html)))
        self.end_headers()
        self.wfile.write(html)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
