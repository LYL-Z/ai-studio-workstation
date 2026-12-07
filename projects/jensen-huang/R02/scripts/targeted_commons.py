from pathlib import Path
import json, time, urllib.parse, urllib.request

R02 = Path(r'D:\AI-Studio\projects\jensen-huang\R02')
OUT = R02 / 'research' / 'commons'
OUT.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'JensenHuangR02-Research/1.0 (local film research; no automated reuse)'}

QUERIES = {
    'restaurant_dishes': 'filetype:bitmap restaurant dishes sink',
    'restaurant_table': 'filetype:bitmap empty restaurant table plate',
    'classroom_chair': 'filetype:bitmap empty classroom chair window',
    'water_glass': 'filetype:bitmap water glass table window',
    'engineering_book': 'filetype:bitmap electrical engineering book circuit',
    'hearing_microphone': 'filetype:bitmap senate hearing microphone',
    'server_cooling': 'filetype:bitmap data center cooling server',
    'dgx1': 'filetype:bitmap NVIDIA DGX-1',
    'riva128': 'filetype:bitmap NVIDIA RIVA 128',
    'nv1': 'filetype:bitmap NVIDIA NV1',
    'frontier': 'filetype:bitmap Frontier supercomputer ORNL',
    'summit': 'filetype:bitmap Summit supercomputer ORNL',
}

def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

summary = {}
for key, query in QUERIES.items():
    params = {
        'action': 'query', 'format': 'json', 'formatversion': '2',
        'generator': 'search', 'gsrsearch': query, 'gsrnamespace': '6', 'gsrlimit': '8',
        'prop': 'imageinfo', 'iiprop': 'url|size|mime|extmetadata',
    }
    url = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params)
    try:
        data = get_json(url)
        items = []
        for page in data.get('query', {}).get('pages', []):
            ii = (page.get('imageinfo') or [{}])[0]
            em = ii.get('extmetadata', {})
            items.append({
                'title': page.get('title'), 'url': ii.get('url'),
                'descriptionurl': ii.get('descriptionurl'), 'width': ii.get('width'),
                'height': ii.get('height'), 'mime': ii.get('mime'),
                'license': em.get('LicenseShortName', {}).get('value'),
                'license_url': em.get('LicenseUrl', {}).get('value'),
                'artist': em.get('Artist', {}).get('value'),
                'credit': em.get('Credit', {}).get('value'),
                'description': em.get('ImageDescription', {}).get('value'),
                'restrictions': em.get('Restrictions', {}).get('value'),
            })
        (OUT / f'{key}.json').write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding='utf-8')
        summary[key] = {'query': query, 'count': len(items), 'titles': [x['title'] for x in items]}
        print(key, len(items))
    except Exception as e:
        summary[key] = {'query': query, 'error': repr(e)}
        print(key, 'ERROR', repr(e))
    time.sleep(0.3)
(OUT / 'search-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
