import threading
import time
import requests

URL_TARGET = "http://127.0.0.1:8000/register"
JUMLAH_REQUEST = 20  

def kirim_beban_simultan(id_user):
    payload = {
        'name': f'Serum Regresi Non-FX {id_user}',
        'batch_code': f'BATCH-LOAD-{id_user}-{int(time.time())}'
    }
    try:
        waktu_mulai = time.time()
        respons = requests.post(URL_TARGET, data=payload, timeout=5)
        durasi = (time.time() - waktu_mulai) * 1000
        print(f"[TEST USER {id_user}] HTTP Status: {respons.status_code} | Latency: {durasi:.2f} ms")
    except Exception as e:
        print(f"[TEST USER {id_user}] CONNECTION FAILED -> Server Locked: {e}")

threads = []
print("==================================================================")
print("   EXECUTION: NON-FUNCTIONAL LOAD TESTING ON SQLITE ARCHITECTURE  ")
print("==================================================================")

for i in range(JUMLAH_REQUEST):
    t = threading.Thread(target=kirim_beban_simultan, args=(i,))
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()

print("==================================================================")
print("   LOAD TESTING COMPLETED - ANALYZING METRICS...                 ")
print("==================================================================")