import json
import sys
import requests

if len(sys.argv) < 2:
    sys.exit

sonuc = '-'.join(sys.argv[1:])

cevap = requests.get('https://itunes.apple.com/search?entity=song&limit=1&term=' + sonuc)

results = cevap.json()

for result in results['results']:
    print(result['trackName'])