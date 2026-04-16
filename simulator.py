import requests
import random
import threading

URL = "http://127.0.0.1:8000/data"

def send(device_id):
    payload = {
        "device_id": device_id,
        "energy": random.uniform(0, 100)
    }
    requests.post(URL, params=payload)
    print("sent:", device_id)

threads = []

for i in range(20):
    t = threading.Thread(target=send, args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("Done sending data")