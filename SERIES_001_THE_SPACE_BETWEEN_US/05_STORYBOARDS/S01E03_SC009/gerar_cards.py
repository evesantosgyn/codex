import json, os, glob, hashlib, jsonschema
ROOT='/home/user/codex'; SER=ROOT+'/SERIES_001_THE_SPACE_BETWEEN_US'
OUT=SER+'/05_STORYBOARDS/S01E03_SC009/shots'; os.makedirs(OUT,exist_ok=True)
schema=json.load(open(ROOT+'/templates/shot-card.schema.json'))
IMG='06_GENERATED_ASSETS/IMAGES/'
def KF(n):
    # a versão aprovada mais recente; enquanto não houver, aponta para a V01 a gerar
    v=sorted(glob.glob(SER+'/'+IMG+f'TSBU_S01E03_SC009_SH{n:02d}_KF_V*.png'))
    return v[-1][len(SER)+1:] if v else IMG+f'TSBU_S01E03_SC009_SH{n:02d}_KF_V01.png'
def h(f):
    q=SER+'/'+f
    return hashlib.sha256(open(q,'rb').read()).hexdigest() if os.path.exists(q) else None
CREF=['02_CHARACTERS/CLAIRE_BENNETT/claire-bennett_identity-pack.webp',IMG+'S01E03_LOOK_CLAIRE_V01.png',IMG+'TSBU_S01E03_SC006_SH16_KF_V02.png',IMG+'TSBU_S01E03_SC007_SH13_KF_V01.png']
JREF=['02_CHARACTERS/JUNE_PARK/june-park_identity-pack.webp',IMG+'S01E03_LOOK_JUNE_V01.png',IMG+'TSBU_S01E03_SC008_SH08_KF_V02.png']
OREF=['02_CHARACTERS/OLIVIA_HAYES/olivia_ref-SC003_KF-O1.png',IMG+'S01E03_LOOK_OLIVIA_V01.png',IMG+'TSBU_S01E03_SC008_SH03_KF_V01.png']
LOC=[IMG+'S01E02_SC009_KF-STUDY-WS_V01.png',IMG+'S01E02_SC009_KF-WALL_V02.png','03_LOCATIONS/VAN_PRODUCAO/van_prancha.png',IMG+'TSBU_S01E03_SC008_SH01_KF_V02.png']
CC='Claire L7 STILL WEARING the long charcoal wool coat (she went straight to the study); dark-red silk blouse; dark-brown hair with curtain bangs, the ends slightly damp from the rain; brown eyes; silver-case white-dial watch on her LEFT wrist; ONE dark-red pendant; NO rings'
JC='June L5: straight dark-brown-to-black hair loose at the collarbone, caramel overcoat over burgundy sweater, white-dial watch on her LEFT wrist; NEVER olive green'
OC="Olivia L1: messy dark-blond bun, ONE beauty mark below her lower lip on her left side, the long olive-green wool coat, no watch, thin gold rings; the closed metal box with luggage stickers on her lap"
AX='Crosscut: Claire alone in her study at night (iMac, warm desk lamp, photo wall behind her on the left; no window, the rain only as sound) <-> Olivia and June in the parked van in front of the dark factory (June at the wheel, Olivia in the passenger seat, rain on the glass, dashboard on)'
ROOM="Night. Study: the cool white light of the iMac screen and a warm desk lamp; the photo wall in half-darkness. Van: rain on the glass, the low warm dashboard glow, the cold light of a phone on Olivia's face. All on-screen text in English, exactly as written, generated in the image (V87). The old message is from OLIVIA, legible: 'Love you too, baby. I'll be home in 8 minutes' (N52)."
CL=lambda e:{'character_id':'CHR-CLAIRE','look_id':'L7','expression_ids':e}
JN=lambda e:{'character_id':'CHR-JUNE','look_id':'L5','expression_ids':e}
OL=lambda e:{'character_id':'CHR-OLIVIA','look_id':'L1','expression_ids':e}
def card(n,dur,kf,framing,camera,lens,action,emotion,gaze,intent,prompt,chars,dialogue=None,sfx='',forbid=None,reaction=None,last=None,cont=None):
    ids=[c['character_id'] for c in chars]
    refs=(CREF if 'CHR-CLAIRE' in ids else [])+(JREF if 'CHR-JUNE' in ids else [])+(OREF if 'CHR-OLIVIA' in ids else [])
    c=[AX]+([CC] if 'CHR-CLAIRE' in ids else [])+([JC] if 'CHR-JUNE' in ids else [])+([OC] if 'CHR-OLIVIA' in ids else [])+(cont or [])
    first=kf if isinstance(kf,str) else KF(kf)
    return {'shot_id':f'S01E03_SC009_SH{n:02d}','scene_id':'S01E03_SC009','revision':'V01','status':'approved',
     'owner':{'creative':'Evelin','technical':'Pedro'},
     'approval':{'creative':{'by':'Evelin','date':'2026-11-30','decision':'N52'},'technical':{'by':None,'date':None}},
     'direction':{'intent':intent,'action':action,'dialogue':dialogue or [],'emotion':emotion,'tears_level':0,'gaze':gaze,'camera':camera,'framing':framing,'lens_reference':lens,'duration_s':dur,'reaction_of':reaction,'continuity':c,
       'sound':{'dialogue':'; '.join(f"{d['character']}: {d['line']}" for d in (dialogue or [])) or 'none','ambience':'Study: muffled rain outside, the low hum of the iMac. Van: rain on the roof and glass, the engine idling','sfx':sfx,'music':''},
       'neutral_prompt':prompt+' '+ROOM,'forbidden':(forbid or [])+['spoken dialogue','tears falling','misspelled on-screen text'],'characters':chars},
     'assets':{'first_frame':first,'last_frame':last,'character_refs':refs,'voice_refs':[],'location_refs':LOC,'asset_hashes':{}},
     'execution':{k:None for k in ['engine','checkpoint','precision','workflow_id','prompt','seed','fps','resolution','duration','take_id']},
     'post':{'restoration':None,'color_transform':None,'audio_stems':[],'edit_in':None,'edit_out':None},
     'audit':{k:None for k in ['license_id','gpu','runtime','cost','output_hash','qc_status','approval_date']}}
