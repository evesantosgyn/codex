import json, os, glob, hashlib, jsonschema
ROOT='/home/user/codex'; SER=ROOT+'/SERIES_001_THE_SPACE_BETWEEN_US'
OUT=SER+'/05_STORYBOARDS/S01E03_SC008/shots'; os.makedirs(OUT,exist_ok=True)
schema=json.load(open(ROOT+'/templates/shot-card.schema.json'))
IMG='06_GENERATED_ASSETS/IMAGES/'
def KF(n):
    # a versão aprovada mais recente; enquanto não houver, aponta para a V01 a gerar
    v=sorted(glob.glob(SER+'/'+IMG+f'TSBU_S01E03_SC008_SH{n:02d}_KF_V*.png'))
    return v[-1][len(SER)+1:] if v else IMG+f'TSBU_S01E03_SC008_SH{n:02d}_KF_V01.png'
def h(f):
    q=SER+'/'+f
    return hashlib.sha256(open(q,'rb').read()).hexdigest() if os.path.exists(q) else None
JREF=['02_CHARACTERS/JUNE_PARK/june-park_identity-pack.webp',IMG+'S01E03_LOOK_JUNE_V01.png',IMG+'TSBU_S01E03_SC005_SH05_KF_V01.png',IMG+'S01E01_SC009_KF-J1_V01.png']
OREF=['02_CHARACTERS/OLIVIA_HAYES/olivia_ref-SC003_KF-O1.png',IMG+'S01E03_LOOK_OLIVIA_V01.png',IMG+'TSBU_S01E03_SC007_SH04_KF_V02.png']
LOC=['03_LOCATIONS/VAN_PRODUCAO/van_prancha.png',IMG+'S01E02_SC008_KF-VAN-WS_V01.png',IMG+'TSBU_S01E03_SC007_SH01_KF_V01.png']
JC='June L5: straight dark-brown-to-black hair loose at the collarbone, dark brown eyes, burgundy chunky knit sweater, the caramel overcoat of the night, white-dial watch with a dark strap on her LEFT wrist; NEVER olive green'
OC="Olivia L1: messy dark-blond bun, green-hazel eyes, ONE beauty mark below her lower lip on her left side, the long olive-green wool coat, olive shirt, no watch, one thin gold ring; the closed metal box with luggage stickers (LISBON, DETROIT, MANILA) on her lap"
AX='Axis: production van, left-hand drive: June in the driver seat (left of frame from behind), Olivia in the passenger seat (right); June looks right toward Olivia; Olivia looks DOWN at the box, never out of the window'
ROOM="Night, the van parked in front of the dark old factory, engine off; rain just beginning on the windshield (drops, not yet a sheet); cold street light, faces half in shadow, the faint glow of a laptop on the bench behind. From SH11 on, the dashboard lights are on, a low warm glow on both faces."
JN=lambda e:{'character_id':'CHR-JUNE','look_id':'L5','expression_ids':e}
OL=lambda e:{'character_id':'CHR-OLIVIA','look_id':'L1','expression_ids':e}
def card(n,dur,kf,framing,camera,lens,action,emotion,gaze,intent,prompt,chars,dialogue=None,sfx='',forbid=None,reaction=None,last=None,cont=None):
    ids=[c['character_id'] for c in chars]
    refs=(JREF if 'CHR-JUNE' in ids else [])+(OREF if 'CHR-OLIVIA' in ids else [])
    c=[AX]+([JC] if 'CHR-JUNE' in ids else [])+([OC] if 'CHR-OLIVIA' in ids else [])+(cont or [])
    first=kf if isinstance(kf,str) else KF(kf)
    return {'shot_id':f'S01E03_SC008_SH{n:02d}','scene_id':'S01E03_SC008','revision':'V01','status':'approved',
     'owner':{'creative':'Evelin','technical':'Pedro'},
     'approval':{'creative':{'by':'Evelin','date':'2026-11-30','decision':'N51'},'technical':{'by':None,'date':None}},
     'direction':{'intent':intent,'action':action,'dialogue':dialogue or [],'emotion':emotion,'tears_level':0,'gaze':gaze,'camera':camera,'framing':framing,'lens_reference':lens,'duration_s':dur,'reaction_of':reaction,'continuity':c,
       'sound':{'dialogue':'; '.join(f"{d['character']}: {d['line']}" for d in (dialogue or [])) or 'none','ambience':'The parked van; the muffled street; rain starting on the roof and glass, growing','sfx':sfx,'music':''},
       'neutral_prompt':prompt+' '+ROOM,'forbidden':(forbid or [])+['music','tears','jokes or deadpan comedy','Olivia looking out of the window'],'characters':chars},
     'assets':{'first_frame':first,'last_frame':last,'character_refs':refs,'voice_refs':[],'location_refs':LOC,'asset_hashes':{}},
     'execution':{k:None for k in ['engine','checkpoint','precision','workflow_id','prompt','seed','fps','resolution','duration','take_id']},
     'post':{'restoration':None,'color_transform':None,'audio_stems':[],'edit_in':None,'edit_out':None},
     'audit':{k:None for k in ['license_id','gpu','runtime','cost','output_hash','qc_status','approval_date']}}
