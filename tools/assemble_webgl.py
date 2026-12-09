"""Recreate the verified Unity release files for GitHub Pages or local use."""
from pathlib import Path
import hashlib,json,shutil

root=Path(__file__).resolve().parents[1]
output=root/'_site'
output.mkdir(exist_ok=True)
manifest=json.loads((root/'webgl-manifest.json').read_text())
for item in manifest['files']:
    target=(output/item['path']).resolve()
    if not target.is_relative_to(output.resolve()):
        raise ValueError('Invalid output path')
    target.parent.mkdir(parents=True,exist_ok=True)
    if 'parts' in item:
        with target.open('wb') as stream:
            for part in item['parts']:
                source=(root/part).resolve()
                if not source.is_relative_to((root/'WebGLChunks').resolve()):
                    raise ValueError('Invalid chunk path')
                with source.open('rb') as chunk:
                    shutil.copyfileobj(chunk,stream)
    else:
        shutil.copyfile(root/item['path'],target)
    data=target.read_bytes()
    if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
        raise ValueError('Build integrity check failed: '+item['path'])
print('Verified and assembled '+str(len(manifest['files']))+' original Unity build files into _site/')
