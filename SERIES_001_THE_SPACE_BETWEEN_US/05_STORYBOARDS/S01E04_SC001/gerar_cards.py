import json, os, glob, hashlib, jsonschema
ROOT='/home/user/codex'; SER=ROOT+'/SERIES_001_THE_SPACE_BETWEEN_US'
OUT=SER+'/05_STORYBOARDS/S01E04_SC001/shots'; os.makedirs(OUT,exist_ok=True)
schema=json.load(open(ROOT+'/templates/shot-card.schema.json'))
IMG='06_GENERATED_ASSETS/IMAGES/'
def KF(n):
    v=sorted(glob.glob(SER+'/'+IMG+f'TSBU_S01E04_SC001_SH{n:02d}_KF_V*.png'))
    return v[-1][len(SER)+1:] if v else None
def h(f):
    q=SER+'/'+f
    return hashlib.sha256(open(q,'rb').read()).hexdigest() if os.path.exists(q) else None
CREF=['02_CHARACTERS/CLAIRE_BENNETT/claire-bennett_identity-pack.webp',IMG+'S01E01_SC004_KF-C1_V05.png',IMG+'TSBU_S01E04_SC001_SH04_KF_V01.png']
MREF=['02_CHARACTERS/MAYA_REED/maya-reed_biblia-visual.webp',IMG+'S01E04_LOOK_MAYA_V01.png',IMG+'TSBU_S01E04_SC001_SH09_KF_V01.png']
VC='06_GENERATED_ASSETS/VOICES/claire_bennett_voice-ref_v02.wav'; VM='06_GENERATED_ASSETS/VOICES/maya_reed_voice-ref_v02.wav'
LOC=[IMG+'S01E01_SC002_KF-PLATE-N_V01.png',IMG+'S01E01_SC002_KF-PLATE-S_V01.png',IMG+'TSBU_S01E04_SC001_SH01_KF_V01.png']
AX="Claire's kitchen, Saturday morning: cool clear light through the floor-to-ceiling windows, the HIGH-floor skyline; amber glass pendants OFF; no candles lit; the bowl of GREEN apples; Claire's cream mug. Axis: Claire LEFT of frame, Maya RIGHT, across the marble island"
CC='Claire L8: black silk pajamas with white piping; hair loose and a little messy with the curtain bangs, never copper; BROWN eyes; NO lipstick; hoops; silver-case white-dial watch with black leather strap on her LEFT wrist; NO rings, no necklace'
MC='Maya L6: running clothes never run in (black leggings, olive running jacket over grey tee, spotless white shoes); curly chin-length hair loose, NO clip (V154); green eyes; freckles; hoops; white-dial watch with brown leather strap and a plain gold ring on her LEFT hand; the white RIVERTON BAKERY paper bag WITHOUT handles'
CL=lambda e:{'character_id':'CHR-CLAIRE','look_id':'L8','expression_ids':e}
MY=lambda e:{'character_id':'CHR-MAYA','look_id':'L6','expression_ids':e}
def D(who,line,dl,p=0.3,on=True): return [{'character':who,'line':line,'delivery':dl,'pause_before_s':p,'on_screen':on}]
def card(n,dur,kf,framing,camera,lens,action,emotion,gaze,intent,prompt,chars,dialogue=None,sfx='',forbid=None,reaction=None,cont=None):
    ids=[c['character_id'] for c in chars]
    refs=(CREF if 'CHR-CLAIRE' in ids else [])+(MREF if 'CHR-MAYA' in ids else [])
    voices=sorted({VC if d['character']=='CLAIRE' else VM for d in (dialogue or [])})
    c=['VERSION: COMMON (N53)',AX]+([CC] if 'CHR-CLAIRE' in ids else [])+([MC] if 'CHR-MAYA' in ids else [])+(cont or [])
    first=kf if isinstance(kf,str) else KF(kf)
    return {'shot_id':f'S01E04_SC001_SH{n:02d}','scene_id':'S01E04_SC001','revision':'V01','status':'approved',
     'owner':{'creative':'Evelin','technical':'Pedro'},
     'approval':{'creative':{'by':'Evelin','date':'2026-12-02','decision':'N69'},'technical':{'by':None,'date':None}},
     'direction':{'intent':intent,'action':action,'dialogue':dialogue or [],'emotion':emotion,'tears_level':0,'gaze':gaze,'camera':camera,'framing':framing,'lens_reference':lens,'duration_s':dur,'reaction_of':reaction,'continuity':c,
       'sound':{'dialogue':'; '.join(f"{d['character']}: {d['line']}" for d in (dialogue or [])) or 'none','ambience':'The kitchen in the morning; the city far away through the windows','sfx':sfx,'music':'none (no music in this scene)'},
       'neutral_prompt':prompt,'forbidden':(forbid or [])+['music','tears','Claire smiling openly'],'characters':chars},
     'assets':{'first_frame':first,'last_frame':None,'character_refs':refs,'voice_refs':voices,'location_refs':LOC,'asset_hashes':{}},
     'execution':{k:None for k in ['engine','checkpoint','precision','workflow_id','prompt','seed','fps','resolution','duration','take_id']},
     'post':{'restoration':None,'color_transform':None,'audio_stems':[],'edit_in':None,'edit_out':None},
     'audit':{k:None for k in ['license_id','gpu','runtime','cost','output_hash','qc_status','approval_date']}}
