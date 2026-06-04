import requests
api = "5065b4d512bb4631a6dbbe9acd1e03ed"
query = input("📄 Enter the topic of news today : ")
url = f"https://newsapi.org/v2/everything?q={query}&from=2025-05-05&to=2025-05-05&sortBy=popularity&apiKey={api}"
print(url)
r = requests.get(url)
data = r.json()
# fetching news from 'data' dictionary

print(f"---------------------------------------------------------{query.title()}--------------------------------------------------------------")
print()
print()

# for news,i in enumerate(data["articles"],1): #  data["articles"] --> is a list of dictionary
#     print(f"📰 NEWS {news} 🔔")
#     print()

#     print(f"🧠 Title: {i['title']}")
#     print()

#     print(f"📝 Description: {i['description']}")
#     print()

#     print(f"🌐 Go to the page ✅👉 {i['url']}")
#     print()

#     print("💥" * 80)  # 100 is enough, 200 might be overkill
#     print()
