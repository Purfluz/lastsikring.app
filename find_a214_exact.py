import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)

for i, s in enumerate(streams):
    try:
        d = zlib.decompress(s)
        # Search for occurrences of A.2.14 in UTF-16BE (b'\x00A\x00.\x002\x00.\x001\x004')
        if b'\x00A\x00.\x002\x00.\x001\x004' in d or b'A.2.14' in d:
            print(f"Stream {i} has A.2.14")
            # print all text decoded from utf-16be
            # extract hex strings or parens
            txts = []
            for m in re.finditer(rb'\((.*?)\)', d):
                try:
                    txts.append(m.group(1).decode('utf-16be'))
                except:
                    pass
            print("--- Content ---")
            print(" ".join(txts))
    except:
        pass
