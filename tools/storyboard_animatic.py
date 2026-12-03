#!/usr/bin/env python3
"""Storyboard (JPG) e animatic (MP4, 1280x720, 24 fps, sem som) de uma cena, a partir dos Shot Production Cards
e da tabela de decupagem do pacote de cena (legendas em português).

Uso (a partir da raiz do repositório):
  python3 tools/storyboard_animatic.py <pasta_shots> <pacote.md> <titulo> <saida_storyboard.jpg> <saida_animatic.mp4> [--versao ORIGINAL|UNCUT]

- O keyframe de cada plano é o `assets.first_frame` do card; sem keyframe, entra um quadro preto "A GERAR".
- Com --versao, o animatic segue a timeline da versão (N53): ORIGINAL exclui UNCUT_ONLY; UNCUT exclui ALT_ORIGINAL.
  O storyboard mostra sempre todos os planos, com a versão marcada.
- Um plano ALT_ORIGINAL que diz "engole" leva um âmbar crescente no animatic (efeito de pós).
"""
import json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

SER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'SERIES_001_THE_SPACE_BETWEEN_US')
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
GOLD = (245, 215, 120)


def table(md):
    rows = {}
    head = None
    for line in open(md, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells[0] == 'Plano':
            head = cells
            continue
        if head and re.match(r'^SH\d\d$', cells[0]):
            rows[cells[0]] = dict(zip(head, cells))
    return rows


def clean(s):
    return re.sub(r'\*|`', '', s or '').strip()


def caption(r):
    a = clean(r.get('Ação', ''))
    if a in ('', '—'):
        a = clean(r.get('Enquadramento · lente', ''))
    b = clean(r.get('Fala', '') or r.get('Som', ''))
    b = '' if b in ('', '—') else b
    return a, (b if b.startswith('(') else f'({b})' if b else '')


def frame(path, size):
    if path and os.path.exists(os.path.join(SER, path)):
        im = Image.open(os.path.join(SER, path)).convert('RGB')
        w, h = im.size; tw, th = size
        s = max(tw / w, th / h)
        im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
        l = (im.width - tw) // 2; t = (im.height - th) // 2
        return im.crop((l, t, l + tw, t + th))
    im = Image.new('RGB', size, (12, 12, 12))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, max(14, size[1] // 12))
    t = 'A GERAR · Pedro'
    d.text(((size[0] - d.textlength(t, font=f)) / 2, size[1] / 2 - size[1] // 12), t, fill=(150, 150, 150), font=f)
    return im


def fit(d, text, font, width):
    while text and d.textlength(text, font=font) > width:
        text = text[:-1]
    return text


def main(a):
    shots, pkg, title, sb_out, an_out = a[:5]
    versao = a[a.index('--versao') + 1] if '--versao' in a else None
    rows = table(pkg)
    cards = [json.load(open(os.path.join(shots, f))) for f in sorted(os.listdir(shots)) if f.endswith('.json')]
    items = []
    for c in cards:
        sh = c['shot_id'][-4:]
        ver = next((x.split(':')[1].split('(')[0].strip() for x in c['direction']['continuity'] if x.startswith('VERSION:')), 'COMMON')
        items.append(dict(sh=sh, dur=c['direction']['duration_s'], kf=c['assets']['first_frame'], ver=ver,
                          cap=caption(rows.get(sh, {})), act=c['direction']['action']))
    # storyboard
    W, H, cols = 480, 270, 4
    rowsn = (len(items) + cols - 1) // cols
    cell = H + 52
    sb = Image.new('RGB', (cols * W, 60 + rowsn * cell), (18, 18, 18))
    d = ImageDraw.Draw(sb)
    d.text((16, 14), title, fill=GOLD, font=ImageFont.truetype(FB, 26))
    fs = ImageFont.truetype(F, 15)
    for i, it in enumerate(items):
        x = (i % cols) * W; y = 60 + (i // cols) * cell
        sb.paste(frame(it['kf'], (W - 6, H)), (x + 3, y))
        if it['ver'] != 'COMMON':
            tag = it['ver']; ft = ImageFont.truetype(FB, 14)
            d.rectangle((x + 8, y + 8, x + 16 + d.textlength(tag, font=ft), y + 28), fill=(140, 30, 30) if 'UNCUT' in tag else (40, 80, 140))
            d.text((x + 12, y + 10), tag, fill='white', font=ft)
        d.text((x + 6, y + H + 4), fit(d, f"{it['sh']} · {it['dur']}s · {it['cap'][0]}", fs, W - 12), fill=GOLD, font=fs)
        if it['cap'][1]:
            d.text((x + 6, y + H + 24), fit(d, it['cap'][1], fs, W - 12), fill=(220, 220, 220), font=fs)
    sb.save(sb_out, quality=90)
    # animatic
    seq = [it for it in items if not versao or (versao == 'ORIGINAL' and it['ver'] != 'UNCUT_ONLY') or (versao == 'UNCUT' and it['ver'] != 'ALT_ORIGINAL')]
    fps = 24
    ft = ImageFont.truetype(FB, 26); fc = ImageFont.truetype(F, 22)
    scene = os.path.basename(os.path.normpath(os.path.dirname(os.path.abspath(shots))))
    with tempfile.TemporaryDirectory() as tmp:
        n = 0
        for it in seq:
            base = frame(it['kf'], (1280, 720))
            frames = it['dur'] * fps
            for k in range(frames):
                im = base.copy()
                if it['ver'] == 'ALT_ORIGINAL' and 'engole' in ' '.join(it['cap']):
                    amb = Image.new('RGB', im.size, (255, 170, 60))
                    im = Image.blend(im, amb, min(1, k / frames * 1.2))
                dd = ImageDraw.Draw(im, 'RGBA')
                dd.rectangle((0, 0, 1280, 44), fill=(0, 0, 0, 170))
                kfname = os.path.basename(it['kf']).replace('.png', '') if it['kf'] else 'sem keyframe (Pedro)'
                dd.text((14, 8), fit(dd, f"{scene} · {it['sh']} · {it['dur']}s · {it['ver']} · {kfname}", ft, 1250), fill=GOLD, font=ft)
                dd.rectangle((0, 636, 1280, 720), fill=(0, 0, 0, 170))
                dd.text((14, 646), fit(dd, it['cap'][0], fc, 1250), fill='white', font=fc)
                if it['cap'][1]:
                    dd.text((14, 680), fit(dd, it['cap'][1], fc, 1250), fill='white', font=fc)
                im.save(f'{tmp}/f{n:05d}.jpg', quality=88); n += 1
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(fps), '-i', f'{tmp}/f%05d.jpg', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '23', an_out], check=True)
    tot = sum(i['dur'] for i in seq)
    print(f'storyboard: {sb_out} ({len(items)} planos) · animatic: {an_out} ({len(seq)} planos, {tot//60}:{tot%60:02d})')


if __name__ == '__main__':
    if len(sys.argv) < 6:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
