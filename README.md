# Lockstar practice tutorial

This is a copy of `lockstar-prototype-src` (synced with the 2026-11-28 version). All features stay the same; only the **profile and posts** were swapped for data from the SopriBench profile **user_043**.

## How to run
    cd lockstar-tutorial
    py -m http.server 8000
    # open http://localhost:8000

## No study logging (differs from the original)
The original's study-logging code is removed on purpose because this is practice only: no participant-code screen, no Google Sheet sending, no local log storage, no 10-second researcher menu, no `/admin` log viewer, and no "기록 저장하고 과제 종료" item in settings. `build/patch_html.py` strips these every time it rebuilds. Without the researcher menu, the scenario switch in settings is hidden; reload the page to start over.

## What changed
- Profile: `siin.film` (시인 · 필름 일기), an office worker in Pangyo with a ragdoll cat. The Chinese place names in the original data (Suzhou, Nanjing, etc.) were changed to Korean ones (Pangyo, Daejeon, etc.).
- Photo selection: Codex chose which photos to keep, excluding images with too much Chinese context such as Chinese characters, Chinese landmarks, or Chinese waybills. Its reasoning is in `build/codex_photo_selection.json`.
- Profile grid: 7 past posts (q1–q8, with no q4. post_004 was a trip to Wuzhen and Jiaxing and was excluded entirely). Posts are labelled by date (e.g. "11월 8일 게시물"), as in the original.
- First new post: post_009 (living-room sofa + desk + chair, 3 photos). Clues: 반려묘 (cat), 잡지 (magazines), 러그 (rug), 책장 (bookshelf), 로고 (logo), 캡션 (caption).
- Second post: post_002 img_001 (cat eating at the window). Clues: 반려묘 (cat), 사료 (cat food), 창밖 (window view), 캡션 (caption). The same cat showing up again is what drives the "last time you…" recall.
- Inpainting: done locally in Python (smooth fill + fine-grain noise) with no external API. The result is simpler than the original's AI inpainting.

## Rebuilding (when the original changes)
- `build/patch_html.py <copy of the original index.html>`: converts the original prototype into this version. Copy `lockstar-prototype-src/index.html` somewhere, run the script on the copy, and put the result here as `index.html`. Each replacement checks it matched exactly, so the script stops with an error if the original changed in a place it edits.
- `build/make_assets.py <user_043 image folder> assets/tut`: regenerates the photos, crops, and patches

## Small code changes besides data
- Supports a different main photo size for each scenario (IW/IH and the photo size stored with each upload)
- `slideFx`: skips effects without a box (warning-only clues) on extra photos
- Shows "이 사진에서는 새 단서가 없어요" (no new clues in this photo) for photos with no clues
