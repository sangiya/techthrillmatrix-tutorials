import socket
import ssl
import sys
import time


def visit(name, port, own_ca=None):
    times = [time.perf_counter()]

    # 1. DNS: the name becomes a number
    address = socket.gethostbyname(name)
    times.append(time.perf_counter())

    # 2. TCP: open a connection
    line = socket.create_connection((address, port), 5)
    times.append(time.perf_counter())

    # 3. TLS: check the certificate, and lock the line
    tls = ssl.create_default_context(cafile=own_ca)
    line = tls.wrap_socket(line, server_hostname=name)
    times.append(time.perf_counter())

    # 4. HTTP: ask for the page
    question = f"GET / HTTP/1.0\r\nHost: {name}\r\n\r\n"
    line.sendall(question.encode())
    answer = line.recv(4096).decode().splitlines()[0]
    times.append(time.perf_counter())
    return address, line.version(), answer, times


if __name__ == "__main__":
    if len(sys.argv) > 1:
        result = visit(sys.argv[1], 443)
    else:
        result = visit("localhost", 8443, "client.pem")
    address, version, answer, times = result
    print(address, version, answer)
    steps = ("DNS", "TCP", "TLS", "HTTP")
    for step, start, end in zip(steps, times, times[1:]):
        print(f"{step:<5}{(end - start) * 1000:6.1f} ms")
