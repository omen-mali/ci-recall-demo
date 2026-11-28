from scanner.server import StatusServer, wait_for_status


def test_status_server_replies_ok():
    s = StatusServer()
    port = s.start()
    try:
        assert wait_for_status(port) == "OK"
    finally:
        s.stop()


def test_two_servers_run_side_by_side():
    a, b = StatusServer(), StatusServer()
    pa = a.start()
    pb = b.start()
    try:
        assert pa != pb
    finally:
        a.stop()
        b.stop()
