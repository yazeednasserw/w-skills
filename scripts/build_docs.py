"""Generate the Arabic docs/ catalog from the full skill copies.

Usage: python3 scripts/build_docs.py   (run from the repo root, after build_references.py)

Reads:  sources/w-skills/<slug>/                           (verbatim w-skills copies)
        product-agency-checker/references/{routing,dga-lens,bosla-export}.md
        scripts/data/skills-ar.json                        (Arabic names and summaries)
Writes: docs/README.md, docs/skills/<slug>.md, docs/journeys/<slug>.md,
        docs/routing.md, docs/dga-lens.md, docs/bosla-export.md
Hand-written pages (docs/how-it-works.md, docs/scoring.md) are left untouched.
"""
import json, os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artable import with_arabic

SK = 'product-agency-checker'
FULL = 'sources/w-skills'
BUNDLE = f'{SK}/references/skills'
REF = f'{SK}/references'
DOCS = 'docs'
AR = json.load(open('scripts/data/skills-ar.json'))
PACK_ORDER = ['product-strategy', 'ux-design', 'marketing-cro', 'sales-influence', 'product-innovation',
              'strategy-growth', 'team-motivation', 'code-craftsmanship', 'systems-architecture']
UPSTREAM = 'https://github.com/wondelai/skills/tree/main'
FORK = 'https://github.com/yazeednasserw/w-skills/tree/main'

os.makedirs(f'{DOCS}/skills', exist_ok=True)
os.makedirs(f'{DOCS}/journeys', exist_ok=True)


