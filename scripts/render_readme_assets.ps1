$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path "screenshots" | Out-Null
@'
from PIL import Image, ImageDraw, ImageFont
W,H=1280,720
bg=(5,8,18); panel=(13,23,39); text=(244,241,234); muted=(168,179,199); cyan=(37,215,239); green=(88,240,179); pink=(255,114,182); violet=(157,140,255)
try:
    title=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 58)
    body=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 25)
    small=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf', 18)
    serif=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf', 46)
except Exception:
    title=body=small=serif=ImageFont.load_default()
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
d.rounded_rectangle([48,48,1232,672], radius=28, fill=panel, outline=cyan, width=2)
d.text((96,106),'GENESYS CONTACT CENTER ESCALATION LEDGER',font=small,fill=green)
d.text((96,178),'Escalation pressure stays visible',font=serif,fill=text)
d.text((96,238),'before customer trust breaks.',font=serif,fill=text)
d.text((96,332),'Queue wait, transfer loops, IVR containment drift, sentiment,',font=body,fill=muted)
d.text((96,372),'supervisor delay, and SLA breaches resolve into one CX surface.',font=body,fill=muted)
for i,(label,val) in enumerate([('AGGREGATE SCORE','77.9'),('ESCALATION LANES','2'),('INTERACTIONS AT RISK','8,196'),('TOP LANE','billing save')]):
    x=96+i*272
    d.rounded_rectangle([x,490,x+240,604],radius=18,fill=(16,28,48),outline=(40,48,66),width=1)
    d.text((x+20,528),label,font=small,fill=muted)
    d.text((x+20,562),val,font=title if i < 3 else small,fill=text)
im.save('screenshots/01-overview-proof.png')
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
d.text((64,70),'Escalation lanes',font=serif,fill=text)
def wrap(draw, text_value, font, max_width):
    words=text_value.split()
    lines=[]
    current=''
    for word in words:
        candidate=(current + ' ' + word).strip()
        if draw.textbbox((0,0), candidate, font=font)[2] <= max_width:
            current=candidate
        else:
            if current:
                lines.append(current)
            current=word
    if current:
        lines.append(current)
    return lines
def card(x,y,w,h,outline,label,heading,bodytxt,metric):
    d.rounded_rectangle([x,y,x+w,y+h],radius=22,fill=panel,outline=outline,width=2)
    d.text((x+28,y+34),label,font=small,fill=cyan)
    d.text((x+28,y+88),heading,font=body,fill=text)
    yy=y+150
    for line in wrap(d, bodytxt, body, w-56):
        d.text((x+28,yy),line,font=body,fill=muted)
        yy += 34
    d.text((x+28,y+h-86),metric,font=title,fill=text)
card(64,150,360,430,pink,'ESCALATE','Billing save desk','Transfer loops and delay need owner-visible intervention.','100.0')
card(464,150,360,430,violet,'ESCALATE','Claims status IVR','Containment drop and claims volume need route repair.','96.0')
card(864,150,360,430,green,'CONTAINED','VIP support queue','Premium queue posture stays usable for weekly review.','30.1')
im.save('screenshots/02-ledger-proof.png')
'@ | python -
