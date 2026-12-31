from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
root=Path(__file__).resolve().parent
items=sorted(p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
archive=root.parent/'Erdos413-round7.zip'
with ZipFile(archive,'w',ZIP_DEFLATED) as z:
    for p in items:z.write(p,p.relative_to(root).as_posix())
with ZipFile(archive) as z:
    assert z.testzip() is None
    for p in items:
        assert z.read(p.relative_to(root).as_posix())==p.read_bytes()
    print(archive,archive.stat().st_size,z.namelist())
