"""Read only the local reference-library blob; never edit the application store."""
from pathlib import Path
import json

blob_dir = Path(r'C:/Users/faidz/AppData/Roaming/Mendeley Reference Manager/IndexedDB/file__0.indexeddb.blob/1/00')
source = max(blob_dir.iterdir(), key=lambda p:p.stat().st_mtime)
data = source.read_bytes()
assert data[:3] == bytes.fromhex('ff1102')
data = data[3:]
pos = 0
size = 0
shift = 0
while True:
    byte = data[pos]; pos += 1
    size |= (byte & 127) << shift
    if byte < 128: break
    shift += 7
out = bytearray()
while pos < len(data):
    tag = data[pos]; pos += 1
    kind = tag & 3
    if kind == 0:
        length = tag >> 2
        if length < 60: length += 1
        else:
            n = length - 59
            length = int.from_bytes(data[pos:pos+n],'little') + 1
            pos += n
        out.extend(data[pos:pos+length]); pos += length
    else:
        if kind == 1:
            length = 4 + ((tag >> 2) & 7)
            offset = ((tag & 224) << 3) | data[pos]; pos += 1
        else:
            length = 1 + (tag >> 2)
            n = 2 if kind == 2 else 4
            offset = int.from_bytes(data[pos:pos+n],'little'); pos += n
        assert 0 < offset <= len(out)
        for _ in range(length): out.append(out[-offset])
assert len(out) == size
start = out.index(b'{\x00"\x00')
decoded = bytes(out[start:]).decode('utf-16-le',errors='replace')
value, end = json.JSONDecoder().raw_decode(decoded)
print('Decoded library root:',type(value).__name__)
print('Library records:',len(value))

def find_refs(node):
    if isinstance(node,dict):
        if 'title' in node and 'type' in node and ('authors' in node or 'year' in node):
            yield node
        else:
            for item in node.values(): yield from find_refs(item)
    elif isinstance(node,list):
        for item in node: yield from find_refs(item)

refs=list(find_refs(value))
print('Reference records:',len(refs))
target_titles=json.loads((Path(__file__).parents[1].parent/'Proposal/mendeley-reference-records.json').read_text(encoding='utf-8'))
titles={r['title'] for r in target_titles}
selected=[r for r in refs if r['title'] in titles]
(Path(__file__).parent/'metadata-mendeley-terkini.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2),encoding='utf-8')
print('Saved thesis reference records:',len(selected))
