import os
import requests

BASE_URL = "https://lcsc.instructure.com"
TOKEN = os.environ["CANVAS_TOKEN"]
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

response = requests.get(f"{BASE_URL}/api/v1/courses", headers=HEADERS)
response.raise_for_status() # Stops if there's an error

for course in response.json():
    print(course["id"], course.get("name"))