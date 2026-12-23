import json, os, sys, urllib.request
d = json.load(open('dl/pine_sapling_small.json')); g = d['gltf']['1k']['gltf']; out = 'dl/sap'; os.makedirs(out + '/textures', exist_ok=True)
for name, u in [('pine.gltf', g['url'])] + [(k, v['url']) for k, v in g['include'].items()]:
    if '..' in name or name.startswith('/'): sys.exit('odd name ' + name)
    r = urllib.request.Request(u, headers={'User-Agent': 'asset-fetch/1.0'}); open(os.path.join(out, name), 'wb').write(urllib.request.urlopen(r, timeout=90).read())
print(os.listdir(out), os.listdir(out + '/textures'))