D=lambda who,line,dl,p:[{'character':who,'line':line,'delivery':dl,'pause_before_s':p,'on_screen':True}]
S=[
card(1,4,1,'Wide of the study','static','24mm','Claire, still in her coat, stands at the photo wall in the light of the screen and the lamp','Alone, the armor off','At the wall','She came straight here','Static wide of the study at night: Claire, still wearing her long charcoal coat, stands before the photo wall in the cool light of the iMac and the warm lamp.',[CL(['EXP-C-27'])],sfx='Muffled rain outside'),
card(2,3,2,'The small frame on the wall','static','100mm macro','Her hands lift the small frame (herself at 28, laughing) off its nail; a pale rectangle remains','—','—','She takes it down','Static macro: Claire\'s hands (silver watch on the left wrist, no rings) lift a small old framed photograph of a laughing young woman off its nail on the photo wall; a pale rectangle and the nail remain.',[CL([])],sfx='The frame leaving the nail'),
card(3,4,3,'The desk, from above','static','50mm','She lays the frame on the desk; beside it, the strip from her inside pocket','—','—','Both sides of the same morning','Static top-down: the small framed photograph lies on the dark wooden desk; beside it Claire\'s fingers lay down a strip of 120 color negative (three square frames, no sprocket holes).',[CL([])],sfx='Glass on wood'),
card(4,4,4,'The strip against the screen','static','50mm','She holds the strip up against the white glow of the screen; the print lies on the desk below','—','—','The print and the moment it came from','Static: Claire\'s fingers hold the negative strip by its edges against the bright white glow of the iMac screen, the frames lit through; below, on the desk, the small framed photograph.',[CL([])]),
card(5,3,5,'Claire close, screen light','static','85mm','She looks at the strip against the light','Longing','At the strip','The same morning','Static close-up: Claire looks straight ahead at the strip held against the light, the cool light of the screen on her face; as she looks, her brow slowly releases and her eyes go soft and far away.',[CL(['EXP-C-20'])]),
card(6,2,3,'= SH03','static','50mm','She sets the strip back beside the photograph','—','—','—','Static top-down: the strip laid back beside the framed photograph.',[CL([])]),
card(7,3,7,'The phone in her hand','static','100mm macro','She scrolls her contacts and stops on Olivia','—','—','The number she never deleted','Static macro: Claire\'s black phone in her hand, the contact list stopped on the name "Olivia".',[CL([])],sfx='Thumb on glass'),
card(8,4,8,'The old thread','static','100mm macro','The last message, seven years old, from Olivia; in the text field: "You kept them."; her thumb over send','—','—','Seven years of silence','Static macro of the phone screen: a message thread with "Olivia"; the last message, an old received bubble on the left: "Love you too, baby. I\'ll be home in 8 minutes", with an old date; in the text field: "You kept them."; her thumb hovering over send.',[CL([])]),
card(9,3,9,'Claire close, phone light','static','85mm','Her thumb stays still; a long beat','Alone with the phone','At the phone','She almost doesn\'t','Static close-up: Claire looks down at the phone, its cold light on her face, her thumb still; a long breath.',[CL(['EXP-C-53'])],forbid=['smiling']),
card(10,2,10,'= SH08','static','100mm macro','Sent: the bubble "You kept them." goes up; Delivered','—','—','Sent','Static macro: the thread now shows the old received bubble from Olivia and, below, a new sent bubble "You kept them." with "Delivered" under it.',[CL([])],sfx='A soft send sound'),
card(11,3,11,'Olivia close, in the van','light handheld','50mm','The phone lights up on the box and lights her face; she holds her breath','The breath before','Down at the phone','Claire wrote','Subtle handheld close-up: Olivia in the passenger seat, the phone on top of the metal box lighting her face cold; she holds her breath.',[OL(['EXP-O-23'])],sfx='Rain; the engine idling'),
card(12,3,12,"The phone on the box",'static','100mm macro','On the screen: "Claire" · "You kept them."','—','—','She never deleted it either','Static macro: a phone lying on the worn metal box with luggage stickers; on the lock screen a message notification from "Claire": "You kept them."',[OL([])],sfx='The vibration'),
card(13,4,13,'= SH11','light handheld','50mm','She looks at it a long time; her eyes fill, nothing falls','Hope','Down at the phone','Seven years','Subtle handheld close-up: Olivia looks at the phone a long time, eyes filling and bright, a breath held; no tear falls.',[OL(['EXP-O-41'])],forbid=['tears falling']),
card(14,3,14,'June at the wheel','light handheld','50mm','She sees the name and turns her face to her own window, giving privacy','Warmth','Away, out of her window','Not hers to read','Subtle handheld: June at the wheel glances toward Olivia\'s phone, sees the name, and slowly turns her face away to her own rainy window, softening; she does not look back.',[JN(['EXP-J-11'])],forbid=['smiling','looking back at the phone']),
card(15,3,15,"Olivia's phone",'static','100mm macro','She types a longer line, stops, deletes it (the text unreadable)','—','—','She almost says more','Static macro: Olivia\'s thumb on the keyboard deleting a longer line in the text field; the words blurred and unreadable.',[OL([])],sfx='Keyboard taps'),
card(16,3,16,'= SH15','static','100mm macro','In the field: "So did you."; her thumb over send','—','—','Only the truth','Static macro of Olivia\'s screen: the thread with "Claire" (her own old sent bubble "Love you too, baby. I\'ll be home in 8 minutes" on the right, Claire\'s new "You kept them." on the left); in the text field: "So did you."; her thumb moves from the keyboard to the send button (never back to delete).',[OL([])]),
card(17,2,13,'= SH13','light handheld','50mm','A breath; she sends','The decision','Down at the phone','She answers','Subtle handheld close-up: Olivia breathes in and sends, eyes steady and bright.',[OL(['EXP-O-38'])],sfx='A soft send sound'),
card(18,2,18,"Claire's phone on the desk",'static','50mm','It buzzes beside the photo and the strip; on the screen: "Olivia" · "So did you."','—','—','It arrived','Static: Claire\'s black phone on the desk beside the small framed photograph and the negative strip, lighting up with a notification from "Olivia": "So did you."',[],sfx='The phone buzzing on wood; the music begins'),
card(19,3,19,'Claire close, phone light','static','85mm','She reads it, almost without breath','Hope that is afraid','At the phone','The answer','Static close-up: Claire reads the message, the phone light on her face, breath held; careful, frightened hope.',[CL(['EXP-C-45'])],forbid=['smiling','tears falling']),
card(20,3,20,'Claire close, turning to the wall','static','85mm','She lifts her eyes to the photo wall','Hope','Left, to the wall','—','Static close-up: Claire lifts her eyes from the phone to the photo wall on her left.',[CL(['EXP-C-45'])]),
card(21,4,21,'The photo wall','static','35mm','The empty space where the small frame hung: the pale rectangle and the nail','—','—','She leaves it empty','Static: the photo wall in half-darkness; low among the framed photographs, an empty pale rectangle and a nail where a small frame used to hang.',[]),
card(22,3,20,'= SH20','static','85mm',"She doesn't put it back. She stays",'Hope','At the wall','The space stays open','Static close-up: Claire keeps looking at the empty space on the wall; she does not move.',[CL(['EXP-C-45'])]),
card(23,3,'06_GENERATED_ASSETS/IMAGES/TSBU_S01E03_SC009_SH20_KF_V03.png','Black','—','—','CUT TO BLACK. END OF EPISODE 03','—','—','End','Cut to black.',[],sfx='The closing music'),
]
for c in S:
    a=c['assets']; fs=a['character_refs']+a['voice_refs']+a['location_refs']
    assert all(h(f) for f in fs), [f for f in fs if not h(f)]
    a['asset_hashes']={f:h(f) for f in [a['first_frame'],a['last_frame']]+fs if f and h(f)}
    jsonschema.validate(c,schema)
    json.dump(c,open(f"{OUT}/TSBU_S01E03_SC009_SH{c['shot_id'][-2:]}_CARD_V01.json",'w'),indent=2,ensure_ascii=False)
print(len(S),'cards valid; total',sum(c['direction']['duration_s'] for c in S),'s')
