import json, glob, re

f = sorted(glob.glob('glm-4.6v_*.json'))[-1]

def letter(a):
    a = str(a).strip().upper()
    m = re.match(r'^([A-F])[).\s]', a)
    if m: return m.group(1)
    m = re.findall(r'(?:^|\s)([A-F])(?:[).\s]|$)', a)
    if m: return m[0]
    m = re.findall(r'[A-F]', a)
    return m[0] if m else ''

n = c = 0
for line in open(f, encoding='utf-8'):
    line = line.strip()
    if not line or line.startswith('HTTP'): continue
    try:
        e = json.loads(line)
    except Exception:
        continue
    if 'model_answer' not in e: continue
    n += 1
    if letter(e['model_answer']) == letter(e['correct_answer']):
        c += 1
print(f'log={f}  total={n}  correct={c}  acc={c/n*100:.2f}%')