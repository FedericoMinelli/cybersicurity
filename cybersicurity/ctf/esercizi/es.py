import requests as re 

url = "http://web-03.challs.olicyber.it/flag"
header = {"X-Password": "admin"}

response = re.get(url, headers=header)

print(response.status_code)
print(response.text)