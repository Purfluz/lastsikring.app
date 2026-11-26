import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)

for i, s in enumerate(streams):
    try:
        d = zlib.decompress(s)
        if b'A.2.11' in d or b'\x00A\x00.\x002\x00.\x001\x001' in d:
            print(f"=== Stream {i} has A.2.11 ===")
            words = []
            for m in re.finditer(rb'\(([^\)]*)\)', d):
                b = m.group(1)
                try:
                    words.append(b.decode('utf-16be'))
                except:
                    words.append(b.decode('latin1', 'ignore'))
            text = " ".join(words)
            if len(text) > 200:
                print(text[:1500])
    except:
        pass
