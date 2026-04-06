import requests

url = "http://127.0.0.1:8000/recommend"

# Multiple test cases (simulate different users)
test_queries = [
    "woman wedding red traditional",
    "man formal blue western",
    "girl party black dress",
    "woman casual white western",
    "man ethnic traditional festival"
]

for i, query in enumerate(test_queries):
    response = requests.get(url, params={"query": query})
    
    print(f"\nUser {i+1} Query: {query}")
    print("Recommendation:", response.json()["recommendation"])