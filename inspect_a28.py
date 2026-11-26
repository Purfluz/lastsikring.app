import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)

for i, s in enumerate(streams):
    try:
        d = zlib.decompress(s)
        # Search for b'A.2.8' or b'Overfaldssurring' or b'A . 2 . 8'
        if b'A.2.8' in d or b'\x00A\x00.\x002\x00.\x008' in d:
            print(f"=== Stream {i} (A.2.8) ===")
            words = []
            for m in re.finditer(rb'\(([^\)]*)\)', d):
                b = m.group(1)
                try:
                    words.append(b.decode('utf-16be'))
                except:
                    words.append(b.decode('latin1', 'ignore'))
            print(" ".join(words)[:1500])
    except:
        pass
