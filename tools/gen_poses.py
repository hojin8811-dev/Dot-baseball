#!/usr/bin/env python3
"""gen_poses.py — generate the v72 pose variants (p2 = cheer/jump, p3 = analyse/serious).

For each manager: pad the pose-1 white-background drawing with white margins (the model keeps
the frame otherwise and crops the legs), then ask `images --edit` for the same character in a
different pose on a flat chroma background, then run tools/cutout2.py in self mode.

usage: gen_poses.py <p2|p3> name1 name2 ...
"""
import os
import subprocess
import sys
import json
from PIL import Image

W = '/workspace/work-kbb-v72'
GEN = f'{W}/gen'

CHARS = {
    'seoyeon': dict(ref=f'{GEN}/seoyeon_white.png', key='magenta',
        ident='19-year-old Korean baseball team manager, warm brown eyes, long brown hair in a high ponytail tied with a navy scrunchie, navy-and-white school tracksuit jacket over a white shirt, navy pleated skirt, white knee-high socks, white sneakers, lanyard with a whistle, brown clipboard'),
    'chaerin': dict(ref=f'{GEN}/chaerin_full2.png', key='magenta',
        ident='Korean high-school baseball manager, long straight dark-brown hair, brown eyes, navy-and-white school tracksuit jacket over a white shirt, white towel hanging around her neck, navy pleated skirt, white knee-high socks, white sneakers, clear water bottle in one hand'),
    'sp_01': dict(ref=f'{GEN}/raw_sp_01.png', key='magenta',
        ident='17-year-old Korean high-school cheerleader, long wavy golden-blonde hair in a high ponytail tied with a navy ribbon, amber eyes, navy-and-white school tracksuit jacket with a gold ribbon at the collar over a white shirt, navy pleated skirt, white knee-high socks, white sneakers, a pair of big gold pom-poms'),
    'sp_02': dict(ref=f'{GEN}/raw_sp_02.png', key='green',
        ident='17-year-old Korean high-school idol, short pink bob cut, backwards white baseball cap with a small gold star pin, rose-pink eyes, heart-shaped earrings, cream-and-pink varsity baseball jacket with a baseball patch over a white shirt, pleated denim skirt, white sneakers'),
    'sp_03': dict(ref=f'{GEN}/raw_sp_03.png', key='magenta',
        ident='18-year-old Korean high-school analyst, long straight glossy black hair, black sunglasses pushed up on top of her head, sharp navy eyes, navy school blazer over a white shirt with a navy ribbon tie, navy pleated skirt, black loafers, a tablet with a stylus'),
    'sp_04': dict(ref=f'{GEN}/raw_sp_04.png', key='magenta',
        ident='17-year-old Korean high-school girl, short bright-orange hair, small white plaster bandage on her forehead, large amber eyes, orange-and-white baseball team jersey with navy trim, a white towel around her shoulders, navy shorts over white knee-high socks, white sneakers, white sports bottle'),
    'sp_05': dict(ref=f'{GEN}/raw_sp_05.png', key='magenta',
        ident='18-year-old Korean high-school student-council president, long wavy light-brown hair with a small clip, gentle brown eyes, navy school blazer with a red baseball armband on her left arm over a white shirt with a red ribbon tie, navy pleated skirt, white socks, dark loafers, a brown clipboard'),
    'sp_06': dict(ref=f'{GEN}/raw_sp_06.png', key='magenta',
        ident='17-year-old sporty tomboyish Korean high-school girl, short silver-grey bob with a small pink hairpin, bright blue eyes, loose white-and-navy sporty T-shirt with navy sleeve trim, navy pleated skirt, white sneakers, a metal baseball bat'),
    'sp_07': dict(ref=f'{GEN}/raw_sp_07.png', key='magenta',
        ident='17-year-old gentle Korean high-school girl, long straight lilac-lavender hair with a soft violet ribbon, calm violet eyes, white sailor-collar knit cardigan with a navy ribbon tie, long light skirt, white socks, brown loafers, a white baseball'),
    'sp_08': dict(ref=f'{GEN}/raw_sp_08.png', key='magenta',
        ident='elegant 24-year-old Korean woman baseball club sponsor, long wavy honey-blonde hair, gold drop earrings, warm brown eyes, tailored white blazer over a navy dress with a thin gold chain belt, beige heels, small cream handbag'),
    'sp_09': dict(ref=f'{GEN}/raw_sp_09.png', key='magenta',
        ident='16-year-old mischievous Korean high-school girl, long turquoise-blue twin tails tied with star hair clips, big teal eyes, a red lollipop in her mouth, mint-and-white hooded cheer jersey with teal striped sleeves and a star on the chest, short pleated skirt, white sneakers, a pink-and-mint megaphone'),
    'sp_10': dict(ref=f'{GEN}/raw_sp_10.png', key='green',
        ident='21-year-old Korean woman, legendary stadium icon, long wavy rose-pink hair with a delicate gold laurel-leaf headpiece, sparkling rose-red eyes, elegant white high-collar long-sleeved cheerleader blouse with gold trim and a gold baseball-and-laurel emblem on the chest, knee-length white pleated skirt with a thin gold stripe, white ankle boots, small pearl necklace'),
}

