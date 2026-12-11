"""Build the posting pack for the 100 THE GAME X explainers: caption, hashtags per platform, pinned comment,
YouTube title/tags, cover text and a posting order.  Output: social/social-pack.xlsx (+ .csv, + INSTRUCTIONS.md
lives next to it).  Run: python3 explainers/social_pack.py  (from content/the-game-x)."""
import csv, json, os, re
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
OUT = os.path.join(ROOT, 'social')
data = json.load(open(os.path.join(HERE, 'explainers.json')))

BRAND = '#thegamex'
ONE_LINER = 'THE GAME X is a real-life game: you bring a real goal, a producer + AI + the right people turn it into missions, and your actions become a show.'
CTA = {
    'IXIA': '👉 Meet Ixia, our AI producer — link in bio.',
    'CLOSED': '👉 Already building something? Talk to Ixia about a closed game — link in bio.',
}
PILLAR = {
    'A': ('What is THE GAME X', ['goals', 'motivation', 'lifegoals', 'challenge', 'selfimprovement', 'mindset']),
    'B': ('Three lines: LIFE / MEDIA / BUSINESS', ['lifegoals', 'selfimprovement', 'contentcreator', 'business', 'mindset', 'goals']),
    'C': ('Rules of the game', ['discipline', 'challenge', 'habits', 'productivity', 'accountability', 'goals']),
    'D': ('Ixia — the way in', ['ai', 'artificialintelligence', 'aitools', 'goals', 'motivation', 'selfimprovement']),
    'E': ('Producer + AI + people', ['ai', 'productivity', 'teamwork', 'entrepreneur', 'storytelling', 'mindset']),
    'F': ("You're already playing", ['entrepreneur', 'business', 'founder', 'personalbrand', 'smallbusiness', 'buildinpublic']),
    'G': ('Debate', ['mindset', 'motivation', 'socialmedia', 'selfimprovement', 'productivity', 'hottake']),
    'H': ('Objections', ['motivation', 'mindset', 'goals', 'selfimprovement', 'realityshow', 'productivity']),
}
# forbidden in anything we publish (brief, section 3)
STOP = re.compile(r'token|coin|crypto|blockchain|\$|price(?! for doing nothing)|prize|guarantee|500 ?m|china', re.I)


def topic_tags(e, i):
    own = [t.lower() for t in re.findall(r'#(\w+)', e['caption']) if t.lower() != 'thegamex' and not t.isdigit()]
    pool = PILLAR[e['pillar']][1]
    k = i % len(pool)
    rot = pool[k:] + pool[:k]           # rotate so neighbouring videos don't carry identical tag sets
    out = []
    for t in own + rot:
        if t not in out and t != 'thegamex':
            out.append(t)
    return out


def tags(lst):
    return ' '.join('#' + t for t in lst)


rows = []
by_pillar = {p: [e for e in data if e['pillar'] == p] for p in 'ABCDEFGH'}
# posting order: start with the basics (A, D), then round-robin through the pillars, 2 videos a day
order, queues = [], [list(by_pillar[p]) for p in 'ADBCEFGH']
while any(queues):
    for q in queues:
        if q:
            order.append(q.pop(0)['id'])
slot = {vid: n for n, vid in enumerate(order)}

for i, e in enumerate(data):
    hook_line = re.sub(r'\s*#\w+', '', e['caption']).strip()
    t = topic_tags(e, i)
    tiktok = [BRAND] + ['#' + x for x in t[:3]] + ['#fyp']
    reels = [BRAND] + ['#' + x for x in t[:4]]                       # Instagram allows max 5 hashtags
    shorts = ['#shorts', BRAND, '#' + t[0]]                          # YouTube shows the first 3 above the title
    caption = f"{hook_line}\n\n{ONE_LINER}\n\n{CTA[e['cta']]}\n\n💬 {e['comment']}"
    yt_title = f"{e['title']} | THE GAME X #shorts"
    if len(yt_title) > 100:
        yt_title = f"{e['title'][:80]} #shorts"
    yt_desc = f"{hook_line}\n\n{ONE_LINER}\n\n{CTA[e['cta']].replace('link in bio', 'link in the channel description')}\n\n{tags([x[1:] for x in shorts])}"
    yt_keywords = ', '.join(['THE GAME X', 'real life game', 'Ixia AI producer'] + t[:6])
    n = slot[e['id']]
    row = {
        'Порядок': n + 1,
        'День': n // 2 + 1,
        'Файл': f"{e['id']}.mp4",
        'Блок': f"{e['pillar']} · {PILLAR[e['pillar']][0]}",
        'Название': e['title'],
        'Текст на обложке': e['hook'],
        'Описание (TikTok / Reels / Facebook)': caption,
        'Хэштеги TikTok': ' '.join(tiktok),
        'Хэштеги Instagram Reels (макс. 5)': ' '.join(reels),
        'YouTube Shorts: заголовок': yt_title,
        'YouTube Shorts: описание': yt_desc,
        'YouTube: теги (поле «Теги»)': yt_keywords,
        'Закреплённый комментарий': e['comment'],
        'CTA': 'Ixia' if e['cta'] == 'IXIA' else 'Закрытая игра (бизнес)',
    }
    blob = ' '.join(str(v) for v in row.values())
    bad = STOP.search(blob)
    if bad:
        raise SystemExit(f"stop-list word in {e['id']}: {bad.group(0)!r}")
    rows.append(row)

rows.sort(key=lambda r: r['Порядок'])
os.makedirs(OUT, exist_ok=True)
cols = list(rows[0].keys())
with open(os.path.join(OUT, 'social-pack.csv'), 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, cols)
    w.writeheader()
    w.writerows(rows)

wb = Workbook()
ins = wb.active
ins.title = 'Инструкция'
for line in open(os.path.join(OUT, 'INSTRUCTIONS.md'), encoding='utf-8').read().splitlines():
    bold = line.startswith('#')
    ins.append([line.lstrip('# ').replace('**', '')])
    if bold:
        ins.cell(ins.max_row, 1).font = Font(bold=True, size=13 if line.startswith('# ') else 11)
ins.column_dimensions['A'].width = 140

ws = wb.create_sheet('Ролики')
ws.append(cols)
for r in rows:
    ws.append([r[c] for c in cols])
widths = {'Порядок': 8, 'День': 6, 'Файл': 13, 'Блок': 22, 'Название': 28, 'Текст на обложке': 26,
          'Описание (TikTok / Reels / Facebook)': 70, 'Хэштеги TikTok': 36, 'Хэштеги Instagram Reels (макс. 5)': 36,
          'YouTube Shorts: заголовок': 40, 'YouTube Shorts: описание': 60, 'YouTube: теги (поле «Теги»)': 40,
          'Закреплённый комментарий': 45, 'CTA': 16}
for j, c in enumerate(cols, 1):
    ws.column_dimensions[ws.cell(1, j).column_letter].width = widths.get(c, 20)
    ws.cell(1, j).font = Font(bold=True, color='FFFFFF')
    ws.cell(1, j).fill = PatternFill('solid', fgColor='111111')
for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical='top')
ws.freeze_panes = 'D2'
ws.append([])
wb.save(os.path.join(OUT, 'social-pack.xlsx'))
print('rows', len(rows), '->', OUT)