S=[
card(1,4,1,'Wide of the kitchen','static','35mm','Saturday light on the marble; Claire at the island in pajamas, coffee, the phone face down; her chin on her hand','Alone with the phone','Down','The morning after she wrote','Static wide of the kitchen: Claire alone at the island in her black silk pajamas, chin on her left hand, the cream mug in front of her, the phone face down beside it; the bowl of green apples; cool morning light.',[CL(['EXP-C-53'])],sfx='The city, far away'),
card(2,3,2,'Insert: her hand turns the phone over','static','100mm macro','—','—','—','She looks again','Static macro: Claire\'s left hand (silver watch, black sleeve with white piping, no rings) turning the black phone over on the light marble; the cream mug edge in soft focus.',[CL([])],sfx='Glass on marble'),
card(3,3,3,'Insert: the screen','static','100mm macro',"Yesterday's thread; she types, deletes, types",'—','—','Pretending it is about work','Static macro of the phone on the marble: the thread with "Olivia" (received "Love you too, baby. I\'ll be home in 8 minutes"; sent "You kept them."; received "So did you."); in the text field: "The commission wants" and the cursor. On-screen text EXACT (V152); 10:27.',[CL([])],sfx='Keyboard taps',forbid=['misspelled on-screen text']),
card(4,3,4,'Claire close','static','85mm','Eyes on the phone; thumb still','Alone with the phone, unsettled','Down at the phone','She cannot find the words','Static close-up: Claire looking down at the phone in her right hand, her left hand at her cheek, cool window light on her face; no smile.',[CL(['EXP-C-53'])]),
card(5,3,5,'The entrance, through the door','light handheld','50mm','The key turns; Maya walks in with the bakery bag and her keys, mid-sentence','Fond irony','Toward the kitchen','She has her own key (N64)','Light handheld medium shot at the entrance (round brass mirror, red branches, dark console, lamp off): the dark front door open, Maya stepping in with the RIVERTON BAKERY bag and her keys, mid-sentence, amused.',[MY(['EXP-M-06'])],dialogue=D('MAYA',"I brought bagels and I'm not running, so don't ask.",'fast, cheerful, off screen as she comes in',0.3,False),sfx='Key in the lock; the door; her sneakers'),
card(6,2,2,'Insert (= SH02): her hand flips the phone face down','static','100mm macro','One second too late','—','—','Caught','Static macro, same as SH02 in reverse: Claire\'s hand flips the phone face down on the marble, a beat too late.',[CL([])],sfx='Glass on marble'),
card(7,3,7,'Maya, medium, stopping','light handheld','50mm','She looks at the phone; looks at Claire','Deadpan','Down at the phone, then at Claire (left)','She knows','Light handheld medium shot at the end of the island: Maya stops short, the folded bakery bag in her hand, looks down at the phone, then at her friend; deadpan.',[MY(['EXP-M-05'])],dialogue=D('MAYA','You texted her.','flat, not a question')),
card(8,2,8,'Claire close','static','85mm','Dry in the face','Dry sarcasm','At Maya (right)','Denial as a fact','Static close-up: Claire looks up from the phone toward Maya (right of frame), the phone lowered; dry face, eyebrows level; caught but not admitting anything.',[CL(['EXP-C-07'])],dialogue=D('CLAIRE','It was about negatives.','dry, quick, level')),
card(9,3,9,'Maya close','light handheld','85mm','She sits across the island, chin on her hand, waiting','Complicit','At Claire (left)','She waits for the confession','Light handheld close-up: Maya on a stool across the island, chin on her hand, looking at Claire (left of frame) with a knowing half-smile.',[MY(['EXP-M-13'])],dialogue=D('MAYA',"It's always about negatives.",'warm, amused, slow')),
card(10,4,8,'Claire close (= SH08)','static','85mm','She reads the message in her meeting voice','The formal rule','Down at the phone','The pretext, out loud','Static close-up (= SH08): Claire reads from the phone, without breathing, in a meeting voice.',[CL(['EXP-C-05'])],dialogue=D('CLAIRE',"Good morning. Regarding the landmarks commission's request for documentation of the original window frames—",'formal, fast, no breath, deadpan')),
card(11,2,9,'= SH09','light handheld','85mm','She cuts in','Deadpan','At Claire','—','Light handheld close-up (= SH09): Maya cuts in.',[MY(['EXP-M-05'])],dialogue=D('MAYA','No.','flat, instant',0.0),reaction='S01E04_SC001_SH10'),
card(12,3,8,'= SH10','static','85mm','She goes on, impassive','The formal rule','Down at the phone','—','Static close-up (= SH08): Claire keeps reading, impassive.',[CL(['EXP-C-05'])],dialogue=D('CLAIRE','—it would be advisable to confirm the 1928 profiles against a second, independent—','formal, unbroken',0.0)),
card(13,3,9,'= SH09','light handheld','85mm','—','Fond irony','At Claire','—',"Light handheld close-up (= SH09): Maya, patient, ironic.",[MY(['EXP-M-06'])],dialogue=D('MAYA',"Claire. It's Saturday. Nobody advises on a Saturday.",'patient, a beat between each sentence',0.0)),
card(14,4,14,'Both, the island between them','static','50mm','Claire deletes half and reads what is left','Embarrassment; complicit','Claire at the phone; Maya at Claire','The real message','Static medium two-shot across the island: Claire (left) reading her phone with a dry face; Maya (right) watching her with her chin on her hand; the bakery bag, the cream mug and the green apples between them. Claire\'s watch is on her LEFT wrist (hidden here): never on the right.',[CL(['EXP-C-14']),MY(['EXP-M-13'])],dialogue=D('CLAIRE','The commission wants the 1928 frames confirmed against a second source. Do you have one?','plainer, a little quieter')),
card(15,2,9,'= SH09','light handheld','85mm','—','Deadpan','At Claire','—','Light handheld close-up (= SH09): Maya, deadpan verdict.',[MY(['EXP-M-05'])],dialogue=D('MAYA','Better. Still a cover letter.','deadpan')),
card(16,3,16,'Insert: the screen, sent','static','100mm macro','"Delivered"','—','—','Sent','Static macro (same phone, angle, marble and mug as SH03): the new sent bubble "The commission wants the 1928 frames confirmed against a second source. Do you have one?", "Delivered" under it, the text field empty. On-screen text EXACT (V152).',[CL([])],sfx='The send sound',forbid=['misspelled on-screen text']),
card(17,3,17,"Insert: Maya's hands tearing a bagel",'static','100mm macro','She hands half to Claire','—','—','Care, without words','Static macro: Maya\'s hands (watch and plain gold ring on her LEFT hand, freckles) tearing an everything bagel in two above the open RIVERTON BAKERY bag; one half held out to the left.',[MY([])],sfx='Paper; the bagel tearing'),
card(18,4,18,'Maya close','static','85mm','No joke in her voice. A real pause before','Protective; serious','Straight at Claire (left)','The only serious sentence of the scene','Static close-up: Maya sitting up, forearms on the marble, the smile gone, looking straight at Claire (left of frame); serious, protective.',[MY(['EXP-M-14','EXP-M-20'])],dialogue=D('MAYA',"Just don't disappear on me when she disappears on you.",'quiet, no joke, slow (~2 words/s)',2.0),forbid=['smiling'],cont=['The only shot of Maya with a locked-off camera (the joke dies, she stops moving)']),
card(19,4,19,'Claire close','static','85mm','She looks at Maya. Pause. The mask goes back on','Putting the mask back on','At Maya (right)','She will not admit the fear','Static close-up (from SH08): Claire looking at Maya, the dry joke gone, one beat of honesty, then the composure coming back; lips closed until she speaks.',[CL(['EXP-C-06'])],dialogue=D('CLAIRE',"She's not going anywhere. She has a film to finish.",'even, controlled, a pause first',1.5),reaction='S01E04_SC001_SH18',cont=['Reaction shot (V71): the shot starts before Claire speaks']),
card(20,3,20,'Maya, medium, getting up with the coffee','light handheld','50mm',"She takes Claire's coffee",'The smile that escapes','Back over her shoulder at Claire (left)','The joke comes back on the way out','Light handheld medium shot: Maya, leaving toward the right, glances back over her shoulder to the LEFT at Claire, holding Claire\'s cream mug in both hands; a small smile escaping.',[MY(['EXP-M-16'])],dialogue=D('MAYA',"That's what I'm afraid of.",'light, almost tossed off')),
card(21,3,21,'Both looking at the phone buzzing on the marble','static','50mm','It buzzes; both look. → CUT TO','Embarrassment; real surprise','Both down at the phone','She answered','Static medium two-shot (= SH14): the phone lying on the marble between them lights up and buzzes; both look down at it at the same time: Claire caught, Maya surprised. The notification stays unreadable.',[CL(['EXP-C-14']),MY(['EXP-M-23'])],sfx='The phone vibrating on marble',cont=['The vibration is in the video and the sound only: no drawn vibration lines']),
]
for c in S:
    a=c['assets']; fs=a['character_refs']+a['voice_refs']+a['location_refs']
    assert all(h(f) for f in fs), [f for f in fs if not h(f)]
    assert h(a['first_frame']), a['first_frame']
    a['asset_hashes']={f:h(f) for f in [a['first_frame'],a['last_frame']]+fs if f and h(f)}
    jsonschema.validate(c,schema)
    json.dump(c,open(f"{OUT}/TSBU_S01E04_SC001_SH{c['shot_id'][-2:]}_CARD_V01.json",'w'),indent=2,ensure_ascii=False)
print(len(S),'cards valid; total',sum(c['direction']['duration_s'] for c in S),'s')
