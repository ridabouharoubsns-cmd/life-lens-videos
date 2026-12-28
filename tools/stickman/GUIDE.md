# Life Lens stickman videos: how to make one

Original silent moral stories, 30-45 s, 1080x1920, 60 fps, English on-screen text only, no speech.
Characters: `nabil` (red fez, orange vest, patient and kind) and `zaki` (straw hat, purple striped shirt, mocks first, learns later).
Never copy another page's story, characters or footage.

## Setup
`pip install --break-system-packages cairocffi opencv-python-headless numpy pillow`; ffmpeg must exist. Run inside this folder.

## Files
- `engine.py`, `stick.py`: drawing (fig, tree, sky, sun, cloud, houses, land, grass, rain, fall, butterfly...), sound (class Fx), and `hd(SH, audio, out, only=[times])`.
- `st01.py`: the finished example ("The tree"). Copy it to `stNN.py` and write new scenes and sound for the new story.
- `fig(...)`: x,y is the ground point; lf/rf are feet from it; lh/rh are hands from the shoulder; face=-1 mirrors; mood: smile, laugh, sad, shame, kind, calm, hot.

- `stick.py` also has (from videos 02 and 03): moods `shock` and `angry`, the `thief` character, `dog`, `bread`, `heart`, `bubble`, `pill`, `moral`, `block`, `water`, `stars`, `moon`, `puff`, and sounds `tune`, `bark`, `whine`, `crickets`. See `st02.py` (cliff, steps, `climb`) and `st03.py` (house, night, sack) for use.
- Test any times: `python3 stNN.py test out.png 1.5 8 20`. Before the full render, draw every shot at 30 fps once to catch errors early.

## Steps
1. Pick the next story not marked done in `STORIES.md`.
2. Run the test mode, LOOK at the frames, and fix cut-off heads, floating objects and overlapping text.
3. Render, check length and sound level, look at 3-4 stills from the final file.
4. Save as `videos/stick-<name>.mp4` with a new name each time, mark the story done with the date and post id, commit and push to main.
5. Public link: https://raw.githubusercontent.com/ridabouharoubsns-cmd/life-lens-videos/main/videos/<file>

## Natural motion (use in every new video)
Helpers at the end of `stick.py`: ein, eout, back, spring, bounce, antic, jump, lag, cam, shake.
- Nothing moves at constant speed except walking, clouds and rain. Reaching and stopping: `eout` or `back`. Falling: `ein`, then `bounce`.
- After scheduling, `list_scheduled_posts` can stay empty for 2-3 minutes while Facebook processes the video: wait and list again, do not post twice.
- Before a big action, a small move the other way (`antic`, or the crouch in `jump`). After landing, the hips sink, then recover.
- Hands, head and hat follow the body about 0.08 s later (`lag`).
- Hold a face 0.3-0.5 s after the event before changing mood, so the viewer can read it.
- Slow push-in (`cam`) at the key moment only; `shake` for impacts only.
- The first 2 seconds must already show the conflict or something odd. No slow intro.
