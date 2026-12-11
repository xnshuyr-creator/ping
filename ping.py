import time
from datetime import datetime
from urllib.request import Request, urlopen

URL = 'https://host-whdy.onrender.com/'
INTERVAL = 30

print('XNS AUTO PINGER', flush=True)
print(f'Target: {URL} | Interval: {INTERVAL}s', flush=True)
try:
    while True:
        start = time.monotonic()
        stamp = datetime.now().strftime('%H:%M:%S')
        try:
            req = Request(URL, headers={'User-Agent': 'XNS-Health-Monitor/1.0'})
            with urlopen(req, timeout=15) as response:
                print(f'[{stamp}] ONLINE | HTTP {response.status} | {time.monotonic()-start:.2f}s', flush=True)
        except Exception as exc:
            print(f'[{stamp}] ERROR | {exc} | Retrying automatically', flush=True)
        time.sleep(max(0, INTERVAL - (time.monotonic()-start)))
except KeyboardInterrupt:
    print('\nPinger stopped.')
