import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)
decomp_all = []
for s in streams:
    try:
        d = zlib.decompress(s)
        decomp_all.append(d)
    except:
        pass

# Search decompressed streams for A.2.14 or rules
for i, d in enumerate(decomp_all):
    if b'A.2.14' in d or b'A . 2 . 1 4' in d or b'Andre typer last' in d:
        print(f"Found in stream {i}:")
        # clean text
        raw_strings = re.findall(rb'\(([^\)]*)\)', d)
        cleaned = []
        for r in raw_strings:
            try:
                cleaned.append(r.decode('utf-16be'))
            except:
                cleaned.append(r.decode('latin1', 'ignore'))
        print(' '.join(cleaned[:100]))
