import requests
from urllib.parse import urlparse, parse_qs


# Send HTTP request to the local test server
def send_request(method):
    url = "http://127.0.0.1:8000/?id=1&name=John"
    parts = urlparse(url)

    if method == "GET":
        response = requests.get(url, timeout=10,
                                allow_redirects=False)
    else:
        params = parse_qs(parts.query)
        response = requests.post(
            "http://127.0.0.1:8000/",
            data=params,
            timeout=10,
            allow_redirects=False
        )

    return response


response = send_request("GET")
print(response.status_code)
print(response.text)

response = send_request("POST")
print(response.status_code)
print(response.text)
