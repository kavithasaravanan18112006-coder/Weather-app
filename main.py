import requests

city = input("Enter city name: ")

response = requests.get(f"https://wttr.in/{city}?format=3")

print(response.text)