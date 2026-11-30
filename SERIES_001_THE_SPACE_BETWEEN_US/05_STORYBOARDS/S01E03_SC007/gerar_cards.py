import json, os, glob, hashlib, jsonschema
ROOT='/home/user/codex'; SER=ROOT+'/SERIES_001_THE_SPACE_BETWEEN_US'
OUT=SER+'/05_STORYBOARDS/S01E03_SC007/shots'; os.makedirs(OUT,exist_ok=True)
schema=json.load(open(ROOT+'/templates/shot-card.schema.json'))
IMG='06_GENERATED_ASSETS/IMAGES/'
def KF(n):
    # a versão aprovada mais recente; enquanto não houver, aponta para a V01 a gerar
    v=sorted(glob.glob(SER+'/'+IMG+f'TSBU_S01E03_SC007_SH{n:02d}_KF_V*.png'))
    return v[-1][len(SER)+1:] if v else IMG+f'TSBU_S01E03_SC007_SH{n:02d}_KF_V01.png'
def h(f):
    q=SER+'/'+f
    return hashlib.sha256(open(q,'rb').read()).hexdigest() if os.path.exists(q) else None
CREF=['02_CHARACTERS/CLAIRE_BENNETT/claire-bennett_identity-pack.webp',IMG+'S01E03_LOOK_CLAIRE_V01.png',IMG+'TSBU_S01E03_SC006_SH16_KF_V02.png']
OREF=['02_CHARACTERS/OLIVIA_HAYES/olivia_ref-SC003_KF-O1.png',IMG+'S01E03_LOOK_OLIVIA_V01.png',IMG+'TSBU_S01E03_SC006_SH04_KF_V01.png',IMG+'S01E01_SC003_KF-O1_V01.png']
LOC=['03_LOCATIONS/FABRICA_RESTAURACAO/fabrica_ref-escritorio-capataz.png',IMG+'TSBU_S01E03_SC006_SH01_KF_V03.png',IMG+'TSBU_S01E03_SC006_SH15_KF_V02.png']
CC='Claire L7: dark-brown hair with curtain bangs (never copper), brown eyes, dark-red silk blouse, silver-case white-dial watch on her LEFT wrist, ONE dark-red pendant, NO rings; the charcoal wool coat is on the wooden chair until SH13, then she wears it'
OC="Olivia L1: messy dark-blond bun, green-hazel eyes, olive shirt, ONE beauty mark below her lower lip on her left side, no watch, one thin gold ring on her right hand; she puts on the long olive-green wool coat (from the pilot) in SH02"
AX='Axis: Claire LEFT of the light table (back to the glass partition), Olivia RIGHT; the office door is a glass door in the partition, at the right end; Claire looks right and back to see it'
ROOM="Night in the foreman's office, right after the touch: the sconce is OFF; the only light is the glowing light table from below, amber through the orange negative bases; beyond the black-framed glass partition the empty factory hall is dark blue with one work light on the floor. Until SH15 the light table is on; from SH16 it is off."
STRIP='The last strip: a 120 color negative, square frames, orange base, NO sprocket holes, dark unreadable frames (a head on a pillow), the same strip as SC006 SH27-SH31.'
CL=lambda e:{'character_id':'CHR-CLAIRE','look_id':'L7','expression_ids':e}
OL=lambda e:{'character_id':'CHR-OLIVIA','look_id':'L1','expression_ids':e}
def card(n,dur,kf,framing,camera,lens,action,emotion,gaze,intent,prompt,chars,dialogue=None,sfx='',forbid=None,reaction=None,last=None,cont=None):
    ids=[c['character_id'] for c in chars]
    refs=(CREF if 'CHR-CLAIRE' in ids else [])+(OREF if 'CHR-OLIVIA' in ids else [])
    c=[AX]+([CC] if 'CHR-CLAIRE' in ids else [])+([OC] if 'CHR-OLIVIA' in ids else [])+(cont or [])
    first=kf if isinstance(kf,str) else KF(kf)
    return {'shot_id':f'S01E03_SC007_SH{n:02d}','scene_id':'S01E03_SC007','revision':'V01','status':'approved',
     'owner':{'creative':'Evelin','technical':'Pedro'},
     'approval':{'creative':{'by':'Evelin','date':'2026-11-30','decision':'N50'},'technical':{'by':None,'date':None}},
     'direction':{'intent':intent,'action':action,'dialogue':dialogue or [],'emotion':emotion,'tears_level':0,'gaze':gaze,'camera':camera,'framing':framing,'lens_reference':lens,'duration_s':dur,'reaction_of':reaction,'continuity':c,
       'sound':{'dialogue':'; '.join(f"{d['character']}: {d['line']}" for d in (dialogue or [])) or 'none','ambience':'Office at night; the empty hall muffled beyond the glass; the light-table hum until SH15','sfx':sfx,'music':''},
       'neutral_prompt':prompt+' '+ROOM,'forbidden':(forbid or [])+['the sconce lit','music','Olivia looking at the strip'],'characters':chars},
     'assets':{'first_frame':first,'last_frame':last,'character_refs':refs,'voice_refs':[],'location_refs':LOC,'asset_hashes':{}},
     'execution':{k:None for k in ['engine','checkpoint','precision','workflow_id','prompt','seed','fps','resolution','duration','take_id']},
     'post':{'restoration':None,'color_transform':None,'audio_stems':[],'edit_in':None,'edit_out':None},
     'audit':{k:None for k in ['license_id','gpu','runtime','cost','output_hash','qc_status','approval_date']}}
