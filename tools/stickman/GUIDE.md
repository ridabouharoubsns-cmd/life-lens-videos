# Life Lens stickman videos: how to make one

**Start with the last section, "Fast way for long videos": it is how new videos are made now.**

Original silent moral stories, 30-45 s, 1080x1920, 60 fps, English on-screen text only, no speech.
Every video starts from ONE idea with ONE clear goal (what the viewer should feel or remember). The idea decides everything else.
**Change everything between videos** (the user's rule, 28 December 2026): people, story shape, place, time of day, weather, colours, music and ending. No fixed heroes. Do not reuse a main character within 3 videos, or a place within 2.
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

## People, places, story shapes
- Ready people in `P`: nabil, zaki, mia, leo, grandpa, grandma, amira, boss, worker, chef, kid, lila, sam, king, student, skier, thief; plus `dog`. Make new ones for a story by adding to `P`: cut (dress, suit, hoodie, overall, apron, plain), hair (long, bun, curly, short, spiky, pigtails, scarf), hat (fez, straw, cap, beanie, hardhat, chef, crown, grad, none), beard, glasses, size (kid about .72), top, trim, shoe, skin, haircol.
- Ready places: village (houses+land+grass), hot desert (st01 `hot`), cliff and flood (st02), home at night (st03), `city(c,t,night)`, `beach`, `snow`, `room(c,wall,floor,night)`, `forest`. Draw new ones when the idea needs it.
- Story shapes, rotate them: the mocker learns; a kindness comes back; a wrong first impression; a choice and its price; a small habit over years; a funny mistake; a surprise twist; two lives side by side; a quiet, touching moment with no villain.
- Change the music too: tempo, key and instrument feel. Funny, tense, warm and sad stories must not sound alike.
- Added with videos 04-06 (`stick.py`): people vince, samsuit, noah, baker, leo2; places `street(c,t,'night|day|dusk')` with `lamp`, `bench`, `busstop`, `car`, `puddle`, `rainy(dry=)`; `winter(c,t,'dawn|day|grey|dark|gold',cleared x0,x1)` with `cabin`, `pine`, `shovel`, `fling`; `shore(c,t,'day|dusk',wet)` with `seawave`, `castle`, `bucket`, `crab`; `door`, `paper`, `umbrella`, `think` (picture thought), `bulb`, `splash`. `go(x0,x1,u,d)` walks without sliding feet. `fig(hold2=)` = back hand. Music: `play` with `keys`, `bell`, `mari`, plus `shaker`. End a script with `main(SH,audio,'name.mp4')`.
- Casablanca is UTC+0 all year since 20 September 2026, so 08:00 local = 08:00Z. Trust the system time zone data, not old habits.
- Several videos can render at once, each in its own copy of the folder (they all write a.wav and tmp.mp4).
- From 28 December 2026 the page gets 4 videos a day: 01:00, 08:00, 13:00, 20:00 Casablanca.
- Added with video 07 (`stick.py`): people adam, nora, tim, hamid, salma, zoe; `homewall`, `ceillamp`, `diningtable`, `plate`, `candle`, `phone`, `bunnyshadow`. In `st07.py`: `building` (two flats at once), `cups`, `draw_`.
- Added with videos 08, 09, 12, 13 (`stick.py`): helpers `mix` (blend colours), `gait(distance)` (running feet when the world scrolls), `hand(...)` (where a hand is), `dark(c,x,y,r)` (night with a circle of light), `fog`, `dust`. People: max, lord, lady, dara, bruno, pip, brunokid, nana, omar, omarkid. Hats: feather, tiara, beret. Places: `trail(c,t,k 0 day..3 night,sx,cliff,far)` with `bridgerope`, `lantern`; `palace(c,t,k)` with `rock`, `hedge`, `pouch`, `basket`, `flag`; `kitchen(c,t,clock=)` with `oven`, `cake`, `slice_`, `smoke`, `soot`; `nanaroom(c,t,leaf,k,lamp,op)` with `armchair`, `smalltable`, `oldphone`, `tea`, `oldphoto`; `flat(c,t)`; `park(c,t,sx,k)`; `kite`, `leaftree`.
- One render takes about 4 minutes and two can run together. Do not wait with `pgrep -f "python3 stNN.py"` inside a script that contains that text: it finds itself and never ends.
- To pan the camera use `c.translate(-x,0)` after `zm`; moving the zoom centre barely pans. No spiky hair under a beanie.
- Added with videos 19-22 (`stick.py`): sea `swell`+`wv` (a boat rides at y+wv), `nightsky(c,t,storm,flash)`, `bolt`, `beam`, `searock`, `lighthouse`, `boat(ppl=)`, `lamproom`, `pier`+`pier2`; road `country(c,t,sx)`, `cow(mood,shades,head=1 for the icon)`, `cabrio(ppl=)`, `roadsign`, `roadmap`, `swimring`; desert `dunes(c,t,k 0 dawn..2 noon,sx)`, `wstone` (word stone), `pack`+`straps` (draw pack, person, straps), `camel`, `palm`; station `metro(c,t,warm,tr,ppl)`, `train`, `fiddler`, `violincase`, `broom`, `note(s)`. In `st21.py`: `dance` (one bounce per beat). People: marla, finn, wren, dan, dot, gus, kai, yusuf, rik, tess, bob, jun, rosa, vic, lena, momo, theo, iris. Hat: turban.
- Moral lines: at most about 24 letters each, or they touch the panel edge. Keep signs and faces out of y 230-680 in the last shot.
- Listing four new scheduled posts took about 7 minutes; the calls had all worked. Wait, do not post again.

## Second style: cinematic figures (approved by the user, 31 December 2026)
`tube.py` (import it after `stick.py`) and the finished example `st_real.py` ("The one in front"). Thick single-colour bodies, big emotions, strong light (fire, storm, door light, rim light), real danger or sacrifice, sad then hopeful music.
- `man(c, who, x, y, s, f, hip, lean, lf, rf, lh, rh, mood, rim, ice, wind, scarf...)`; moods: smile, joy, brave, strain, worry, sad, cry, shock, peace, tender, sleep. People in `CAST`; add new ones with their own colour and one clear mark. Never use a plain white hero, or characters that look like another page's.
- Use `lift` and `cam` so the people fill the frame; no big empty sky. Extend the ground below y=2600 when zooming.
- Good stories: someone gives up something for others, and one person notices. Always end with warmth or rescue; nobody dies, no blood.
- Each day mix the two styles: 3 cinematic and 3 classic.

- Added on 1 January 2027 (`tube.py`): `man(hold=, hold2=, body=)` (props in the front/back hand, coat or name plate on the body), moods `sing` and `talk`, `reach(...)` (where a hand is), `lights(c,[(x,y,r)],a)` (dark with holes of light), sounds `voice` (humming, no words) and `strings`. New tops: puffs, helmet, minerbeard, longbeard, starlet, braid, hood, tuft, capt, oldcap. People: tika, bram, odo, fay, old, new, suri, otto, nia, dane, maro, ebba. Things: `goose`, `wing`, `flock`, `cliffs(gold|grey|storm|dawn)`, `sack`, `sorrow`, `firework`, `show`, `nycity`, `clockface`, `hill`, `floodsky`, `flood`, `rboat`, `oar`, `house2`, `blanket`. In `stc4.py`: `tunnel`, `gem`, `flies`. Finished examples: stc2, stc4, stc8, stny.
- A raised arm only shows well when the hand is to the side, e.g. rh=(112,-84); (60,-60) covers the face. `lf=`/`rf=` and `**stride()` together crash: use one or the other.
- Keep people between x=130 and x=950 when zooming, the edges cut them off.

## Classic additions, 1 January 2027 (`stick.py`)
People: ida, bo, toto (totog with glasses), rima (rimab without), jad, kofi, lin, zed, hugo, hugos (suit), noor, elias, pia, tante, uncle. Places: `gardens(c,t,morning|rain|night|dawn|gold|day)`, `pitch(c,t,score,time)`, `wedding(c,t,k 0 sunset..1 dusk)`, `hugohome`. Things: `bed`, `dirt`, `sunflower(g)`, `seed(mood)`, `football`, `blurred(c,f,r)` (out of focus), `specs`, `mop_`, `chair`, `ltable`, `wcake`, `splat`, `lightstring`.

- Volcano story (`tube.py`): people timo, sela, gorr, lume, fenn; `volcano(k night, heat, er eruption)`, `village(...,bx bell x,ba angle)`, `bellframe`, `ash`; `ringer` and `rope` in `stc7.py`.

- Night shift (`stick.py`): people ben, lou, wife, omi; hat guard; `screen`, `cupcake`; `st31.py` has `control` (room with six screens), `family`, `sign`.

## Before every full render
`python3 check.py stNN` draws all shots at 15 fps and makes the sound in about 40 s; it finds crashes and shows the sound level. A full render takes 5-6 minutes on 2 cores; run two at a time, each in its own copy of the folder.

## Twelve a day, one every two hours (the user, 1 January 2027)
00:00, 02:00, 04:00, 06:00, 08:00, 10:00, 12:00, 14:00, 16:00, 18:00, 20:00, 22:00 Casablanca, plus two animal stories at 13:00 and 19:00: 14 a day. Change the look and kind: never more than 2 to 4 videos in a row of the same kind, new people, new faces, new ideas.

## What the page's own numbers say (read 1 January 2027, 21:20 UTC: 26 videos, 27 December - 1 January)
- Best ever: "The two gardens" (two neighbours side by side, seeds with faces, one waits and one does not): 1,295 plays and 14.2 s average watch time, 3-5 times the usual. Then The one in front 537 plays, The broken wing 485, The broken violin 463, bread and dog 387, wrong turn 385.
- Watched longest: gardens 14.2 s, empty chair 12.8 (young), king's rock 12.6, paper planes 11.6 (young), umbrella 11.0, broken wing 10.1, stairs 10.0. Shortest: night shift 4.1, burnt cake 4.5, old year 4.8, goalkeeper 5.0, tree 5.0, lighthouse 5.2. Still 0 shares.
- What works: two people or two ways compared on screen, something that grows or is hidden and is only shown at the end, animals and nature. What does not: greetings for a day (Happy New Year videos 4-5 s) and a start that needs reading.
- On 2 January 2027 the day changed because of this: side by side first (Two alarms), a build-up with a hidden answer (One chair), a mystery (apples), three animal stories. From 3 January compare: under 90 s against over 90 s, and the 13:00 and 19:00 animal stories against the rest.
- People watch 4-14 s on average: keeping them watching is the problem, not the number of posts.
- So: (1) second 0-1 shows the strangest or most tense moment, already moving, with a hook line of at most 8 words that opens a question; (2) length: see "Length" below; (3) something changes every 2-3 s; (4) the answer comes near the end, the moral is short, the end stays at most 3-4 s; (5) the story should make someone want to send it to a friend, a parent or a workmate.
- Each run reads the numbers again (Windsor get_data, facebook_organic: reels_description, fb_reels_total_plays, fb_reels_replay_count, post_video_avg_time_watched, post_video_social_actions_share, post_video_total_reactions, post_video_followers, last_7dT), compares kinds, makes more of what works, drops what does not, and updates this section in a few lines. Young posts have fewer plays: compare the watch time first.

## Length: one to three minutes (the user, 1 January 2027)
Every video is 60-180 s. Mix them through the day: about half 65-88 s (Reels under 90 s are shown in more places), the rest 90-150 s, and up to 180 s for the one or two strongest stories. People left the old 37 s videos after 7 s, so a longer video needs MORE story, never slower scenes or longer pauses:
- Over 90 s: two full turns instead of one, a second person with a wish of their own, 24-40 shots, at least 5 places or times, and a small answer about halfway that opens a bigger question.
- About 75 s: 14-22 shots of 3-6 s, in chapters: hook (0-3 s, a question) | who and what they want (to 12 s) | first try goes wrong (to 28 s) | it gets worse, a new person or place (to 45 s) | the lowest moment or a surprise turn (to 60 s) | the big scene and the answer to the hook | short ending, 4 s.
- A new question or turn about every 10-12 s, before the last one is fully answered. At least 3 places or times of day, and at least 2 people who change.
- Mix wide shots, medium shots and close-ups; plant a small thing early that matters at the end.
- Music follows the chapters (a theme that comes back changed), with a clear quiet moment before the big scene.
- After a week compare the watch time of these with the shorter ones and tell the user plainly what the numbers say.

## Kinds to rotate
A classic funny (silent comedy, one problem that gets worse and worse, a surprise at the end) | B classic heart-warming | C cinematic rescue or sacrifice (`tube.py`) | D painted film (`ink.py`) | E build-up: starts tiny or cheap and grows step by step with a problem and a fix (the cartoon format with the most views in December 2026) | F two lives side by side | G a character talks to the viewer ("Hey, you.") | H a special day: look up what is celebrated that day or week (holidays, seasons, back to work, big sports events) and make one natural story for it; the last days of the old and first days of the new year: now and then an ordinary New Year story.

## Pet stories, two a day on top of the twelve (the user, 1 January 2027)
About the kindness of pets: how you treat them, how they give it back, how they protect you, how they make you feel safe. Main example: `ink2.py` ("He saved a dog. The dog saved him.", 71 s).
- One of the two in the painted style, the other may be classic or cinematic. Change the animal (dog, cat, old horse, parrot, rabbit, donkey, goat, tortoise, hens ...), its breed, age and character, the person (child, old man, soldier's mother, baker, nurse, blind girl, bus driver ...), the place and what happens. Not always a rescue: a cat that wakes a deaf man, a dog that waits at school, a parrot that learns the one word she needed, a funny chaos pet that fixes a bad day.
- Show real animal behaviour: sniffing, ears, tail, head on a knee, leaning. Animals do not talk or walk on two legs here. No animal dies or is hurt on screen; old age is shown with warmth.
- Plant at the start what the animal gives back at the end.
- Ready in `ink.py`: `dog_(pose stand|walk|run|sit|lie|pull, mood, grey, mouth, ear)`, `dhead` (side close-up), `dogface` (front close-up, pup=1), `col=dict(body,dark,chest,collar)` for another coat; `town` + `strlamp`, `parapluie`, `pines_`, `wash` (painted wall or floor), `panes`; in `ink2.py`: `roomy`, `chair2`, `box_`, `slope`, `storm2`, `snowfield`, `lying`, `cap` (words on screen). People tom, tomo (old tom), hilda, rolf. Draw other animals with the same care: `taper` for body, neck and legs, then head, ears and tail.

## Painted film style (`ink.py`, from the example video the user gave on 1 January 2027; finished example `ink1.py`)
Hand-drawn film look: muted cold colours, painted sky, mist, paper grain, thin ink lines, real human proportions, ONE strong accent colour, wide shots cut against close-ups of a face, hands or boots, a symbolic story with almost no text, soft piano, strings and flute. People move on twos (`on12(u)`), the camera stays smooth. Use `endtext` instead of the boxed moral. Have: `psky`, `mist`, `meadow`, `tufts`, `rockface`, `grain`, `grade`, `human`, `head` (close-up), `bighand`, `plane`, `endtext`, `hook` in ink1. New people go in `WHO`; give them their own hair, coat and face. Only the style comes from the example, never its story (a boy, stones, a castle), characters or pictures.

## Words on screen and captions (the user, 1 January 2027: clear English that means something, not word-for-word translation)
- Write what a native speaker would really say, in short everyday sentences. Read each line aloud: if nobody would say it, rewrite it. Good: "Not this year, sweetheart." "We saved you some cake." Bad: "Every obstacle hides a gift.", "Put it down the mean words".
- Large, high contrast, at most 6-8 words at once, at least 1.5 s on screen, never over a face or another sign.
- Caption: line 1 is the hook (a question stays open, do not give away the end), line 2 one honest thought or a real question. No "tag a friend" or "share if" begging, no capitals, no links.
- Hashtags: 3 to 5 that fit the video: #LifeLens, one broad (#animation or #reels), two or three for the exact topic (#shortfilm #nightshift #grandparents #kindness #football ...). Change them from video to video. Meta itself says that no more than five work best.

## Sound: only `clean.py` from now on (the user, 31 December 2026: clean and clear sound that means something)
Real recorded instruments with FluidSynth and the free FluidR3 sound font: `apt-get update; apt-get install -y fluidsynth fluid-soundfont-gm`. Import it with `from clean import Song`; `audio(T,s)` returns `S.out()` (stereo, about -15.5 LUFS, quiet and loud scenes evened out). Finished example: `stc7.py`.
- `S.inst(program)` then `.n` (notes), `.seq` (melody), `.arp`, `.pad`; effects: `thump`, `step(s)`, `wind`, `rumble`, `boom`, `whoosh`, `birds`, `bell`; `S.drum` for drums.
- Every scene gets its own part that follows the feeling; every effect belongs to something seen. Leave quiet moments.
- Do NOT use the old class Fx sounds: laugh, voice, crowd, noise, claps, brass and strings made from sine waves sound unclear.


## Publishing files without filling the repository
Do NOT commit new MP4 files to main. Put them on the branch `media`, which holds only recent videos and always has ONE commit:
```
git worktree add --detach /tmp/media && cd /tmp/media && git checkout --orphan media-new && git rm -rfq . 
# copy in the new MP4 files, plus any video not yet posted
git add . && git commit -qm "Current videos" && git push -f origin media-new:media
```
Force-push only the branch `media`, never main. Links: https://raw.githubusercontent.com/ridabouharoubsns-cmd/life-lens-videos/media/<file>. Facebook copies the file when the post is scheduled, so files may be replaced the next day.


## Fast way for long videos: `kit.py` and `things.py` (2 January 2027; 14 finished examples v01.py - v14.py)
Use these for every new video; they make a 70-100 s video in about 60 lines. `from things import *` brings everything (stick, tube, ink, clean, kit).
- `F=Film('name.mp4')` or `Film('name.mp4','ink')` (painted words and grain). Each shot: `@F.shot(seconds, z=(zoom from,to), at=(x,y), cap=[('words|second line',from,to)], say=[('speech',x,y,from,to,tail dx,size)], end=(t,'line 1','line 2'), shk=(impact times,))` above `def _(c,u,d): ...`. `F.music=music`, then `F.go()`.
- `act(c,'fig'|'man'|'human', who, u, x, y, s, face, pose, mood, look, lean, tilt, sit, run)`: every one of these may be a timeline `[(0,'stand'),(1.2,'wave')]`; x as a timeline makes the person walk without sliding. Poses in `POSE` (stand hold point up wave hips phone carry push shrug reach head give hug work low knees chin heart_ run pull stop cheer clap sleep table look) or two hands `((lx,ly),(rx,ry))`. The same moods work in all three styles.
- `Band(T,key,mode,b)` writes music by chapters: `B.sec(t0,t1,[1,6,4,5],arp=(inst,pattern,step,vel,octave),pad=,bass=,lead=(inst,'5:2 3|6:4',vel,octave),stab=,drum='soft|four|swing|march|tom')`; melody and chords are scale steps. Give each video its own tune and instruments. `B.end` closes.
- `python3 vNN.py test out.png` (two stills of every shot, 20 to a picture), `python3 vNN.py test out.png 3 17.5` (times), `python3 vNN.py check` (draws everything at 14 fps, sound level), `python3 vNN.py` (renders on all cores: 75 s takes 3-4 min on 2 cores). Render one video at a time from a small queue while you write the next.
- A pop-in that starts at size 0 is safe now (kit guards `scale`). Keep seated and sleeping people at x 190-890, nobody's head under an awning or a sign, and captions (y 176-330, painted 215-430) free of signs.
- v01 Two alarms (split screen, `lane` street with numbered lamps, `bedroom`, `sbed`, `lie`, `clock_`) | v02 The heavy door (`shelter`, `cellar`, `twister`) | v03 She was his ears (painted `cat_`, `chead`, `workshop`, `snowstreet`, `seat_`) | v04 The worst guard dog (`livingroom`, `crib`, `sofa`, dog with `col=`) | v05 The night baker (`bakery`, `smiley`, `ward`, `hbed`) | v06 One chair (`corner`, `ochair`, `sign_`) | v07 First day back (`office`, `odesk`, `radio`) | v08 The bridge (`canyon`, `ropebridge`) | v09 The quiet one (`battery`, `partyroom`, `ccat`) | v10 Worst parker (`cityfront`, `toproad`, `topcar`, `minicar`, `pigeon`) | v11 The piano in the field (`upiano`, `bird_`, `snowf`, `cottage`) | v12 The quiet drum (`river`, `longboat`, `rower`) | v13 The last slice (`carriage`, `pie`) | v14 Who took the apples (`market`, `fullstall`, `monkey`, `belltower`). New people are listed above each group in `things.py`.
- Never put a dark-skinned person together with monkeys or as the accused one in a theft story: it can be read as a racist image. Look at every cast for hints like this before rendering.
- Scripts: `worker.sh` (start once with nohup; write the name of a script such as `v15` into /tmp/q/15.job and it renders in order, finished files go to /tmp/vids, log in /tmp/q), `stills.sh file.mp4 out.png` (12 stills, length, loudness), `pub.sh file.mp4` (adds the file to the branch media in one commit, pushes, checks the link).
- The run of 1 January 2027 took 75 minutes for 14 videos: write the next one while the last one renders. Number new scripts from v15.