def sec(txt, head):
    m = re.search(r'^## ' + re.escape(head) + r'\s*\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
    return m.group(1).strip() if m else ''


def front(txt):
    f = re.match(r'---\n(.*?)\n---', txt, re.S).group(1)
    d = re.search(r"^description:\s*'?(.*?)'?\s*$", f, re.M).group(1).strip().replace("''", "'")
    v = re.search(r'version:\s*"?([\d.]+)', f)
    return d, (v.group(1) if v else '')


def h1(txt):
    m = re.search(r'^# (.+)$', txt, re.M)
    return m.group(1).strip() if m else ''


# ---- packs, from the roster the build already wrote ----
pack_of, pack_members = {}, {p: [] for p in PACK_ORDER}
cur = None
for line in open(f'{REF}/roster.md'):
    m = re.match(r'^## .*\(`([\w-]+)`\)', line)
    if m:
        cur = m.group(1)
        continue
    m = re.match(r'^\| .*? \| `([\w-]+)` \| (\d+) \|', line)
    if m and cur:
        pack_of.setdefault(m.group(1), []).append(cur)
        pack_members[cur].append(m.group(1))

scoring = sorted(AR['skills'])
journeys = sorted(AR['journeys'])
assert set(scoring) == set(pack_of), set(scoring) ^ set(pack_of)
allslugs = set(scoring) | set(journeys)

# ---- routing table: which subject types call each skill ----
routing_src = open(f'{REF}/routing.md').read()
called = {s: {'default': [], 'extra': []} for s in scoring}
for row in re.findall(r'^\| (?!نوع|---)(.+?) \| (.+?) \| (.+?) \|$', routing_src, re.M):
    kind = row[0].strip()
    for s in re.findall(r'`([\w-]+)`', row[1]):
        if s in called: called[s]['default'].append(kind)
    for s in re.findall(r'`([\w-]+)`', row[2]):
        if s in called: called[s]['extra'].append(kind)

# ---- journey maps ----
jmaps, used_in = {}, {s: [] for s in scoring}
for j in journeys:
    t = open(f'{FULL}/{j}/SKILL.md').read()
    jm = sec(t, 'Journey Map')
    rows = []
    for line in jm.split('\n'):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 4 and c[0].isdigit():
            rows.append(c)
            if c[1] in used_in: used_in[c[1]].append((j, c[0], c[2]))
    jmaps[j] = (jm, rows)


def link_slugs(text, base):
    """Turn `slug` (code spans) of known skills into links relative to base ('' or '../')."""
    def rep(m):
        s = m.group(1)
        if s in AR['skills']: return f'[`{s}`]({base}skills/{s}.md)'
        if s in AR['journeys']: return f'[`{s}`]({base}journeys/{s}.md)'
        return m.group(0)
    return re.sub(r'`([\w-]+)`', rep, text)


def outline(t):
    return [h for h in re.findall(r'^## (.+)$', t, re.M)]


def ref_files(slug):
    out = []
    for f in sorted(glob.glob(f'{FULL}/{slug}/references/*.md')):
        title = h1(open(f).read()) or os.path.basename(f)
        out.append((os.path.basename(f), title))
    return out


def related(desc, me):
    seen = []
    for s in re.findall(r'\b([a-z0-9]+(?:-[a-z0-9]+)+|37signals-way)\b', desc):
        if s in allslugs and s != me and s not in seen: seen.append(s)
    return seen


def pack_names(slug):
    return '، '.join(f'{AR["packs"][p][0]}' for p in pack_of.get(slug, []))


# ---- per-skill pages ----
for s in scoring:
    t = open(f'{FULL}/{s}/SKILL.md').read()
    desc, ver = front(t)
    ar_name, ar_sum = AR['skills'][s]
    qd = sec(t, 'Quick Diagnostic')
    n = len([l for l in qd.split('\n') if l.startswith('|') and not re.match(r'^\|\s*-', l)]) - 1
    L = [f'# {ar_name} · {h1(t)}', '',
         f'`{s}` · الحزمة: {pack_names(s)} · {n} بنود فحص · wondelai/skills v{ver} · MIT', '',
         f'> {ar_sum}', '',
         '## متى تستدعيه اللجنة', '']
    c = called[s]
    if c['default']: L.append('- **في اللجنة الافتراضية لـ:** ' + '، '.join(c['default']))
    if c['extra']: L.append('- **إضافة عند الحاجة في:** ' + '، '.join(c['extra']))
    if used_in[s]:
        L.append('- **في المسارات الموجهة:** ' + '؛ '.join(
            f'[{AR["journeys"][j][0]}](../journeys/{j}.md) (المرحلة {ph})' for j, ph, q in used_in[s]))
    if not (c['default'] or c['extra'] or used_in[s]):
        L.append('- لا تدخل لجنة افتراضية: تُستدعى بالاسم، أو بطلب حزمتها، أو بطلب «كل المهارات».')
    L.append('- وتُستدعى دائمًا بالاسم: «مرّره على `' + s + '`».')
    L += ['', '**وصف المهارة كما في المصدر:**', '', f'> {desc}', '']
    core = sec(t, 'Core Principle')
    if core: L += ['## المبدأ الأساسي', '', core, '']
    L += ['## كيف تحسب الدرجة', '', sec(t, 'Scoring'), '',
          'القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).', '',
          f'## بنود الفحص السريع ({n})', '', 'البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.', '', with_arabic(s, qd), '',
          '## محتوى المهارة كاملًا', '',
          f'النص الكامل منسوخ في المستودع كما هو: [`{FULL}/{s}/`](../../{FULL}/{s}/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`{BUNDLE}/{s}.md`](../../{BUNDLE}/{s}.md). أقسامه:', '']
    L += [f'- {h}' for h in outline(t)]
    rf = ref_files(s)
    if rf:
        L += ['', 'المراجع التفصيلية المرفقة بالمهارة:', '']
        L += [f'- [{title}](../../{FULL}/{s}/references/{f})' for f, title in rf]
    rel = related(desc, s)
    if rel:
        L += ['', '## مهارات قريبة', '']
        for r in rel:
            if r in AR['skills']: L.append(f'- [{AR["skills"][r][0]}]({r}.md) (`{r}`)')
            else: L.append(f'- [{AR["journeys"][r][0]}](../journeys/{r}.md) (`{r}`)')
    au = sec(t, 'About the Author')
    if au: L += ['', '## عن المؤلف', '', au]
    L += ['', '## المصدر', '',
          f'- الأصل: [wondelai/skills/{s}]({UPSTREAM}/{s}) · الفورك: [yazeednasserw/w-skills/{s}]({FORK}/{s})',
          '- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))', '',
          '[← فهرس الوثائق](../README.md)', '']
    page = '\n'.join(L)
    page = page.replace('](#scoring)', '](#كيف-تحسب-الدرجة)').replace('](#quick-diagnostic)', f'](#بنود-الفحص-السريع-{n})')
    page = page.replace('](references/', f'](../../{FULL}/{s}/references/')
    page = re.sub(r'\]\(#([a-z0-9-]+)\)', lambda m: f'](../../{FULL}/{s}/SKILL.md#{m.group(1)})', page)
    open(f'{DOCS}/skills/{s}.md', 'w').write(page)

# ---- journey pages ----
for j in journeys:
    t = open(f'{FULL}/{j}/SKILL.md').read()
    desc, ver = front(t)
    ar_name, ar_sum = AR['journeys'][j]
    jm, rows = jmaps[j]
    L = [f'# {ar_name} · {h1(t)}', '',
         f'`{j}` · الحزمة: المسارات الموجهة · {len(rows)} مراحل · wondelai/skills v{ver} · MIT', '',
         f'> {ar_sum}', '',
         '## كيف يستعمله القائد', '',
         'حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.', '',
         '**وصف المسار كما في المصدر:**', '', f'> {desc}', '',
         '## المراحل', '', '| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |', '|---|---|---|---|']
    for c in rows:
        sk = c[1]
        cell = f'[{AR["skills"][sk][0]}](../skills/{sk}.md) (`{sk}`)' if sk in AR['skills'] else f'`{sk}`'
        L.append(f'| {c[0]} | {cell} | {c[2]} | {c[3]} |')
    core = sec(t, 'Core Principle')
    if core: L += ['', '## المبدأ الأساسي', '', core]
    L += ['', '## محتوى المسار كاملًا', '',
          f'النص الكامل: [`{FULL}/{j}/`](../../{FULL}/{j}/SKILL.md)، وللقائد في ملف واحد: [`{BUNDLE}/{j}.md`](../../{BUNDLE}/{j}.md). أقسامه:', '']
    L += [f'- {h}' for h in outline(t)]
    rf = ref_files(j)
    if rf:
        L += ['', 'المراجع المرفقة:', ''] + [f'- [{title}](../../{FULL}/{j}/references/{f})' for f, title in rf]
    L += ['', '## المصدر', '',
          f'- الأصل: [wondelai/skills/{j}]({UPSTREAM}/{j}) · الفورك: [yazeednasserw/w-skills/{j}]({FORK}/{j})', '',
          '[← فهرس الوثائق](../README.md)', '']
    jpage = '\n'.join(L).replace('](references/', f'](../../{FULL}/{j}/references/')
    jpage = re.sub(r'\]\(#([a-z0-9-]+)\)', lambda m: f'](../../{FULL}/{j}/SKILL.md#{m.group(1)})', jpage)
    open(f'{DOCS}/journeys/{j}.md', 'w').write(jpage)

# ---- copied reference pages, with slugs linked ----
for name, title in [('routing', 'تشكيل اللجنة'), ('dga-lens', 'عدسة كود المنصات'), ('bosla-export', 'التصدير إلى بوصلة')]:
    body = open(f'{REF}/{name}.md').read()
    body = link_slugs(body, '')
    body = body.replace('`diagnostics/`', '[`diagnostics/`](../product-agency-checker/references/diagnostics/)')
    body = re.sub(r'`(routing|journeys|dga-lens|bosla-export)\.md`',
                  lambda m: f'[`{m.group(1)}.md`]({m.group(1) if m.group(1)!="journeys" else "README"}.md)' if m.group(1) != 'journeys' else '[المسارات](README.md#المسارات-الموجهة-14)', body)
    body = body.replace('`nds/NDS-IQ-v4.1.md`', '[`nds/NDS-IQ-v4.1.md`](../product-agency-checker/references/nds/NDS-IQ-v4.1.md)')
    note = f'<!-- مولّد من product-agency-checker/references/{name}.md بالأمر scripts/build_docs.py: عدّل المصدر لا هذه النسخة -->\n'
    open(f'{DOCS}/{name}.md', 'w').write(note + body + '\n\n[← فهرس الوثائق](README.md)\n')

# ---- index ----
total_checks = 0
L = ['# وثائق Product Agency Checker', '',
     'كل ما يعرفه القائد ويستعمله، مكتوبًا بالتفصيل: 52 خبيرًا يقيّمون من 10، و14 مسارًا موجهًا، وعدسة كود المنصات، وقواعد تشكيل اللجنة والدرجات والتصدير.', '',
     '## ابدأ هنا', '',
     '- [كيف يعمل القائد](how-it-works.md): من استلام الموضوع إلى الحكم وخطة التحسين.',
     '- [قواعد الدرجات](scoring.md): الدرجة من 10، والتغطية، والدرجة المؤقتة، وأشرطة الحكم.',
     '- [تشكيل اللجنة](routing.md): أي خبراء لأي موضوع، ومتى تُفعَّل عدسة كود المنصات، والربط بمؤشر نضج التجربة الرقمية.',
     '- [عدسة كود المنصات](dga-lens.md): عشرة بنود، وإصلاحات بمكونات NDS-vanilla.',
     '- [التصدير إلى بوصلة التحسين](bosla-export.md): تحويل النتيجة إلى ملف تستورده المنصة.', '',
     'كل صفحة خبير فيها: ماذا يحكم بالعربية، ومتى تستدعيه اللجنة، ومبدؤه، ومعادلة درجته، وبنود فحصه، وأقسام مهارته الكاملة ومراجعها، ومؤلفه ومصدره. النصوص الأصلية للمهارات منسوخة كاملة كما هي في [`sources/w-skills/`](../sources/w-skills/)، ولكل مهارة ملف واحد يقرؤه القائد في [`product-agency-checker/references/skills/`](../product-agency-checker/references/skills/)، وكل بند فحص مكتوب بصيغته العربية بجانب نصه الأصلي.', '',
     '## الخبراء (52) حسب الحزمة', '']
for p in PACK_ORDER:
    arp, q = AR['packs'][p]
    L += [f'### {arp} (`{p}`)', '', f'{q}', '', '| الخبير | slug | البنود | ماذا يحكم |', '|---|---|---|---|']
    for s in pack_members[p]:
        t = open(f'{FULL}/{s}/SKILL.md').read()
        qd = sec(t, 'Quick Diagnostic')
        n = len([l for l in qd.split('\n') if l.startswith('|') and not re.match(r'^\|\s*-', l)]) - 1
        first = re.split(r'(?<=[.؛])\s', AR['skills'][s][1])[0]
        L.append(f'| [{AR["skills"][s][0]}](skills/{s}.md) | `{s}` | {n} | {first} |')
    L.append('')
for s in scoring:
    qd = sec(open(f'{FULL}/{s}/SKILL.md').read(), 'Quick Diagnostic')
    total_checks += len([l for l in qd.split('\n') if l.startswith('|') and not re.match(r'^\|\s*-', l)]) - 1
L += ['## المسارات الموجهة (14)', '', AR['packs']['metaskills'][1], '',
      '| المسار | slug | المراحل | إلى أين يأخذك |', '|---|---|---|---|']
for j in journeys:
    L.append(f'| [{AR["journeys"][j][0]}](journeys/{j}.md) | `{j}` | {len(jmaps[j][1])} | {AR["journeys"][j][1]} |')
L += ['', '## أرقام', '',
      f'- {len(scoring)} خبيرًا بدرجة من 10، و{total_checks} بند فحص سريع، و10 بنود لعدسة كود المنصات.',
      f'- {len(journeys)} مسارًا موجهًا.',
      f'- {len(scoring) + len(journeys)} مهارة منسوخة بنصها الكامل ومراجعها.', '',
      '## التحديث', '',
      'هذه الصفحات مولّدة. لتحديثها بعد تحديث فورك w-skills:', '',
      '```', 'python3 scripts/build_references.py ../w-skills product-agency-checker', 'python3 scripts/build_docs.py', '```', '',
      'الأسماء والملخصات العربية في [`scripts/data/skills-ar.json`](../scripts/data/skills-ar.json)؛ إن أُضيفت مهارة جديدة للمصدر فأضف سطرها هناك وإلا توقف البناء. الصفحتان [`how-it-works.md`](how-it-works.md) و[`scoring.md`](scoring.md) مكتوبتان يدويًا.', '']
open(f'{DOCS}/README.md', 'w').write('\n'.join(L))
print('skills', len(scoring), 'journeys', len(journeys), 'checks', total_checks)
