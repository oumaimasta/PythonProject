import requests
import urllib3
from bs4 import BeautifulSoup

# تعطيل تحذير SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://www.example.com"
response = requests.get(url, verify=False)

# it will show the HTTP status code
print(response)

#obtenir le code d'etat
print(response.status_code)

#afficher le contenu de la reponse
response = requests.get("https://www.example.com", verify=False)
print(response.content)

#l'envoi de donnee pour un site web
data = {"name": "oumaima", "message": "Hello!"}
url = "https://httpbin.org/post"
response = requests.post(url, json=data, verify=False)

#visualiser les données de réponse JSON
response_data = response.json()
print(response_data)

#vérification de code d'erreur à l'aide du code d'état
response = requests.get("https://httpbin.org/status/404", verify=False)
# if status code is not 200 (successful response), then show error message
if response.status_code != 200:
    print(f"HTTP Error: {response.status_code}")

#Definition un delai d'attente
url = "https://httpbin.org/delay/10"
try:
    response = requests.get(url, timeout=5, verify=False)
except requests.exceptions.Timeout as err:
    print(err)

#ajouter un en-têtes à une requête
auth_token = "XXXXXXXX"
headers = {
    "Authorization": f"Bearer {auth_token}"
}
url = "https://httpbin.org/headers"
response = requests.get(url, headers=headers, verify=False)
print(response.json())

# scraping
url = "https://www.example.com"
response = requests.get(url, verify=False)
soup = BeautifulSoup(response.content, "html.parser")
title = soup.title.text
content = soup.find("p").text
links = [a["href"] for a in soup.find_all("a")]

print(title, content, links)