import requests
import threading
import time
import random
import json
from user_agents import get_random_ua

def load_proxies():
    with open("proxies.txt", "r") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]

def worker(proxy):
    headers = {"User-Agent": get_random_ua()}
    session = requests.Session()
    session.proxies = {"http": proxy, "https": proxy}
    while True:
        try:
            # Simulasi koneksi (endpoint Grass diganti sesuai kebutuhan)
            resp = session.get("https://api.grass.io/heartbeat", headers=headers, timeout=15)
            print(f"[{proxy}] {resp.status_code}: {resp.text[:50]}")
        except Exception as e:
            print(f"[{proxy}] Error: {e}")
        time.sleep(random.randint(5, 15))

def main():
    proxies = load_proxies()
    threads = []
    for proxy in proxies:
        t = threading.Thread(target=worker, args=(proxy,))
        t.daemon = True
        t.start()
        threads.append(t)
    for t in threads:
        t.join()

if __name__ == "__main__":
    main()
