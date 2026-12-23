import pdfplumber,pypdf,collections,hashlib,re,csv,sys
from pathlib import Path
root=Path(__file__).resolve().parent
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else root/'sok_en_v9.pdf'
def readcsv(name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
expected=readcsv('p1_1_security_evidence_subset.csv')
doc=pypdf.PdfReader(pdf)
whole='\n'.join((p.extract_text() or '') for p in doc.pages)
assert not any(x in whole for x in ('GPT-40','�','??','MelancholyPorkBelly','audit the P1-1 counts','p_max'))
assert whole.count('GPT-4o')>=5
fonts=set();noto=set();noembed=set()
for p in doc.pages:
    resources=p['/Resources'].get_object()
    for ref in resources.get('/Font',{}).get_object().values():
        font=ref.get_object(); name=str(font['/BaseFont']); fonts.add(name)
        if '/ToUnicode' not in font:noto.add(name)
        fd=font.get('/DescendantFonts',[font])[0].get_object().get('/FontDescriptor')
        if not fd or not any(x in fd.get_object() for x in ('/FontFile','/FontFile2','/FontFile3')):noembed.add(name)
found=[];margins=[];collisions=[];gaps=[];headers=set();taxonomy_pages=[]
with pdfplumber.open(pdf) as d:
    for page in d.pages:
        pg=page.page_number
        raw=[c for c in page.chars if c['text'].strip()]
        assert raw
        margins.append([min(c['x0'] for c in raw),page.width-max(c['x1'] for c in raw),min(c['top'] for c in raw),page.height-max(c['bottom'] for c in raw)])
        lines=collections.defaultdict(list)
        for c in raw: lines[round(c['bottom'],1)].append(c)
        for y,line in lines.items():
            line.sort(key=lambda c:c['x0'])
            for a,b in zip(line,line[1:]):
                if a['x1']-b['x0']>max(1.25,0.45*min(a['width'],b['width'])):
                    collisions.append((pg,round(y,1),a['text'],b['text'],round(a['x1']-b['x0'],1)))
        text=page.extract_text() or ''
        if 'SECURITYEVIDENCE' in text.replace(' ',''):
            taxonomy_pages.append(pg)
            words=page.extract_words(x_tolerance=1,y_tolerance=1)
            for w in words:
                if w['text']=='Observer': headers.add(round(w['x0'],1))
                if not re.fullmatch(r'r\d+',w['text']) or not 70<w['x0']<100: continue
                line=[x for x in words if abs(x['top']-w['top'])<.8]; line.sort(key=lambda c:c['x0'])
                texts=[x['text'] for x in line]
                row=expected[len(found)]
                assert texts[:2]==[row['manuscript_ref'],row['cite_key']],texts
                obs=' '.join(x['text'] for x in line if 364<x['x0']<412)
                assert obs==row['observer_tier'],(texts,obs)
                assert line[2]['x0']-line[1]['x1']>3
                gaps.append(line[1]['x0']-line[0]['x1']); found.append(texts[1])
        page.close()
print('Pages:',len(doc.pages),'taxonomy pages:',taxonomy_pages)
print('Fonts:',len(fonts),'missing ToUnicode',noto,'unembedded',noembed)
print('Margins (left,right,top,bottom) pt:',[round(min(x),1) for x in zip(*margins)])
print('Overlap candidates:',len(collisions),collisions[:10])
print('Matched IDs and observers:',len(found),'min index-key gap:',round(min(gaps),2) if gaps else None,'observer column x:',headers)
print('GPT-4o:',whole.count('GPT-4o'),'SHA-256',hashlib.sha256(pdf.read_bytes()).hexdigest())
assert not noto and not noembed and len(found)==len(expected)==85 and len(headers)==1 and min(gaps)>4
assert min(min(v) for v in margins)>30 and not collisions
print('PASS: page boundaries, same-baseline check, embedded fonts, bridge IDs and observers.')

