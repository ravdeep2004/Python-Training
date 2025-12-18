url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Python Requests",
    "body": "Learning APIs",
    "userId": 1
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.json())
