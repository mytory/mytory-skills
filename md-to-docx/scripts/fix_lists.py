"""pandoc docx 후처리: 목록 불릿·들여쓰기를 다듬고 목록 묶음 앞뒤에 간격을 준다.

사용법: python3 -I fix_lists.py 입력.docx 출력.docx
"""
import re
import sys
import zipfile

src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
files = {n: zin.read(n) for n in zin.namelist()}

# 1. Compact 스타일: 본문 스타일에 첫 줄 들여쓰기가 있으면 목록 항목이 그 들여쓰기를 물려받는다.
#    reference.docx에 목록용 Compact 스타일이 없으면 기본 문단 스타일을 바탕으로 만들고 첫 줄 들여쓰기를 없앤다.
styles = files['word/styles.xml'].decode()
base = re.search(r'w:type="paragraph" w:default="1" w:styleId="([^"]+)"', styles)
base = base.group(1) if base else 'Normal'
if 'w:styleId="Compact"' not in styles:
    compact = (
        '<w:style w:type="paragraph" w:customStyle="1" w:styleId="Compact">'
        f'<w:name w:val="Compact"/><w:basedOn w:val="{base}"/><w:qFormat/>'
        '<w:pPr><w:spacing w:before="0" w:after="60" w:line="320" w:lineRule="auto"/>'
        '<w:ind w:firstLine="0" w:firstLineChars="0"/></w:pPr></w:style>'
    )
    styles = styles.replace('</w:styles>', compact + '</w:styles>')
files['word/styles.xml'] = styles.encode()

# 2. 번호 정의: 불릿 모양과 들여쓰기
BULLETS = {
    0: ('', 'Symbol'),   # Word 기본 둥근 불릿
    1: ('–', 'Arial'),    # 2단계는 짧은 줄표
    2: ('', 'Wingdings'),
}

def fix_lvl(m):
    lvl = m.group(0)
    i = int(m.group(1))
    left = 560 + 440 * i
    if 'w:val="bullet"' in lvl and 'w:lvlText w:val=" "' not in lvl:
        char, font = BULLETS.get(i, BULLETS[0])
        lvl = re.sub(r'<w:lvlText w:val="[^"]*"\s*/>', f'<w:lvlText w:val="{char}"/>', lvl)
        hanging = 280
        rpr = f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:eastAsia="{font}" w:hint="default"/></w:rPr>'
    elif 'w:val="decimal"' in lvl:
        hanging = 360
        rpr = ''
    else:
        return lvl
    lvl = re.sub(r'<w:pPr>.*?</w:pPr>', f'<w:pPr><w:ind w:left="{left}" w:hanging="{hanging}"/></w:pPr>', lvl, flags=re.S)
    lvl = re.sub(r'<w:rPr>.*?</w:rPr>', '', lvl, flags=re.S)
    return lvl.replace('</w:lvl>', rpr + '</w:lvl>')

num = files['word/numbering.xml'].decode()
num = re.sub(r'<w:lvl w:ilvl="(\d)".*?</w:lvl>', fix_lvl, num, flags=re.S)
files['word/numbering.xml'] = num.encode()

# 3. 본문: 연속한 목록 문단 묶음의 첫 문단 앞, 마지막 문단 뒤에 간격
doc = files['word/document.xml'].decode()
paras = list(re.finditer(r'<w:p>(?:(?!</w:p>).)*</w:p>|<w:p [^>]*>(?:(?!</w:p>).)*</w:p>', doc, re.S))
is_list = [('<w:numPr>' in p.group(0)) for p in paras]

def gap_between(a, b):
    # 두 문단 사이에 다른 요소(표 등)가 없어야 같은 묶음으로 본다
    return doc[paras[a].end():paras[b].start()].strip() != ''

out, pos = [], 0
for k, p in enumerate(paras):
    text = p.group(0)
    if is_list[k]:
        first = k == 0 or not is_list[k - 1] or gap_between(k - 1, k)
        last = k == len(paras) - 1 or not is_list[k + 1] or gap_between(k, k + 1)
        if first or last:
            before = 120 if first else 0
            after = 200 if last else 60
            text = text.replace('</w:pPr>', f'<w:spacing w:before="{before}" w:after="{after}"/></w:pPr>', 1)
    out.append(doc[pos:p.start()])
    out.append(text)
    pos = p.end()
out.append(doc[pos:])
files['word/document.xml'] = ''.join(out).encode()

with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
    for info in zin.infolist():
        zout.writestr(info, files[info.filename])
print('lists:', sum(is_list), 'paragraphs fixed')
