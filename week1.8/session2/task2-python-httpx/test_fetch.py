from fetch_post import get_json

good = get_json("https://httpbin.io/json")
assert good is not None

bad = get_json("https://httpbin.io/jsoon")
assert bad is None

print("Passed")