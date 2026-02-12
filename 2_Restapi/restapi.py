import requests

def get_posts():
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    print(response.url)
    print(response.status_code)
    print(response.headers)
    # print(response.text)
    print(response.json())
    posts = response.json()

    for post in posts:
        print(post["title"])
        print(post["body"])
        print(post["userId"])
        print(post["id"])
        print(post["title"])
        print(post["body"])
        print(post["userId"])
        print(post["id"])

get_posts()

def create_post():
    response = requests.post("https://jsonplaceholder.typicode.com/posts", json={"title": "Test Post", "body": "This is a test post"}, headers={"Content-Type": "application/json", "Authorization": "Bearer 1234567890"})
    print(response.url)
    print(response.status_code)
    print(response.headers)
    print(response.text)
    print(response.json())

create_post()