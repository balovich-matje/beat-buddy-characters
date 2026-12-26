"""Build a private snapshot from the neighboring local character folders."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

repo = 'balovich-matje/beat-buddy-characters'
root = Path(__file__).resolve().parent.parent / 'beat-buddy'
sys.path.insert(0, str(root / 'tools'))
import character as kit

def gh(*args):
    return subprocess.check_output(['gh', *args], text=True).strip()

if len(sys.argv) != 2:
    raise SystemExit('Pass a new tag')
if gh('repo', 'view', repo, '--json', 'visibility', '-q', '.visibility') != 'PRIVATE':
    raise SystemExit('Private repository required')
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    assets = [out / 'Character-Sources.zip']
    with zipfile.ZipFile(assets[0], 'w') as archive:
        for slug in ['bloodrain', 'gojo-chibi', 'rei-pixel']:
            folder = root / 'Characters' / slug
            skin = json.loads((folder / 'pack.json').read_text())['skins'][0]
            count = 31 + len(skin['footwork'])
            if count not in (159, 175, 199, 207) or skin.get('scale', 1) != 1:
                raise ValueError(slug)
            kit.check(folder, out, slug, skin['name'], count)
            kit.export(folder, out, skin['name'], count)
            assets.append(out / (slug + '.bbpack'))
            for name in ['pack.json','SOURCE.md', *kit.METAL_FILES[:count]]:
                file = folder / name
                if file.is_symlink() or not file.resolve().is_relative_to((root / 'Characters').resolve()):
                    raise ValueError(file)
                archive.write(file, file.relative_to(root))
    sums = out / 'SHA256SUMS.txt'
    sums.write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in assets))
    print(gh('release','create',sys.argv[1],'-R',repo,'--title','Character snapshot '+sys.argv[1],
             '--notes','Use the individual .bbpack downloads with a compatible BeatBuddy build. 207-frame packs need Metal support. Character-Sources.zip is the editable backup. Private testing only.',*assets,sums))
