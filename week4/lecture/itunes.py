import requests
import json
import sys

if len(sys.argv) != 2:
    sys.exit()

# Store data from the API link, adding specific term to find --> sys.argv[1] (Name that is typed in command-line)
response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1]
)
# Convert data to JSON form using response.json()
# Beutify the mess JSON file with python built in json.dumps(..., indent)
# json.dumps(obj, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw)
# Details refer: http://docs.python.org/3/library/json.html
print(json.dumps(response.json(), indent=2))

# Store the JSON data
o = response.json()
# Loop through obejct in list inside a dict, access by o["results"]
for result in o["results"]:
    # Print value for dict inside results with key named trackName
    print(result["trackName"])
