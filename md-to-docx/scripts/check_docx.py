"""변환한 docx를 원본 md와 대조해 점검한다.

사용법: python3 -I check_docx.py 결과.docx 원본.md

- 그림: md의 그림 참조 수와 docx에 들어간 그림 수
- 따옴표: 여는 자리에 온 ’·”(방향 뒤집힘)와 남은 곧은 따옴표(' ")
문제가 있으면 종료 코드 1로 끝난다.
"""
import re
import sys
import zipfile

docx, md = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(docx)
media = len([n for n in z.namelist() if n.startswith('word/media/')])
source = open(md, encoding='utf-8').read()
# 코드 블록·인라인 코드 안의 그림 문법은 그림이 아니다.
source = re.sub(r'```.*?```', '', source, flags=re.S)
source = re.sub(r'`[^`\n]*`', '', source)
images = len(re.findall(r'!\[[^\]]*\]\([^)\s]+', source))

text = re.sub(r'<[^>]+>', '', z.read('word/document.xml').decode('utf-8'))
flipped = re.findall(r'(?:^|[\s(\[])[’”]', text)
straight = text.count("'") + text.count('"')
pairs = {'‘’': (text.count('‘'), text.count('’')), '“”': (text.count('“'), text.count('”'))}

problems = []
if media != images:
    problems.append(f'그림 수가 다르다: md {images}장, docx {media}장(같은 파일을 두 번 쓰면 docx에는 한 장으로 들어갈 수 있다)')
if flipped:
    problems.append(f'여는 자리에 닫는 따옴표가 {len(flipped)}개 있다')
if straight:
    problems.append(f'곧은 따옴표가 {straight}개 남았다(코드 블록 안이면 정상)')
for name, (opening, closing) in pairs.items():
    if opening > closing:
        problems.append(f'{name[0]}가 {name[1]}보다 {opening - closing}개 많다')

print(f'그림 md {images} / docx {media}, 따옴표 ‘’ {pairs["‘’"]}, “” {pairs["“”"]}')
for p in problems:
    print('문제:', p)
sys.exit(1 if problems else 0)
