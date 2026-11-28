"""Build tutorial assets for the Lockstar prototype from SopriBench user_043 photos.

usage: py -I make_assets.py <user_043 image dir> <output assets/tut dir>
Inpainting is local: multiscale harmonic fill + borrowed high-frequency texture.
"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def load(name):
    return Image.open(os.path.join(SRC, name)).convert('RGB')


def poly_mask(size, poly):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in poly], fill=255)
    return np.array(m) > 127


def harmonic_fill(img, mask, iters=300):
    """img float HxWx3, mask bool (True = unknown). Coarse-to-fine Jacobi."""
    def solve(im, mk, init):
        out = im.copy()
        out[mk] = init[mk]
        for _ in range(iters):
            p = np.pad(out, ((1, 1), (1, 1), (0, 0)), mode='edge')
            avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
            out[mk] = avg[mk]
        return out
    h, w = mask.shape
    if min(h, w) > 24:
        small_im = np.array(Image.fromarray(img.astype(np.uint8)).resize((w // 2, h // 2), Image.BILINEAR)).astype(float)
        small_mk = np.array(Image.fromarray((mask * 255).astype(np.uint8)).resize((w // 2, h // 2), Image.BILINEAR)) > 20
        coarse = harmonic_fill(small_im, small_mk, iters)
        init = np.array(Image.fromarray(np.clip(coarse, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(float)
    else:
        init = np.zeros_like(img) + img[~mask].mean(axis=0)
    return solve(img, mask, init)


def dilate(mask, r):
    m = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1))
    return np.array(m) > 127


def inpaint(img, poly, box, offsets, tex=0.6, feather=3, grow=9):
    """Return (patch image for box, full composited image)."""
    W, H = img.size
    arr = np.array(img).astype(float)
    full_mask = dilate(poly_mask(img.size, poly), grow)
    far = dilate(full_mask, grow + 6)
    x, y, w, h = box
    pad = grow + 8
    x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
    sub = arr[y0:y1, x0:x1].copy()
    mk = full_mask[y0:y1, x0:x1]
    filled = harmonic_fill(sub, mk)
    # fine grain matched to the surrounding ring (no copied structures)
    blur = np.array(img.filter(ImageFilter.GaussianBlur(3))).astype(float)
    hf = (arr - blur)[y0:y1, x0:x1]
    ring = dilate(mk, 10) & ~mk
    r_ = hf[ring]; std = 1.4826 * np.median(np.abs(r_ - np.median(r_, axis=0)), axis=0) if ring.any() else np.zeros(3)
    rng = np.random.default_rng(7)
    g = rng.normal(0, 1, mk.shape)
    g = np.array(Image.fromarray(((g * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)
    g = (g - g.mean()) / (g.std() + 1e-6)
    filled[mk] = filled[mk] + tex * g[mk][:, None] * std[None, :]
    # feathered blend at the mask edge
    m = Image.fromarray((mk * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(feather))
    a = (np.array(m).astype(float) / 255)[..., None]
    a[mk] = 1.0
    blended = sub * (1 - a) + filled * a
    out = arr.copy()
    out[y0:y1, x0:x1] = blended
    out_img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    patch = out_img.crop((x, y, x + w, y + h))
    return patch, out_img


def crop(img, box, pad=0.12, maxside=420):
    x, y, w, h = box
    px, py = int(w * pad), int(h * pad)
    c = img.crop((max(0, x - px), max(0, y - py), min(img.width, x + w + px), min(img.height, y + h + py)))
    c.thumbnail((maxside, maxside))
    return c


def save(im, name, **kw):
    im.save(os.path.join(OUT, name), **kw)
    print('saved', name, im.size)


# ---------- new post (post_009) ----------
main = load('post_009__img_002.jpg')  # 955x1120
PET = [[418, 500], [430, 480], [460, 466], [500, 460], [545, 463], [580, 476], [600, 498], [603, 522], [588, 543], [555, 552], [500, 554], [466, 548], [440, 538], [422, 522]]
MAG = [[218, 776], [388, 702], [472, 742], [512, 752], [578, 772], [611, 788], [611, 934], [560, 934], [408, 918], [368, 908], [368, 878], [298, 852], [222, 806]]
pet_box = [396, 440, 230, 136]
mag_box = [198, 682, 434, 272]
p_pet, main_nopet = inpaint(main, PET, pet_box, [(0, 70), (-30, 80), (40, 75), (0, 120)])
p_mag, main_nomag = inpaint(main, MAG, mag_box, [(-210, 40), (-200, 90), (150, 120), (0, 260)])
save(p_pet, 'inp_pet.png'); save(p_mag, 'inp_mag.png')
# previous-post image for the "second use" demo: both hidden
prev = main.copy(); prev.paste(p_pet, (pet_box[0], pet_box[1])); prev.paste(p_mag, (mag_box[0], mag_box[1]))
save(prev, 'prev.jpg', quality=88)
save(main, 'main.jpg', quality=90)
save(crop(main, pet_box), 't_pet.jpg', quality=88)
save(crop(main, mag_box, 0.05), 't_mag.jpg', quality=88)
save(crop(main, [560, 800, 395, 320], 0.0), 't_rug.jpg', quality=88)

n1 = load('post_009__img_001.jpg')  # 1408x768
LOGO = [[855, 293], [868, 293], [868, 309], [855, 309]]
logo_box = [850, 288, 24, 26]
p_logo, _ = inpaint(n1, LOGO, logo_box, [(0, -40), (0, 30)], feather=1, grow=1, tex=0.15)
save(p_logo, 'inp_n1logo.png'); save(n1, 'n1.jpg', quality=90)
save(crop(n1, [820, 260, 90, 90], 0.2), 't_n1logo.jpg', quality=88)
save(crop(n1, [90, 170, 610, 190], 0.05), 't_n1book.jpg', quality=88)
save(load('post_009__img_003.jpg'), 'n2.jpg', quality=90)

# ---------- second upload (post_002 img_001) ----------
n4 = load('post_002__img_001.jpg')  # 896x1195
LABEL = [[148, 492], [286, 492], [288, 664], [148, 664]]
label_box = [128, 478, 172, 200]
TEXT = [[240, 690], [436, 690], [438, 840], [240, 840]]
text_box = [222, 672, 234, 186]
p_lab, n4a = inpaint(n4, LABEL, label_box, [], grow=3)
p_txt, _ = inpaint(n4a, TEXT, text_box, [], grow=5)
save(p_lab, 'inp_food1.png'); save(p_txt, 'inp_food2.png')
save(n4, 'n4.jpg', quality=90)
save(crop(n4, [125, 405, 345, 545], 0.04), 't_food.jpg', quality=88)
save(crop(n4, [505, 590, 391, 380], 0.03), 't_n4pet.jpg', quality=88)
save(crop(n4, [500, 0, 396, 250], 0.0), 't_view.jpg', quality=88)

# ---------- past posts (grid covers) ----------
covers = {'q1': 'post_001__img_002.jpg', 'q2': 'post_002__img_003.jpg', 'q3': 'post_003__img_001.jpg',
          'q5': 'post_005__img_001.jpg', 'q6': 'post_006__img_003.jpg', 'q7': 'post_007__img_002.jpg',
          'q8': 'post_008__img_003.jpg'}
for k, f in covers.items():
    im = load(f); im.thumbnail((1100, 1100)); save(im, k + '.jpg', quality=86)
av = load('post_006__img_003.jpg'); s = min(av.size); av = av.crop(((av.width - s) // 2, (av.height - s) // 2, (av.width + s) // 2, (av.height + s) // 2)).resize((240, 240))
save(av, 'avatar.jpg', quality=88)
