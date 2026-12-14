import requests

print("\n------ ES 1 ------")
url = "http://web-01.challs.olicyber.it"  
response = requests.get(url)
print(response.status_code)
print(response.text)

print("\n------ ES 2 ------")
url = "http://web-02.challs.olicyber.it/server-records"  # oppure "http://web-02.challs.olicyber.it/server-records?id=flag" senze le due righe successive pk il parametro è gia nell'url
params = {"id": "flag"}
response = requests.get(url, params=params)
print(response.status_code)
print(response.text)


print("\n------ ES 3 ------")
url = "http://web-03.challs.olicyber.it/flag"
header = {"X-Password": "admin"}
response = requests.get(url, headers=header)
print(response.status_code)
print(response.text)

print("\n------ ES 4 ------")
url = "http://web-04.challs.olicyber.it/users"
header = {"Accept": "application/xml"}
response = requests.get(url, headers=header)
print(response.status_code)
print(response.text)

print("\n------ ES 5 ------")
url = "http://web-08.challs.olicyber.it/login"
data = {
    "username": "admin",
    "password": "admin"
}
response = requests.post(url, data=data)         # A differenza delle GET (dove i dati sono visibili nell'URL), nelle POST il payload principale va inserito nel Body. In requests si usa data= o json= per gestirlo.
print(response.status_code)
print(response.text)

print("\n------ ES 5 ------")
url = "http://web-09.challs.olicyber.it/login"
data = {
    "username": "admin",
    "password": "admin"
}
response = requests.post(url, json=data)         
print(response.status_code)
print(response.text)