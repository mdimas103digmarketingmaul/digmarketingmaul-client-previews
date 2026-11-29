#!/usr/bin/env python3
"""Cut approved, aligned top photos. Usage: extract_tops.py SRC_DIR WORK_DIR name ..."""
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

import cv2
import numpy as np
from pymatting import estimate_alpha_cf, estimate_foreground_ml
from scipy.ndimage import median_filter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extract_layers as X

# Hem landmarks measured on a quarter-size crop of each approved photo.
# Crop origin (400, 890); its top was displayed at row 20 of the reference sheet.
# Values locate the seam at left, quarter, centre, three-quarter and right.
HEMS = {
    'top-01-charcoal': (119,140,142,141,121),
    'top-01-dusty-pink': (120,137,136,136,121),
    'top-01-navy': (123,133,135,134,123),
    'top-02-cream': (149,143,144,143,148),
    'top-03-cream': (123,123,122,123,123),
    'top-03-latte': (118,116,117,118,118),
    'top-03-misty-blue': (127,125,124,125,127),
    'top-04-hitam': (128,144,147,144,128),
    'top-05-beige': (144,141,142,141,145),
    'top-05-biru-muda': (145,140,141,140,146),
    'top-05-pink': (137,133,133,132,136),
    'top-05-putih-navy': (132,126,128,126,131),
    'top-05-sage': (146,142,143,141,146),
    'top-06-hitam': (115,115,114,115,115),
    'top-06-pink': (114,114,113,114,114),
    'top-07-light-wash': (129,144,146,144,129),
    'top-08-biru-muda': (163,156,154,155,162),
    'top-08-pink': (162,158,159,158,162),
    'top-08-putih': (157,153,151,151,156),
    'top-08-sage': (157,146,144,145,155),
    'top-09-champagne': (229,226,221,224,228),
}


def trace_hem(photo, name):
    cols = np.arange(photo.shape[1])
    anchors = np.array(HEMS[name], dtype=float)
    prior = 890 + 4*(np.interp(cols, [600,722,850,977,1098], anchors)-20)
    # Follow the continuous colour transition at the hem. Side seams and
    # embroidered notches may be steep; the search tolerates those tangents.
    first, last = 550, 1150
    y0, y1 = int(prior.min()-58), int(prior.max()+59)
    strip = cv2.GaussianBlur(photo[y0:y1,first:last].astype(np.float32), (0,0), 1.1)
    contrast = np.linalg.norm(np.gradient(strip, axis=0), axis=2)
    yy = np.arange(y0,y1)[:,None]
    score = np.log1p(contrast) - .002*(yy-prior[None,first:last])**2
    paths = np.zeros(score.shape, np.int8)
    steps = np.arange(-5,6)
    best = score[:,0]
    for col in range(1,score.shape[1]):
        padded = np.pad(best,5,constant_values=-1e6)
        choices = np.stack([padded[5+s:5+s+len(best)]-.15*abs(s) for s in steps])
        paths[:,col] = steps[choices.argmax(0)]
        best = choices.max(0)+score[:,col]
    seam = np.empty(last-first, int)
    seam[-1] = best.argmax()
    for col in range(len(seam)-1,0,-1):
        seam[col-1] = seam[col]+paths[seam[col],col]
    return np.interp(cols, cols[first:last], seam+y0+.5)


