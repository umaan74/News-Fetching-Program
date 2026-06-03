import requests

query=input("Enter which type of news you want!:-\n")
api="438d9533aff54528984a3060713e0c3a"

url=f"https://newsapi.org/v2/everything?q={query}&apiKey={api}"

# print(url)
r=requests.get(url)
data=r.json()
# print(data.keys())
articles=data["articles"]

for index,article in enumerate(articles):
    print(index+1,article["title"],article["url"])
    print("\n__________________________\n")