"""md의 곧은 따옴표 쌍을 ‘…’·“…”로 바꾼 사본을 만든다.

사용법: python3 -I ko_quotes.py 원본.md 사본.md

pandoc의 smart 확장은 한글 앞뒤에서 여는 따옴표를 ’(아포스트로피)로 뒤집는다.
그래서 따옴표 쌍을 미리 바꾸고 pandoc은 smart를 끈 채(-f markdown-smart) 변환한다.
코드 블록(```…```), 인라인 코드(`…`), 링크·그림 주소(](…)), 줄 안에서 짝이 없는 따옴표는 그대로 둔다.
"""
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
text = open(src, encoding='utf-8').read()
protected = []


def keep(m):
    protected.append(m.group(0))
    return f'\x00{len(protected) - 1}\x00'


text = re.sub(r'```.*?```|`[^`\n]*`|\]\([^)\n]*\)', keep, text, flags=re.S)
text = re.sub(r'"([^"\n]+?)"', '“\\1”', text)
text = re.sub(r"'([^'\n]+?)'", '‘\\1’', text)
text = re.sub(r'\x00(\d+)\x00', lambda m: protected[int(m.group(1))], text)
open(dst, 'w', encoding='utf-8').write(text)