D=lambda who,line,dl,p:[{'character':who,'line':line,'delivery':dl,'pause_before_s':p,'on_screen':True}]
S=[
card(1,4,1,'Wide from behind the front seats','light handheld','24mm','June at the wheel, engine off; Olivia with the box on her lap; the dark street and the factory through the windshield','Quiet','Ahead','The two of them, after','Subtle handheld wide from behind the front seats: June at the wheel in her caramel overcoat, Olivia in the passenger seat in her long olive coat with the closed metal box on her lap; through the windshield the dark street and the old factory; the first raindrops on the glass.',[JN(['EXP-J-20']),OL(['EXP-O-20'])],sfx='Rain beginning'),
card(2,3,2,'The windshield','static','100mm macro','The first raindrops on the glass; street lights blurred','—','—','The night closing in','Static macro: the first raindrops landing on the windshield of the van at night, street lights blurred into warm discs behind them.',[],sfx='Drops on glass and roof'),
card(3,3,3,'Olivia close','light handheld','50mm','She looks at the box on her lap, hands on the lid; still','Relief, not sadness','Down at the box','She has put something down','Subtle handheld close-up: Olivia in the passenger seat looks down at the closed metal box on her lap, both hands resting on the lid; calm, almost relieved.',[OL(['EXP-O-20'])]),
card(4,3,4,'June close, in profile to the road','light handheld','50mm','Eyes on the road, hands on the wheel; she does not start the van','Serious, no joke','Ahead, at the road','She already knows','Subtle handheld close-up: June at the wheel, in profile, eyes on the dark wet street, hands on the wheel; serious, no irony.',[JN(['EXP-J-20'])],reaction='SH07'),
card(5,2,4,'= SH04','light handheld','50mm','Without taking her eyes off the road','A short, flat diagnosis','Ahead','She names it','Subtle handheld close-up: June, eyes on the road, says quietly: "You left one."',[JN(['EXP-J-07'])],dialogue=D('JUNE','You left one.','low, flat, not accusing, not a joke',1.0)),
card(6,2,3,'= SH03','light handheld','50mm','The pause','Relief','Down at the box','—','Subtle handheld close-up: Olivia keeps looking at the box; a beat.',[OL(['EXP-O-20'])]),
card(7,2,3,'= SH03','light handheld','50mm','Without lifting her eyes from the box','No defense','Down at the box','She admits it','Subtle handheld close-up: Olivia, eyes on the box, says simply: "I know."',[OL(['EXP-O-20'])],dialogue=D('OLIVIA','I know.','simple, no defense, ~2 words/s; a long breath out after',1.5)),
card(8,3,8,'June close, turned to Olivia','light handheld','50mm','She turns her head and looks at her friend','A rare warmth in her eyes, no smile','Right, at Olivia','She sees it','Subtle handheld close-up: June turns her head to the right and looks at her friend; a rare warmth in her eyes, no smile.',[JN(['EXP-J-11'])],forbid=['smiling']),
card(9,3,9,"Over June's shoulder",'light handheld','50mm','Olivia looks at the box: not sad; like someone who has finally put something down. A long breath out','Relief','Down at the box','It was on purpose','Subtle handheld over June\'s soft shoulder: Olivia looks down at the box on her lap and breathes out slowly, calm.',[JN([]),OL(['EXP-O-20'])]),
card(10,2,8,'= SH08','light handheld','50mm','June understands: it was not an accident. A tiny nod','Warmth','At Olivia','She is glad','Subtle handheld close-up: June, looking at her friend, gives the smallest nod.',[JN(['EXP-J-11'])],forbid=['smiling']),
card(11,2,11,'The key in the ignition','static','100mm macro','June\'s hand turns the key; the dashboard lights up','—','—','Going home','Static macro: June\'s hand in a caramel coat sleeve turns the key in the ignition; the dashboard lights glow on.',[JN([])],sfx='The key; the engine starts'),
card(12,4,12,'From outside, through the wet windshield','static','35mm','Both in the warm dashboard glow; rain running down the glass','Quiet together','June ahead, Olivia down','Together, after','Static from outside the van, through the rain-streaked windshield: June at the wheel and Olivia with the box on her lap, both lit by the warm dashboard glow; rain running down the glass. → CUT TO.',[JN(['EXP-J-11']),OL(['EXP-O-20'])],sfx='Rain; the engine idling'),
]
for c in S:
    a=c['assets']; fs=a['character_refs']+a['voice_refs']+a['location_refs']
    assert all(h(f) for f in fs), [f for f in fs if not h(f)]
    a['asset_hashes']={f:h(f) for f in [a['first_frame'],a['last_frame']]+fs if f and h(f)}
    jsonschema.validate(c,schema)
    json.dump(c,open(f"{OUT}/TSBU_S01E03_SC008_SH{c['shot_id'][-2:]}_CARD_V01.json",'w'),indent=2,ensure_ascii=False)
print(len(S),'cards valid; total',sum(c['direction']['duration_s'] for c in S),'s')
