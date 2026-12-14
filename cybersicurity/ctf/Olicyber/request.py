import requests as re
import time 

URL_BASE = "http://web-11.challs.olicyber.it"

sessione = re.Session()     # avvio una sessione

data = {
    "username" :"admin",
    "password" : "admin"
}

response = sessione.post(f"{URL_BASE}/login", json=data)
dati_json = response.json()

csrf_token = dati_json["csrf"]
print(csrf_token)
print("----------------------------")

# test = sessione.get(f"{URL_BASE}/flag_piece", params={"index": 0, "csrf": csrf_token})      # faccio test per vedere parametri corretti per il token

# print("--------")
# print(test.text)

final_flag = ""

for i in range(4):
    dati = {
        "index": i,
        "csrf": csrf_token
    }
    flag = sessione.get(f"{URL_BASE}/flag_piece", params=dati)
    flag_json = flag.json()
    csrf_token = flag_json["csrf"]
    final_flag += flag_json["flag_piece"]

print(final_flag) 

