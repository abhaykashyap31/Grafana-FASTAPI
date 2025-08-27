import requests
import time

url = "http://localhost:8000/hello"

for i in range(100):
    r = requests.get(url)
    print(i, r.json())
    time.sleep(0.05)  # 50ms delay
