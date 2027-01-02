import sys,re,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sounds import words
from hanzi import HAN
ROOT=glob.glob('1-SOURCES/Text/04-*.md')[0].replace('\\','/'); stem=os.path.basename(ROOT)[:-3]
body=open(ROOT,encoding='utf-8').read().split('---\n',2)[2].strip()
B=[(m[1],b[:m.start()]) for b in re.split(r'\n\s*\n',body) for m in [re.search(r' \^([\d-]+)$',b)]]
EN={'0':"When You, Foremost of Those Who Walk on Two Feet",
'1-1':"""When you, foremost of those who walk on two feet, were born,
you took seven steps upon this great earth
and said, “I am supreme in this world.”
To you, wise even then, I bow.""",
'1-2':"""First you came from Tushita, the land of the gods.
In the king's palace you entered your mother's womb.
In the grove of Lumbini, Sage, you were born.
To the Blessed One, god of gods, I bow.""",
'1-3':"""In the celestial mansion thirty-two nurses attended you.
In the city of the Shakyas you played the games of youth.
In Kapilavastu you took Gopa as your wife.
To you, whose body has no equal in the three realms, I bow.""",
'1-4':"""At the four gates of the city you showed your weariness with the world.
Before the Stupa of Complete Purity you cut off your hair.
On the bank of the Nairanjana you practiced austerities.
To you, free from the faults of the two obscurations, I bow.""",
'1-5':"""In Rajagriha you tamed the mad elephant.
In Vaishali the monkeys offered you honey.
In Magadha, Sage, you became fully enlightened.
To you, ablaze with the wisdom that knows, I bow.""",
'1-6':"""In Varanasi you turned the wheel of Dharma.
In the Jeta Grove you displayed great miracles.
In the town of Kushinagara your mind passed into nirvana.
To you, whose mind is like the sky, I bow.""",
'1-7':"""In this way the Blessed One, lord of the teachings,
is praised in brief for the deeds he performed.
By this virtue, may the conduct of all beings too
become equal to the deeds of the Sugata himself.""",
'1-8':"<small>This is the longer praise of the deeds of our Teacher, said to have been composed by Drigung Kyobpa. According to some sources, the shorter one was composed by Master Pawo.</small>"}
ZH={'0':"兩足之尊您降生之時",
'1-1':"""兩足之尊您降生之時，
於此大地之上行七步，
宣說：「我於此世最殊勝。」
彼時已具智者前頂禮。""",
'1-2':"""最初您從兜率天界來，
於王宮中入住母胎內，
牟尼降生於藍毗尼園，
世尊天中之天前頂禮。""",
'1-3':"""無量宮中三十二母侍，
釋迦城裡嬉戲少年時，
迦毗羅衛迎娶瞿波妃，
三有無等之身前頂禮。""",
'1-4':"""於城四門示現厭離相，
清淨塔前剃落頂上髮，
尼連禪河岸邊修苦行，
遠離二障過失前頂禮。""",
'1-5':"""王舍城中調伏瘋狂象，
毗舍離地猿猴供蜂蜜，
摩揭陀國牟尼現正覺，
了知智慧熾燃前頂禮。""",
'1-6':"""波羅奈斯轉動正法輪，
祇陀園中示現大神變，
拘尸那城心意趣涅槃，
意如虛空之尊前頂禮。""",
'1-7':"""如是教法之主佛世尊，
於其行誼略作此讚頌，
願以此善眾生諸行持，
亦與善逝行誼皆同等。""",
'1-8':"<small>此為讚頌我等導師行誼之廣讚，相傳為直貢覺巴所造；至於略讚，有些典籍說是巴沃阿闍黎所造。</small>"}
def sound(t,zh):
    o=[]
    for l in t.split('\n'):
        w=words(re.sub(r'^# ','',l)); s=' '.join(HAN[x] for x in w) if zh else ' '.join(w)
        o.append(f'<small>{s}</small>' if '<small>' in l else s)
    return '\n'.join(o)
def write(path,fm,get):
    o=[]
    for i,t in B:
        x=get(i,t)
        if i=='0': o.append(f'# {x} ^0')
        else: o+= [f'![[{ROOT}#^{i}]]', f'{x} ^{i}']
    if os.path.exists(path) and '--again' not in sys.argv: sys.exit('exists: '+path)
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'w',encoding='utf-8',newline='\n').write('---\n'+fm+'generation_date: 2027-01-02\nstatus: draft\n---\n\n'+'\n\n'.join(o)+'\n')
for tag,lang,who,D,title in (('en','English','english',EN,EN['0']),('zh','Chinese','chinese',ZH,ZH['0'])):
    scr={'en':'Latn','zh':'Hant'}[tag]
    write(f'3-TRANSFORMATIONS/Translations/{tag}-plain/{stem}-{tag}.md',
f'''title: "{title}"
title_original: "གང་ཚེ་རྐང་གཉིས།"
translator:
language: {lang}
lang_tag: {tag}
{"script: Hant" if tag=="zh" else "script: Latn"}
file_type: translation
transformation_type: translation
track: {tag}-plain
root_text: "{ROOT}"
context_packages: []
approach: "Translated directly from the Tibetan root text, line for line. Existing versions were used only to check the meaning afterwards (see references_consulted); no wording was copied. There are no rails or commentaries in this vault yet, so the meaning has not been checked against the tradition."
references_consulted: ["Gemini drafts in Chinese and French: 3-TRANSFORMATIONS/Translations/Gemini/"]
generated_by: claude-opus-5-6
''',lambda i,t:D[i])
    write(f'3-TRANSFORMATIONS/Transliteration/{tag}-chanting/{stem}-phon-{tag}.md',
f'''title: "{sound(B[0][1],tag=='zh')}"
title_original: "གང་ཚེ་རྐང་གཉིས།"
file_type: transliteration
transformation_type: transliteration
script: {scr}
phonetics_for: {who}
transliteration_of: "{ROOT}"
approach: "Spelled from the Tibetan root text with this vault's own rules (0-INBOX/temp/own-phonetics/). Published phonetics were used only to compare the sounds afterwards (see references_consulted); no spelling was copied."
references_consulted: ["Kagyu Monlam phonetics: 3-TRANSFORMATIONS/Transliteration/{tag}-phonetics/"]
generated_by: claude-opus-5-6
''',lambda i,t:sound(t,tag=='zh'))
