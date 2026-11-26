import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)
full_text = []

for s in streams:
    try:
        decomp = zlib.decompress(s)
        # Match TJ arrays and Tj strings
        # Look for words
        words = re.findall(rb'\(([^\)]*)\)', decomp)
        for w in words:
            try:
                full_text.append(w.decode('latin1', 'ignore'))
            except:
                pass
    except:
        pass

all_txt = ' '.join(full_text)
print('Total text words length:', len(all_txt))

# Let's search for "tommelfinger" or "4 ton" or "pr. 4" or "A.2.14" or "side 69" or "4.000"
for term in ['tommelfinger', '4 ton', 'A.2.14', '69', '4 000', '4000', 'pr. 4']:
    matches = [m.start() for m in re.finditer(re.escape(term), all_txt, re.IGNORECASE)]
    print(f'Matches for "{term}": {len(matches)}')
    for idx in matches[:3]:
        snippet = all_txt[max(0, idx-60):min(len(all_txt), idx+100)]
        print(f'  [{term}] ...{snippet}...')