def wrist_gap(photo, x0, x1, y0, y1):
    # Find the studio-coloured opening between each arm and the source trousers
    # independently on each row. This accommodates shifted thumbs and wide cuffs.
    rgb = photo[y0:y1,x0:x1].astype(float)
    bg = np.median(photo[y0:y1,400:424],axis=1)[:,None]
    distance = np.linalg.norm(rgb-bg,axis=2)
    studio = (distance < 22) & (rgb.mean(2)>201)
    # An open hand may contain two studio-coloured gaps. Choose the gap
    # next to the trousers, not the one between the thumb and index finger.
    idx = np.arange(x0,x1)
    if x0<850:
        seam = np.max(np.where(studio,idx,-1),axis=1)
    else:
        seam = np.min(np.where(studio,idx,x1),axis=1)
    valid = studio.any(1)
    if not valid.any():
        return np.full(y1-y0,(x0+x1)//2)
    seam = np.interp(np.arange(y1-y0),np.flatnonzero(valid),seam[valid])
    return median_filter(seam,size=11)


def lower_cut(photo, matte, name):
    y0, y1, x0, x1 = 720, 1830, 370, 1320
    rgb = photo[y0:y1,x0:x1].astype(np.float32)
    yy, xx = np.ogrid[y0:y1,x0:x1]
    hem = trace_hem(photo,name)[None,x0:x1]
    left = wrist_gap(photo,565,630,y0,y1)
    right = wrist_gap(photo,1070,1135,y0,y1)
    # Past the fingertips the tunic can extend beyond the trouser silhouette.
    centre = ((xx>=left[:,None]) & (xx<=right[:,None])) | (yy>1525)
    garment = ((yy<hem) | ~centre) & (matte[y0:y1,x0:x1]>110)
    # Eliminate any detached trousers in the outer wrist bands below the hands.
    garment &= (yy<1525) | (yy<hem)
    # Include pale knits and white embroidery throughout the torso.
    garment |= (xx>655) & (xx<1040) & (yy<hem)
    # Correct the coarse silhouette against this exposure. Definite foreground
    # and background away from the border keep prints, nails and ribbing intact.
    seed = garment.astype(np.uint8)
    dist_in = cv2.distanceTransform(seed,cv2.DIST_L2,5)
    dist_out = cv2.distanceTransform(1-seed,cv2.DIST_L2,5)
    gc = np.where(seed,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8)
    gc[dist_in>8] = cv2.GC_FGD
    gc[dist_out>9] = cv2.GC_BGD
    cv2.grabCut(photo[y0:y1,x0:x1],gc,None,None,None,3,cv2.GC_INIT_WITH_MASK)
    shape = gc%2
    # Keep only material connected to the upper body; remove isolated fly,
    # trouser and backdrop pixels that resemble a patterned or pale garment.
    _, labels = cv2.connectedComponents(shape)
    shape = (labels==labels[0,850-x0]).astype(np.uint8)
    inner = cv2.erode(shape,X.k(3))
    outer = cv2.dilate(shape,X.k(4))
    trimap = (inner.astype(float)+outer)/2
    normalized = rgb.astype(float)/255
    alpha = np.clip(estimate_alpha_cf(normalized,trimap),0,1)
    foreground = estimate_foreground_ml(normalized,alpha)
    return (slice(y0,y1),slice(x0,x1)), alpha, foreground*255


def main():
    src, work = map(Path,sys.argv[1:3])
    names = sys.argv[3:]
    out = Path(__file__).resolve().parents[1]/'assets/layers/tops/colors'
    work.mkdir(parents=True,exist_ok=True)
    master = cv2.imread(str(src/'master.png'))
    pm = X.person_matte(str(src/'master.png'),str(work/'person-master.png'))
    hands,face = X.masks_from_master(master)
    arms = X.arms_from_master(master,pm,hands)
    shoes = X.shoes_from_master(master,pm)
    union = np.maximum.reduce([X.person_matte(str(src/f'bottom-{i}.png'),str(work/f'person-bottom-{i}.png')) for i in ('01','02')])>128
    for name in names:
        photo = cv2.imread(str(src/f'{name}.png'))
        if photo.shape != master.shape:
            raise ValueError(f'{name}: source canvas does not match master')
        matte = X.person_matte(str(src/f'{name}.png'),str(work/f'person-{name}.png'))
        # Reuse the existing upper collar/shoulder extraction, where layers
        # interlock with the face and hijabs. Replace everything below the chest.
        _, alpha, color, _ = X.extract('top',master,photo,pm,matte,hands,face,arms,shoes,union,name)
        region, cut, fg = lower_cut(photo,matte,name)
        weight = np.clip(np.arange(cut.shape[0])/24,0,1)[:,None]
        alpha[region] += weight*(cut-alpha[region])
        color[region] += weight[...,None]*(fg*cut[...,None]-color[region])
        # Publish only complete files while the local preview is serving them.
        with NamedTemporaryFile(dir=out, suffix='.webp', delete=False) as handle:
            staged = Path(handle.name)
        try:
            X.to_canvas(color,alpha).save(staged,lossless=True,method=6)
            staged.chmod(0o644)
            staged.replace(out/f'{name}.webp')
        finally:
            staged.unlink(missing_ok=True)
        print(name,flush=True)


if __name__ == '__main__':
    main()
