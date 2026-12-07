"""
Task 2: Fetch and display a post Using GET Request
"""
import httpx


def get_json(url):
    response = httpx.get(url)
    print(response.status_code)
    if response.status_code == 200:
        return response.json()
    print("Error")
    return None


if __name__ == "__main__":
    print(get_json("https://httpbin.io/json"))
    print(get_json("https://httpbin.io/jsoon"))