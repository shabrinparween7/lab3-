
# =====================================================
# CSE103 LAB 3
# QUESTION 3.5: ACCESS PUBLIC APIs AND ANALYZE JSON DATA
# =====================================================

import urllib.request
import json

# STEP 1: FETCH A SINGLE POST
print("\n===== SINGLE POST =====")

url = "https://jsonplaceholder.typicode.com/posts/1"

with urllib.request.urlopen(url) as response:
    post = json.loads(response.read().decode())

print(json.dumps(post, indent=4))

print("\nPost Field Names:")
print(list(post.keys()))


# STEP 2: COUNT ALL POSTS
print("\n===== TOTAL POSTS =====")

url = "https://jsonplaceholder.typicode.com/posts"

with urllib.request.urlopen(url) as response:
    posts = json.loads(response.read().decode())

print("Total Posts:", len(posts))


# STEP 3: FETCH USER DETAILS
print("\n===== USER DETAILS =====")

url = "https://jsonplaceholder.typicode.com/users/1"

with urllib.request.urlopen(url) as response:
    user = json.loads(response.read().decode())

print("Name:", user["name"])
print("Email:", user["email"])


# STEP 4: FETCH COMMENTS FOR POST ID 1
print("\n===== COMMENTS =====")

url = "https://jsonplaceholder.typicode.com/comments?postId=1"

with urllib.request.urlopen(url) as response:
    comments = json.loads(response.read().decode())

print("Total Comments:", len(comments))
print(json.dumps(comments, indent=4))


# STEP 5: FETCH GITHUB PROFILE
print("\n===== GITHUB PROFILE =====")

github_username = "YOUR_GITHUB_USERNAME"

url = "https://api.github.com/users/" + github_username

request = urllib.request.Request(
    url,
    headers={"User-Agent": "CSE103-LAB3"}
)

with urllib.request.urlopen(request) as response:
    profile = json.loads(response.read().decode())

print("GitHub Name:", profile["name"])
print("Public Repositories:", profile["public_repos"])
print("Followers:", profile["followers"])


# STEP 6: FETCH AND SAVE USERS DATA
print("\n===== SAVE USERS DATA =====")

url = "https://jsonplaceholder.typicode.com/users"

with urllib.request.urlopen(url) as response:
    users = json.loads(response.read().decode())

with open("users.json", "w") as file:
    json.dump(users, file, indent=4)

print("Users data saved successfully!")


# STEP 7: DISPLAY ALL USER NAMES
print("\n===== ALL USER NAMES =====")

for user in users:
    print(user["name"])


# STEP 8: DISPLAY NAME AND CITY
print("\n===== USER NAME AND CITY =====")

for user in users:
    print({
        "name": user["name"],
        "city": user["address"]["city"]
    })


# STEP 9: COUNT USERS IN GWENBOROUGH
print("\n===== CITY ANALYSIS =====")

count = len([
    user for user in users
    if user["address"]["city"] == "Gwenborough"
])

print("Users in Gwenborough:", count)


# STEP 10: API CONCEPTS
print("\n===== API CONCEPTS =====")

print("HTTP Method: GET")
print("API Format: JSON")
print("Success Status Code: 200 OK")
print("Content Type: application/json")
print("API Type: REST API")


# FINAL RESULT
print("\n===================================")
print("API DATA ANALYSIS COMPLETED!")
print("CSE103 LAB 3 - QUESTION 3.5")
print("===================================")
