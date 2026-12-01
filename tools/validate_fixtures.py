from pathlib import Path, PurePosixPath
import zipfile, xml.etree.ElementTree as ET, io
from PIL import Image
root=Path(__file__).resolve().parents[1]/'fixtures'
ns={'k':'http://www.opengis.net/kml/2.2'}
for p in sorted(root.glob('*.kmz')):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        names=set(z.namelist()); assert 'doc.kml' in names
        for n in names:
            if n.endswith('.kml'):
                doc=ET.fromstring(z.read(n))
                for href in doc.findall('.//k:href',ns):
                    target=str(PurePosixPath(n).parent / href.text)
                    assert target in names,(n,target)
            elif n.endswith('.png'):
                with Image.open(io.BytesIO(z.read(n))) as im:
                    im.load(); assert max(im.size)<=4096
    print(p.name,'OK',p.stat().st_size)