POSE = {
    'p2': {
        'seoyeon': 'she stands with both arms raised straight up in a wide V above her head, cheering with a huge open-mouthed laugh, eyes happily closed, head tilted back, holding the clipboard up in her left hand',
        'chaerin': 'both arms raised with clenched fists in celebration, a big delighted open-mouthed laugh, head tilted to one side, the water bottle lifted high in her right hand, the white towel still around her neck',
        'sp_01': 'both arms thrown high above her head with the two gold pom-poms held up in the air, one leg kicked back, a huge joyful open-mouthed cheer, head tilted back',
        'sp_02': 'both arms raised high making a double V-sign, hopping with joy, one knee lifted a little, a cheeky wide grin with eyes squeezed shut in a happy laugh',
        'sp_03': 'one arm raised high with a clenched fist in triumph, the other hand holding the tablet and stylus down at her side, a bright delighted open-mouthed smile, sunglasses still pushed up on her head',
        'sp_04': 'both arms up in the air cheering, the white sports bottle lifted high in one hand, the towel slipping off one shoulder, a huge happy grin, one foot stepped forward',
        'sp_05': 'right fist pumped up high in the air, left hand holding the clipboard against her hip, a big bright smile, head tilted up proudly',
        'sp_06': 'she swings the metal bat up high with both hands as if celebrating a home run, torso twisted, a confident open-mouthed laugh',
        'sp_07': 'both hands lifting the white baseball high above her head, face tilted up, a delighted open-mouthed laugh with eyes happily closed',
        'sp_08': 'one arm raised high in an elegant cheer, the cream handbag held in the other hand, head tilted back with a bright laugh',
        'sp_09': 'the pink-and-mint megaphone raised high above her head in one hand, the other hand on her hip, a huge cheeky open-mouthed grin, head tilted',
        'sp_10': 'both arms opened wide in a triumphant cheer, head tilted back, a big joyful open-mouthed smile',
    },
    'p3': {
        'seoyeon': 'she stands with the clipboard held up in front of her chest and points at it with her other index finger, head tilted down toward the clipboard, a serious focused expression with a slightly pursed mouth',
        'chaerin': 'she holds the clear water bottle out toward the viewer in one hand, the other hand on her hip, a calm serious expression, straight upright posture',
        'sp_01': 'both arms crossed under her chest with the pom-poms tucked under one arm, chin up, a determined serious expression',
        'sp_02': 'arms crossed over her chest, chin raised, one eyebrow lifted in a smug confident look, eyes open, no wink',
        'sp_03': 'she holds the tablet up in both hands and studies it, one finger of the stylus hand touching the screen, a cold sharp serious expression',
        'sp_04': 'she wipes her face with the white towel, the bottle in her other hand, a determined serious expression',
        'sp_05': 'she holds the clipboard out to the side and taps it with a pen, a stern lecturing expression, the other hand on her hip',
        'sp_06': 'she plants the metal bat on the ground with one hand and rests her other fist on her hip, chin down, a thinking look with one eyebrow raised',
        'sp_07': 'she holds the white baseball up at eye level in both hands and examines it closely, a serious concentrated expression',
        'sp_08': 'one hand on her chin in thought, the cream handbag hanging from her other forearm, an elegant serious expression',
        'sp_09': 'she holds the megaphone to her mouth giving orders and points forward with her other index finger, a fierce determined grin',
        'sp_10': 'one hand on her chin in thought, the other hand on her hip, a calm serious expression, head tilted slightly',
    },
}

COLOR = {'magenta': 'magenta (#FF00FF)', 'green': 'green (#00FF00)'}


def pad(ref, out):
    im = Image.open(ref).convert('RGB')
    w, h = im.size
    nw, nh = int(w * 1.45), int(h * 1.3)
    c = Image.new('RGB', (nw, nh), (255, 255, 255))
    c.paste(im, ((nw - w) // 2, nh - h - int(h * 0.04)))
    c.save(out)
    return out


def run(pose, name):
    cfg = CHARS[name]
    os.makedirs(f'{GEN}/{pose}', exist_ok=True)
    padded = pad(cfg['ref'], f'{GEN}/{pose}/{name}_ref.png')
    prompt = (
        'Use the reference as the exact same character. Keep the SAME body size and the SAME floor '
        'position: her shoes must stay where they are in the reference, and the whole figure from the top '
        'of her head to her shoes must stay completely inside the white area with plenty of empty space '
        'around her. Keep her identity exactly the same: ' + cfg['ident'] + '; identical face, hairstyle, '
        'outfit design and colours, identical bright Korean webtoon art style, line art and cel shading. '
        'Change her arms, hands, head and expression: ' + POSE[pose][name] + '. Both feet stay planted on '
        'the same spot. Replace the empty white background with a completely plain flat solid pure ' +
        COLOR[cfg['key']] + ' chroma-key colour, including the narrow gaps between hair strands, between '
        'the arms and torso and between the legs - no gradient, no shadow, no ground, no text, no watermark.'
    )
    raw = f'{GEN}/{pose}/{name}_raw.png'
    r = subprocess.run(['images', prompt, '--edit', padded, '--out', raw],
                       capture_output=True, text=True, cwd='/workspace')
    ok = os.path.exists(raw) and os.path.getsize(raw) > 10000
    print(name, pose, 'gen', 'OK' if ok else 'FAIL', r.stdout.strip()[:120])
    if not ok:
        return False
    dst = f'{GEN}/{pose}/{name}.webp'
    r2 = subprocess.run(['python3', f'{W}/tools/cutout2.py', raw, raw, dst,
                         '--key', cfg['key'], '--mode', 'self',
                         '--debug', f'{GEN}/{pose}/{name}_dark.png'],
                        capture_output=True, text=True)
    print('   cut', r2.stdout.strip(), r2.stderr.strip()[:200])
    return True


if __name__ == '__main__':
    pose = sys.argv[1]
    for n in sys.argv[2:]:
        run(pose, n)
