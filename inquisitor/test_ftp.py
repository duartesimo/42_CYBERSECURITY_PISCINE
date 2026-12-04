#!/usr/bin/env python3
"""End-to-end FTP transfer through the Inquisitor Docker lab."""

import re
import subprocess
import sys
import time
import uuid
from pathlib import Path


HERE = Path(__file__).parent


def compose(*args):
    result = subprocess.run(
        ["docker", "compose", *args], cwd=HERE,
        text=True, capture_output=True, check=True,
    )
    return result.stdout.strip()


def inside(service, *command):
    return compose("exec", "-T", service, *command)


def address(service):
    ip = inside(service, "ip", "-4", "-o", "addr", "show", "eth0").split()[3].split("/")[0]
    mac = inside(service, "cat", "/sys/class/net/eth0/address").lower()
    return ip, mac


def neighbor_mac(service, ip):
    entry = inside(service, "ip", "neigh", "show", ip, "dev", "eth0")
    match = re.search(r"\blladdr ([0-9a-f:]+)", entry, re.IGNORECASE)
    return match.group(1).lower() if match else None


def wait_for_neighbors(client_ip, server_ip, client_expected, server_expected):
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline:
        client_seen = neighbor_mac("client", server_ip)
        server_seen = neighbor_mac("server", client_ip)
        if client_seen == client_expected and server_seen == server_expected:
            return
        time.sleep(0.5)
    raise AssertionError(
        f"ARP tables: client sees {client_seen}, server sees {server_seen}; "
        f"expected {client_expected} and {server_expected}"
    )


def start_inquisitor(args):
    suffix = uuid.uuid4().hex
    pid_file = f"/tmp/inquisitor-ftp-{suffix}.pid"
    log_file = f"/tmp/inquisitor-ftp-{suffix}.log"
    runner = (
        "import pathlib, signal, subprocess, sys\n"
        "signal.signal(signal.SIGINT, signal.default_int_handler)\n"
        "log = open(sys.argv[2], 'w')\n"
        "process = subprocess.Popen(['/app/inquisitor', *sys.argv[3:]], "
        "stdout=log, stderr=subprocess.STDOUT)\n"
        "pathlib.Path(sys.argv[1]).write_text(str(process.pid))\n"
        "process.wait()\n"
    )
    compose("exec", "-T", "-d", "inquisitor", "python", "-c", runner,
            pid_file, log_file, *args)
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        result = subprocess.run(
            ["docker", "compose", "exec", "-T", "inquisitor", "cat", pid_file],
            cwd=HERE, capture_output=True, text=True,
        )
        if result.returncode == 0:
            return pid_file, log_file
        time.sleep(0.2)
    raise RuntimeError("Inquisitor did not start")


def stop_inquisitor(pid_file):
    inside(
        "inquisitor", "python", "-c",
        "import os, signal, sys; os.kill(int(open(sys.argv[1]).read()), signal.SIGINT)",
        pid_file,
    )


def wait_for_log(log_file, expected):
    deadline = time.monotonic() + 6
    while time.monotonic() < deadline:
        log = inside("inquisitor", "cat", log_file)
        if expected in log:
            return
        time.sleep(0.2)
    raise AssertionError(f"Missing {expected!r} in Inquisitor output:\n{log}")


def download(server_ip, filename):
    client = (
        "import ftplib, io, sys\n"
        "ftp = ftplib.FTP(timeout=10)\n"
        "ftp.connect(sys.argv[1], 21)\n"
        "ftp.login('student', 'password')\n"
        "data = io.BytesIO()\n"
        "ftp.retrbinary('RETR ' + sys.argv[2], data.write)\n"
        "ftp.quit()\n"
        "assert data.getvalue() == b'Inquisitor FTP end-to-end test\\n'\n"
        "print('FTP download and content: OK')\n"
    )
    return inside("client", "python", "-c", client, server_ip, filename)


def main():
    print("Preparing Docker lab...", flush=True)
    compose("up", "-d", "--build")
    compose("restart", "client", "server", "inquisitor")
    if inside("inquisitor", "cat", "/proc/sys/net/ipv4/ip_forward") != "1":
        raise AssertionError("IPv4 forwarding is disabled in Inquisitor")

    client_ip, client_mac = address("client")
    server_ip, server_mac = address("server")
    _, attacker_mac = address("inquisitor")
    filename = f"inquisitor-test-{uuid.uuid4().hex}.txt"
    fixture = (
        "from pathlib import Path; import sys; "
        "folder = Path('/tmp/ftp'); folder.mkdir(exist_ok=True); "
        "(folder / sys.argv[1]).write_bytes(b'Inquisitor FTP end-to-end test\\n')"
    )
    inside("server", "python", "-c", fixture, filename)

    inside("client", "ping", "-c", "1", "-W", "2", server_ip)
    inside("server", "ping", "-c", "1", "-W", "2", client_ip)
    wait_for_neighbors(client_ip, server_ip, server_mac, client_mac)
    print("Normal ARP tables: OK", flush=True)
    time.sleep(2)

    pid_file, log_file = start_inquisitor(
        (client_ip, client_mac, server_ip, server_mac)
    )
    try:
        wait_for_neighbors(client_ip, server_ip, attacker_mac, attacker_mac)
        print("Both poisoned ARP tables: OK", flush=True)
        for _ in range(3):
            print(download(server_ip, filename), flush=True)
            try:
                wait_for_log(log_file, f"FTP file detected: {filename}")
                break
            except AssertionError:
                continue
        else:
            raise AssertionError("FTP transfer succeeded, but Inquisitor missed its filename")
        print("Filename displayed: OK", flush=True)
    finally:
        stop_inquisitor(pid_file)

    wait_for_log(log_file, "ARP restoration packets sent.")
    wait_for_neighbors(client_ip, server_ip, server_mac, client_mac)
    print("Both restored ARP tables: OK", flush=True)
    print("End-to-end FTP test passed")


if __name__ == "__main__":
    try:
        main()
    except (subprocess.CalledProcessError, AssertionError, RuntimeError) as error:
        print(f"Test failed: {error}", file=sys.stderr)
        if isinstance(error, subprocess.CalledProcessError):
            print(error.stderr, file=sys.stderr)
        sys.exit(1)
