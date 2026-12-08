"""Verify every archive/member, optionally extract to a fresh directory. Python 3.10+."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--extract',type=Path,help='A NEW extraction directory')
    ap.add_argument('--core-only',action='store_true',help='Extract current code/results only; still verify all archives')
    args=ap.parse_args()
    root=Path(__file__).resolve().parent
    manifest=json.loads((root/'MANIFEST.json').read_text())
    digest=lambda data:hashlib.sha256(data).hexdigest()
    if args.extract:args.extract.mkdir(parents=True,exist_ok=False)
    checked=0
    for name,archive in manifest['archives'].items():
        path=root/name
        assert path.stat().st_size==archive['bytes'],name
        assert digest(path.read_bytes())==archive['sha256'],name
        extract=args.extract is not None and (not args.core_only or name in ['source.zip','results.zip'])
        with zipfile.ZipFile(path) as z:
            assert len(z.namelist())==archive['files']
            for info in z.infolist():
                rel=Path(info.filename)
                assert not rel.is_absolute() and '..' not in rel.parts
                entry=manifest['files'][info.filename]
                assert entry['archive']==name
                data=z.read(info)
                assert len(data)==entry['bytes'] and digest(data)==entry['sha256'],info.filename
                if extract:
                    dst=args.extract/rel
                    dst.parent.mkdir(parents=True,exist_ok=True)
                    with dst.open('xb') as f:f.write(data)
                checked+=1
        print(name,'verified',archive['files'],'files',flush=True)
    assert checked==manifest['total_files']
    print('PASS:',checked,'source and numerical files; all archive and member SHA-256 checks match.')


if __name__=='__main__':main()