S=[
card(1,3,1,"Olivia's hands on the metal box, from above",'static','50mm','She closes the lid and fastens the latch','—','—','The work is over','Static top-down insert: Olivia\'s hands (thin gold ring, no watch, olive cuff) closing the lid of the worn metal box with luggage stickers and fastening the latch.',[OL([])],sfx='The latch clicks'),
card(2,3,2,'Olivia, medium, standing by the table','light handheld','50mm','She puts on her long olive wool coat, eyes down; she does not look at Claire or at the strip','The loss already in her face','Down','She is leaving it behind','Subtle handheld: Olivia stands by the glowing light table and puts on her long olive-green wool coat, eyes lowered, lit from below in amber.',[OL(['EXP-O-19'])],sfx='Coat fabric',forbid=['looking at the strip','looking at Claire']),
card(3,3,'06_GENERATED_ASSETS/IMAGES/TSBU_S01E03_SC006_SH29_KF_V03.png','Claire close','static','85mm','Still, eyes on the table where their hands were','Suspended after the touch','Down','She cannot move yet','Static close-up: Claire perfectly still, eyes lowered to the glass where their hands were.',[CL(['EXP-C-21'])],forbid=['tears','smiling']),
card(4,2,4,'Olivia at the glass door, the box under her arm','light handheld','50mm','She stops at the door, her hand on the frame','—','Ahead','One last moment','Subtle handheld: Olivia stops at the glass door in the partition, the metal box under her arm, her hand on the black frame.',[OL(['EXP-O-19'])]),
card(5,3,4,'= SH04','light handheld','50mm','She turns her head over her shoulder; a breath; softly','Tenderness she did not say before','Back at Claire','The goodbye that mirrors EP02','Subtle handheld: Olivia turns her head over her shoulder toward Claire, breathes, and says softly: "Goodnight, Claire."',[OL(['EXP-O-14'])],dialogue=[{'character':'OLIVIA','line':'Goodnight, Claire.','delivery':'soft, a breath before, ~2 words/s; tender, not sad','pause_before_s':1.5,'on_screen':True}],forbid=['looking at the strip']),
card(6,2,6,'Claire close, eyes toward the door','static','85mm','She lifts her eyes to the door. She does not answer','Level 1: eyes glistening','Right, toward the door','She lets her go','Static close-up: Claire lifts her eyes to the right, toward the door; eyes glistening, no tear; she does not speak.',[CL(['EXP-C-25'])],reaction='SH05',forbid=['answering','tears']),
card(7,4,7,"Through the partition, Claire's shoulder soft in the foreground",'static','35mm','Olivia crosses the dark hall, small, toward the work light, and disappears','—','—','She is gone','Static: from inside the office, past Claire\'s soft shoulder, through the black-framed glass: Olivia in her long coat, the box under her arm, walks away across the dark blue hall toward the single work light and out of frame.',[CL([]),OL([])],sfx='Footsteps fading in the hall'),
card(8,3,8,'Claire alone, at table height','static','35mm',"The light table still on; Olivia's side empty",'Alone, the armor off','Down','Alone with it','Static at table height: Claire alone at the glowing light table, Olivia\'s place empty across from her.',[CL(['EXP-C-27'])]),
card(9,3,9,'The strip on the glowing glass, from above','static','100mm macro',"Where Olivia's hand was: the last strip. Out of its sleeve, out of the box",'—','—','She left one','Static top-down macro: the last strip alone on the glowing glass, no hands. '+STRIP,[],sfx='Only the hum'),
card(10,2,6,'= SH06','static','85mm','She looks at the door again','Doubt','Right, toward the door','Was it on purpose?','Static close-up: Claire looks toward the door again, a small frown of doubt.',[CL(['EXP-C-37'])]),
card(11,2,11,'Claire close, looking down at the strip','static','85mm','She looks at the strip','Longing, not hurt','Down, at the strip','She decides','Static close-up: Claire looks down at the strip on the glowing glass, eyes soft and far away, lit from below.',[CL(['EXP-C-20'])]),
card(12,3,12,'Hands and strip','static','100mm macro','Her fingertips lift the strip by its edges, the way Olivia taught her','—','—','She keeps it','Static macro: Claire\'s fingertips (silver-case watch on the left wrist, no rings) lift the strip by its edges from the glowing glass. '+STRIP,[CL([])],sfx='A breath'),
card(13,3,13,'Claire standing by the chair','static','50mm','She takes the charcoal coat from the wooden chair and puts it on, the strip between her fingers','Composed again','Down','She takes it with her','Static medium: Claire, standing, takes the long charcoal wool coat off the back of the wooden chair and puts it on, the strip held carefully between her fingers.',[CL(['EXP-C-06'])],sfx='Wool'),
card(14,3,14,'The chest, the coat lining','static','100mm macro','She opens one side of the coat and slides the strip into the inside pocket, over her heart','—','—','Kept close','Static macro: Claire\'s hand opens one side of the charcoal coat and slides the strip into the inside pocket of the lining, over her chest.',[CL([])],sfx='The lining'),
card(15,2,15,'Finger on the light-table switch','static','100mm macro','She presses the switch','—','—','The end of the light','Static macro: Claire\'s finger presses the switch on the side of the light table; the glow goes out.',[CL([])],sfx='The click; the hum stops'),
card(16,3,16,'= SH11, in the dark','static','85mm','The light from below goes out; her face sinks into the faint blue of the hall','Alone, the armor off','Down','Darkness','Static close-up: the light table is off; Claire\'s face almost in darkness, only the faint blue from the hall on one side; perfectly still.',[CL(['EXP-C-27'])],sfx='Silence'),
card(17,4,17,'From the dark hall, through the glass (= SC006 SH01)','static','24mm',"The office's island of light is gone; only the work light remains",'—','—','The warm place goes dark','Static wide from the dark blue factory hall: through the black-framed glass partition the office is now dark, no warm light at all; only the single work light on the floor of the hall. → CUT TO.',[],sfx='Silence; the hall'),
]
for c in S:
    a=c['assets']; fs=a['character_refs']+a['voice_refs']+a['location_refs']
    assert all(h(f) for f in fs), [f for f in fs if not h(f)]
    a['asset_hashes']={f:h(f) for f in [a['first_frame'],a['last_frame']]+fs if f and h(f)}
    jsonschema.validate(c,schema)
    json.dump(c,open(f"{OUT}/TSBU_S01E03_SC007_SH{c['shot_id'][-2:]}_CARD_V01.json",'w'),indent=2,ensure_ascii=False)
print(len(S),'cards valid; total',sum(c['direction']['duration_s'] for c in S),'s')
