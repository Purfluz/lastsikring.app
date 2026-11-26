import zlib, re

pdf_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\lastsikring (1).pdf'
with open(pdf_path, 'rb') as f:
    content = f.read()

streams = re.findall(b'stream[\r\n]+(.*?)[\r\n]+endstream', content, re.DOTALL)
full_text = []
for s in streams:
    try:
        decomp = zlib.decompress(s)
        txt = re.findall(b'\((.*?)\)[\r\n]*Tj', decomp)
        if txt:
            full_text.append(b' '.join(txt).decode('latin1', 'ignore'))
    except:
        pass

all_txt = ' '.join(full_text)
print('Total text length:', len(all_txt))

# Search for mentions of 4 ton or overfaldssurring minimum
for m in re.finditer(r'(?:4\s*ton|4\.000\s*kg|mindst\s*\d+\s*overfald|tommelfinger)', all_txt, re.IGNORECASE):
    idx = m.start()
    print("Match:", m.group())
    print("Context:", all_txt[max(0, idx-100):min(len(all_txt), idx+150)])
    print("-" * 50)
