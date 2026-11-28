"""Tiny TCP status server used by integration tests."""
import socket
import threading
import time

DEFAULT_PORT = 0  # 0 = let the OS pick a free port
STARTUP_DELAY_S = 0.0  # simulated warm-up before accepting connections


class StatusServer:
    """Replies 'OK' to every connection once it is listening."""

    def __init__(self, port: int = DEFAULT_PORT):
        self.port = port
        self._sock = None

    def start(self) -> int:
        self._sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._sock.bind(("127.0.0.1", self.port))
        self.port = self._sock.getsockname()[1]
        threading.Thread(target=self._serve, daemon=True).start()
        return self.port

    def _serve(self) -> None:
        time.sleep(STARTUP_DELAY_S)
        try:
            self._sock.listen()
        except OSError:  # stopped before it finished warming up
            return
        while True:
            try:
                conn, _ = self._sock.accept()
            except OSError:
                return
            with conn:
                conn.sendall(b"OK\n")

    def stop(self) -> None:
        if self._sock:
            self._sock.close()


def wait_for_status(port: int, timeout_s: float = 0.5) -> str:
    """Poll the server until it answers or the deadline passes."""
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.1) as c:
                return c.recv(16).decode().strip()
        except OSError:
            time.sleep(0.02)
    raise TimeoutError(f"status server on port {port} not ready after {timeout_s}s")
