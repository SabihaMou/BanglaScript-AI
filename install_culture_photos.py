"""Download user-selected, openly licensed photographs from Wikimedia Commons."""
import json, re, html, urllib.request, urllib.parse, webbrowser
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'frontend'/'public'/'culture'
OUT.mkdir(parents=True,exist_ok=True)
MANIFEST=OUT/'photos.json'
photos=json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else {}
TOPICS={'pohela-boishakh':'Mangal Shobhajatra Dhaka','language-movement':'Central Shaheed Minar Dhaka','nakshi-kantha':'Nakshi Kantha','rickshaw-art':'Rickshaw painting Dhaka','alpana':'Alpana Bangladesh','baul-music':'Baul musicians Bangladesh'}
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'BanglaScriptCultureInstaller/1.0 (educational photo selection; Python urllib)'})
    with urllib.request.urlopen(req,timeout=45) as r: return r.read()
def clean(s): return html.unescape(re.sub('<[^>]*>','',s or '')).strip()
def save(): MANIFEST.write_text(json.dumps(photos,ensure_ascii=False,indent=2),encoding='utf-8')
for key,query in TOPICS.items():
    if key in photos and (OUT/Path(photos[key]['src']).name).is_file():
        print('Already installed:',key); continue
    try:
        params={'action':'query','generator':'search','gsrsearch':query+' filetype:bitmap','gsrnamespace':6,'gsrlimit':20,'prop':'imageinfo','iiprop':'url|mime|extmetadata','iiurlwidth':1200,'format':'json'}
        data=json.loads(fetch('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)))
        options=[]
        for p in sorted(data.get('query',{}).get('pages',{}).values(),key=lambda x:x.get('index',999)):
            info=p.get('imageinfo',[{}])[0]; m=info.get('extmetadata',{})
            val=lambda k:clean(m.get(k,{}).get('value',''))
            license=val('LicenseShortName'); artist=val('Artist'); source=info.get('descriptionurl'); license_url=val('LicenseUrl')
            if not re.fullmatch(r'CC BY(?:-SA)? [234]\.\d|CC0|Public domain',license,re.I): continue
            if not artist or not source or info.get('mime') not in ('image/jpeg','image/png'): continue
            options.append((p['title'],info,artist,license,license_url,source))
        print('\n'+query)
        for i,(title,info,artist,license,lu,source) in enumerate(options,1): print(f'{i}. {title} | {license}\n   {source}')
        if not options: print('No suitable candidates; skipped.'); continue
        while True:
            choice=input('Enter number to preview, d NUMBER to download after reviewing, or s to skip: ').strip().lower()
            if choice=='s': break
            download=choice.startswith('d '); n=choice[2:].strip() if download else choice
            if not n.isdigit() or not 1<=int(n)<=len(options): continue
            title,info,artist,license,lu,source=options[int(n)-1]
            if not download: webbrowser.open(source); continue
            raw=fetch(info.get('thumburl') or info['url'])
            ext='.jpg' if raw.startswith(b'\xff\xd8\xff') else '.png' if raw.startswith(b'\x89PNG\r\n\x1a\n') else None
            if not ext: raise ValueError('Downloaded data is not a JPEG or PNG')
            name=key+ext; (OUT/name).write_bytes(raw)
            photos[key]={'src':'/culture/'+name,'title':title.removeprefix('File:'),'artist':artist,'license':license,'licenseUrl':lu,'source':source}
            save(); print('Installed:',name); break
    except Exception as e: print('Could not install',key,':',e)
save(); print(f'Installed {len(photos)}/6 photos. Run again to retry missing topics.')
