import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)

for i, s in enumerate(streams):
    try:
        d = zlib.decompress(s)
        if b'A.2.14' in d or b'Andre typer' in d or (b'87' in d and b'Till' in d):
            print(f"Stream {i}:")
            # print all readable text
            text_chunks = []
            for w in re.findall(rb'\(([^\)]*)\)', d):
                try:
                    text_chunks.append(w.decode('utf-16be'))
                except:
                    text_chunks.append(w.decode('latin1', 'ignore'))
            t = ' '.join(text_chunks)
            if 'A.2.14' in t or 'Andre typer' in t:
                print(t[:600])
    except:
        pass
