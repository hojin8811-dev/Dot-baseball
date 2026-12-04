#!/usr/bin/env python3
"""v30 — 주자 리드(대기) 스프라이트 rr_0 재제작.

ff_0(야수 수비 대기)은 앞·반측면으로 얼굴과 눈이 다 보이는 좋은 원화지만,
오른손에 갈색 글러브를 끼고 있어 주자로 쓰면 어색하다. 그래서
 ① 글러브가 있는 오른쪽 아래(손+글러브)를 지우고
 ② 반대쪽(왼손) 손 픽셀을 좌우반전해 그 자리에 붙여 '양손 맨손 리드 포즈'로 만든다.
결과는 assets/chibi/rr_0.webp(144×144 RGBA WebP q92)로 저장한다.
"""
from PIL import Image

SRC = 'assets/chibi/ff_0.webp'
DST = 'assets/chibi/rr_0.webp'
# 지울 영역 — 오른손(88~126) + 갈색 글러브(96~126) 전체
CLEAR = (84, 88, 129, 130)      # x0, y0, x1, y1 (exclusive)
# 복사할 손 영역(왼손 — 손가락 끝까지, 유니폼/바지 색은 뺀다)
HAND = (29, 83, 50, 114)
PASTE = (84, 85)                # 붙일 좌상단


def is_uniform(r, g, b, a):
    return a >= 40 and b > 90 and b - r > 25


def is_white(r, g, b, a):
    return a >= 40 and r > 200 and g > 200 and b > 200


def main():
    im = Image.open(SRC).convert('RGBA')
    px = im.load()
    # ① 글러브 + 손 지우기
    x0, y0, x1, y1 = CLEAR
    for y in range(y0, y1):
        for x in range(x0, x1):
            px[x, y] = (0, 0, 0, 0)
    # ② 왼손 픽셀을 반전해 붙이기 (유니폼·바지색은 투명 처리)
    hx0, hy0, hx1, hy1 = HAND
    hand = im.crop((hx0, hy0, hx1, hy1)).transpose(Image.FLIP_LEFT_RIGHT)
    hp = hand.load()
    for y in range(hand.height):
        for x in range(hand.width):
            r, g, b, a = hp[x, y]
            if a < 40 or is_uniform(r, g, b, a) or is_white(r, g, b, a):
                hp[x, y] = (0, 0, 0, 0)
    im.alpha_composite(hand, PASTE)
    im.save(DST, 'WEBP', quality=92, method=6)
    print('saved', DST, im.size)


if __name__ == '__main__':
    main()
