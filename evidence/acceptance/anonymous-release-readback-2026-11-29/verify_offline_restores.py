import csv, hashlib, json, os, pathlib, shutil, tarfile, tempfile, zipfile
root = pathlib.Path(r'evidence/acceptance/anonymous-release-readback-2026-11-29')
rows=[]
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def safe_path(base, name):
    p=pathlib.PurePosixPath(name.replace('\\','/'))
    if p.is_absolute() or any(part in ('..','') for part in p.parts): raise ValueError(f'unsafe archive path: {name!r}')
    out=base.joinpath(*p.parts)
    if not out.resolve().is_relative_to(base.resolve()): raise ValueError(f'archive escape: {name!r}')
    return out
for bundle in sorted(p for p in root.iterdir() if p.is_dir()):
    sums=bundle/'SHA256SUMS'
    count=0
    if sums.exists():
        for line in sums.read_text(encoding='utf-8').splitlines():
            if not line.strip(): continue
            expected, name=line.split(None,1); name=name.lstrip('* ')
            target=bundle/name
            if not target.is_file(): raise FileNotFoundError(target)
            actual=digest(target)
            if actual != expected: raise ValueError(f'SHA256SUMS mismatch: {target}')
            count += 1
    rows.append([bundle.name,'checksum-list',count,'PASS'])
    meta=bundle/'research-assets.json'; tarpath=bundle/'research-assets.tar'
    if meta.exists() and tarpath.exists():
        spec=json.loads(meta.read_text(encoding='utf-8'))
        expected={x['path']:x for x in spec['entries']}
        with tempfile.TemporaryDirectory(prefix='opk-offline-tar-') as tmp:
            dest=pathlib.Path(tmp)
            seen=set()
            with tarfile.open(tarpath,'r:*') as tf:
                for m in tf.getmembers():
                    name=m.name.removeprefix('./')
                    out=safe_path(dest,name)
                    if m.isdir(): out.mkdir(parents=True,exist_ok=True); continue
                    if not m.isfile(): raise ValueError(f'non-regular TAR entry: {name}')
                    src=tf.extractfile(m)
                    if src is None: raise ValueError(f'no data for TAR entry: {name}')
                    out.parent.mkdir(parents=True,exist_ok=True)
                    with src, out.open('xb') as w: shutil.copyfileobj(src,w)
                    # Metadata paths may have ./ prefix in old archives.
                    rel=out.relative_to(dest).as_posix()
                    seen.add(rel)
            if seen != set(expected): raise ValueError(f'TAR entries differ from metadata: {bundle.name}; missing={sorted(set(expected)-seen)} extra={sorted(seen-set(expected))}')
            for name, info in expected.items():
                p=dest/name
                if p.stat().st_size != info['size_bytes'] or digest(p) != info['sha256']:
                    raise ValueError(f'restored TAR content mismatch: {bundle.name}/{name}')
        rows.append([bundle.name,'tar-offline-restore',len(expected),'PASS'])
    for zp in bundle.glob('*.zip'):
        with zipfile.ZipFile(zp) as zf:
            bad=zf.testzip()
            if bad: raise ValueError(f'ZIP CRC error: {zp.name}:{bad}')
            with tempfile.TemporaryDirectory(prefix='opk-offline-zip-') as tmp:
                dest=pathlib.Path(tmp)
                for zi in zf.infolist():
                    out=safe_path(dest,zi.filename)
                    mode=(zi.external_attr >> 16) & 0o170000
                    if mode == 0o120000: raise ValueError(f'ZIP symlink rejected: {zi.filename}')
                    if zi.is_dir(): out.mkdir(parents=True,exist_ok=True); continue
                    out.parent.mkdir(parents=True,exist_ok=True)
                    with zf.open(zi) as src, out.open('xb') as w: shutil.copyfileobj(src,w)
                extracted=sum(1 for p in dest.rglob('*') if p.is_file())
        rows.append([bundle.name,'zip-offline-restore',extracted,'PASS'])
out=root/'OFFLINE-RESTORE-RESULTS.tsv'
with out.open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['bundle','check','items','result']); w.writerows(rows)
print(out)
for row in rows: print('\t'.join(map(str,row)))
print('sha256',digest(out))
