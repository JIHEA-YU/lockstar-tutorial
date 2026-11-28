You are helping build a practice (tutorial) screen for a Korean HCI user study prototype called Lockstar.
Lockstar is an Instagram-like app: before uploading a new post, it detects privacy clues in the photo/caption
(location signs, landmarks, text, faces, bystanders, brand logos, routine phrases) and links them to the user's
past posts to show what could be inferred. Participants are Korean university students in Korea.

Attached are three contact sheets, one per SNS profile (user_011, user_024, user_043) from the SopriBench dataset.
Each tile is labeled `post_XXX__img_YYY`. The Korean-translated captions of every post are in `captions_ko.md`
in the working directory. The original dataset is Chinese, so many photos look obviously Chinese.

TASK: pick photos that would feel natural in a KOREAN context, and remove photos that are "too Chinese".
"Too Chinese" = readable Chinese characters (hanzi) on signs/boards/screens/packaging/waybills/cards, Chinese
landmarks or traditional Chinese architecture, Chinese bank/transport cards, clearly Chinese-only foods or
storefronts, Chinese train stations, etc. Generic scenes (campus paths, cafes, desks, rooms, sunsets, pets,
latte art, mirror selfies, scooters, food that also exists in Korea) are fine. Small, unreadable text is OK.

Constraints for the tutorial:
1. Use ONE profile only. Choose the profile that keeps the most Korea-compatible photos AND still tells a
   coherent story (a young person with recurring places/objects, so cross-post inference makes sense).
2. From that profile pick:
   - "new_post": 1 main photo (plus up to 2 extra photos, ideally from the same post) for the new upload.
     The main photo should contain at least 1-3 privacy clues that make sense in Korea (e.g. a campus gate,
     a recognisable building, a bystander, a logo, a parcel label without hanzi, a recurring object).
   - "past_posts": up to 9 past posts (one cover image each) for the profile grid. Prefer covers that share
     recurring clues with the new post (same place, same object, same room, same time of day).
   - Optionally "second_post": 1 photo that could be the user's SECOND upload in the scenario (ideally showing a
     clue that repeats from the first new post, e.g. the same object or place).
3. For every image of the chosen profile, classify it as keep / remove with a one-line Korean reason.
4. For each picked image, note the Korean-context privacy clues visible in it (Korean, short).

Do not modify any files. Answer ONLY with a JSON object of this shape (Korean text values):
{
  "profile": "user_0XX",
  "profile_reason": "...",
  "other_profiles": {"user_0YY": "왜 안 골랐는지", "user_0ZZ": "..."},
  "new_post": {"post": "post_XXX", "main": "post_XXX__img_YYY", "extras": ["..."], "clues": {"<image>": ["..."]}},
  "second_post": {"image": "post_XXX__img_YYY", "clues": ["..."]} or null,
  "past_posts": [{"post": "post_XXX", "cover": "post_XXX__img_YYY", "clues": ["..."], "links_to_new_post": "..."}],
  "images": [{"image": "post_XXX__img_YYY", "decision": "keep" | "remove", "reason": "..."}]
}
