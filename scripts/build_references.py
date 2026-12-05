import os,re,json,glob
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from artable import with_arabic
R=sys.argv[1] if len(sys.argv)>1 else '../w-skills'
OUT=sys.argv[2] if len(sys.argv)>2 else 'product-agency-checker'
os.makedirs(OUT+'/references/diagnostics',exist_ok=True)
AR={'product-strategy':'استراتيجية المنتج','ux-design':'تصميم تجربة المستخدم','marketing-cro':'التسويق ورفع التحويل','sales-influence':'المبيعات والتأثير','product-innovation':'ابتكار المنتج','strategy-growth':'الاستراتيجية والنمو','team-motivation':'الفريق والتحفيز','code-craftsmanship':'حرفية الكود','systems-architecture':'معمارية الأنظمة','metaskills':'المسارات الموجهة'}
bund={}
for b in AR:
    for d in glob.glob(f'{R}/plugins/{b}/skills/*/'):
        bund.setdefault(os.path.basename(d.rstrip('/')),[]).append(b)
def sec(txt,head):
    m=re.search(r'^## '+re.escape(head)+r'\s*\n(.*?)(?=^## |\Z)',txt,re.S|re.M)
    return m.group(1).strip() if m else ''
def fm(txt):
    m=re.match(r'---\n(.*?)\n---',txt,re.S);f=m.group(1)
    name=re.search(r'^name:\s*(.+)$',f,re.M).group(1).strip()
    d=re.search(r"^description:\s*'?(.*?)'?\s*$",f,re.M).group(1).strip()
    ver=re.search(r'version:\s*"?([\d.]+)',f);return name,d,ver.group(1) if ver else ''
roster=[];journeys=[]
for d in sorted(os.listdir(R)):
    p=f'{R}/{d}/SKILL.md'
    if not os.path.isfile(p): continue
    t=open(p).read();name,desc,ver=fm(t)
    title=re.search(r'^# (.+)$',t,re.M).group(1).strip()
    b=bund.get(d,[])
    if 'metaskills' in b:
        jm=sec(t,'Journey Map');core=sec(t,'Core Principle')
        journeys.append((d,title,desc,core.split('\n')[0],jm));continue
    sc=sec(t,'Scoring');qd=sec(t,'Quick Diagnostic');core=sec(t,'Core Principle')
    rows=len([l for l in qd.split('\n') if l.startswith('|') and not re.match(r'^\|\s*-',l)])-1
    open(f'{OUT}/references/diagnostics/{d}.md','w').write(
f"""# {title} (`{d}`)
الحزمة: {'، '.join(AR[x] for x in b) or '—'} · wondelai/skills v{ver} · MIT

**متى تُستخدم:** {desc}

**المبدأ الأساسي:** {core.split(chr(10))[0] if core else '—'}

## Scoring
{sc}

## Quick Diagnostic ({rows} بنود)
{with_arabic(d,qd)}
""")
    first=re.split(r'(?<=\.)\s',desc)[0]
    roster.append((d,title,b,rows,first))
# roster.md
L=['# قائمة الخبراء (52 مهارة تقيّم بـ10/10)','','كل مهارة لها ملف في `diagnostics/<slug>.md` فيه معادلة الدرجة وبنود الفحص السريع.','']
for b in [x for x in AR if x!='metaskills']:
    L.append(f'## {AR[b]} (`{b}`)');L.append('');L.append('| المهارة | slug | البنود | ماذا تحكم |');L.append('|---|---|---|---|')
    for d,title,bs,rows,first in roster:
        if b in bs: L.append(f'| {title} | `{d}` | {rows} | {first} |')
    L.append('')
open(f'{OUT}/references/roster.md','w').write('\n'.join(L))
J=['# المسارات الجاهزة من حزمة metaskills','','حين يطلب المستخدم «أنشئ» أو «حسّن» أو «نمِّ» موقعًا أو تطبيقًا أو مشروعًا تجاريًا، فهذه ترتيبات المهارات التي يوصي بها كل مسار. استخدم ترتيبها لاختيار اللجنة وتسلسل التقرير.','']
for d,title,desc,core,jm in journeys:
    J+= [f'## {title} (`{d}`)','',desc,'',jm,'']
open(f'{OUT}/references/journeys.md','w').write('\n'.join(J))
open(f'{OUT}/LICENSE-wondelai.txt','w').write(open(f'{R}/LICENSE').read())
# full texts, two forms:
#  sources/w-skills/<slug>/        verbatim folders (SKILL.md + references/), for people and the docs
#  <OUT>/references/skills/<slug>.md  one file per skill (SKILL.md, then each references/ file), for the agent;
#                                     a saved skill may hold at most 200 files, so the folders cannot ship inside it
import shutil
SRC=os.path.join(os.path.dirname(os.path.abspath(OUT)),'sources','w-skills')
shutil.rmtree(SRC,ignore_errors=True)
BUN=f'{OUT}/references/skills'
shutil.rmtree(BUN,ignore_errors=True);os.makedirs(BUN)
commit=os.popen(f'git -C "{R}" rev-parse --short HEAD 2>/dev/null').read().strip() or '?'
for d in sorted(os.listdir(R)):
    if not os.path.isfile(f'{R}/{d}/SKILL.md'): continue
    shutil.copytree(f'{R}/{d}',f'{SRC}/{d}',ignore=shutil.ignore_patterns('.*'))
    refs=sorted(glob.glob(f'{R}/{d}/references/*.md'))
    parts=[f'<!-- النص الكامل لمهارة {d} من wondelai/skills عبر w-skills ({commit})، دون تعديل: SKILL.md أولًا، ثم ملفات references/ بترتيبها ({len(refs)}). الروابط النسبية مثل references/x.md تعني القسم «FILE: references/x.md» في هذا الملف. -->','',open(f'{R}/{d}/SKILL.md').read().rstrip()]
    for f in refs:
        rel='references/'+os.path.basename(f)
        parts+=['','','<!-- ' + '='*60 + ' -->',f'<!-- FILE: {rel} -->','',open(f).read().rstrip()]
    open(f'{BUN}/{d}.md','w').write('\n'.join(parts)+'\n')
print('full copies:',len(os.listdir(SRC)),'bundles:',len(os.listdir(BUN)))
for f in [x for x in glob.glob(OUT+'/references/**/*.md',recursive=True) if '/references/skills/' not in x]:
    s=open(f).read().replace("''","'");open(f,'w').write(s)
print('scoring skills:',len(roster),'journeys:',len(journeys))
print(sorted(set(sum([r[2] for r in roster],[]))))
