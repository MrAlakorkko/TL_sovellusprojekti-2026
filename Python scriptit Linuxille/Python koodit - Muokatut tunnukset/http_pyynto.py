import requests
import csv
import os


HOST="muokattu_http linkki"

try:
    data = requests.get(HOST,timeout = 5)
    print(data.status_code)
    print(data.text)
    print("Onnistui!")
except requests.exceptions.Timeout:
    print("Palvelin ei vastannut timeout ajassa")
except requests.exceptions.ConnectionError:
    print("Connectionerror, ei saatu yhteyttä")
except requests.exceptions.HTTPError as error1:
    print("HTTP-errori, ",error1)
except requests.exceptions.RequestException as error2:
    print("Virhe, ",error2)

with open("http-mittaukset.csv","w",newline="") as tiedosto:
    tiedosto.write(data.text)

print("csv tiedot laitettu")