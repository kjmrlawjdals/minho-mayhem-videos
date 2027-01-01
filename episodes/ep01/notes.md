# EP.1 뽁뽁이 박물관: production notes (2026-12-09, KST)

## Files
- ep01_final.mp4: 27.0s, 1080x1920, H.264 CRF18 + AAC 192k, ~41.7MB, about -13.2 LUFS integrated
- ep01_mobile.mp4: 27.0s, 1080x1920, ~2.75 Mb/s, ~9.6MB
- contact_sheet.jpg: 1 frame per second, 9x3
- shots/: shot1, shot2, shot3, shot4, shot5a, shot5b, shot6 .mp4 (raw 720x1280 generations)
- assets/: bori_sheet.jpg, livingroom_clean_plate.jpg, shot4_master.jpg (v1, unused), shot4_master_v2.jpg (Cam A master), shot1/2/3_start.jpg, shot5_start.jpg (unused), shot6_start.jpg (unused, had 2 Minhos), shot6_start_v2.jpg, shot4_lastframe.jpg, shot5a_lastframe.jpg, ep01_sound.wav (full synthesized soundtrack)
- refs/: 민호 and 지원 reference frames taken from /workspace/sample-short. The character-sheet paths given in the handoff could not be read from this agent.

## Generation count
- Images: 10. Bori sheet, clean plate, shot-4 master v1, master v2 (one re-roll), start frames for 1/2/3/5/6, and shot-6 start v2 (one re-roll because the first had two Minhos).
- Videos: 7, with 0 re-rolls: 1, 2, 3, 4, 5A, 5B, 6. All are 720p image-to-video and were upscaled in the edit. One extra request was turned away by the server with a 429 before it started.
- Shot 5 was split into 5A and 5B as the bible allows. 5A starts on the last frame of shot 4 and 5B starts on the last frame of 5A, so the same locked Cam A wide carries through.

## Edit (target -> source)
1. 0.0-3.5: shot1 0-3.5
2. 3.5-8.0: shot2 0.3-4.8
3. 8.0-12.0: shot3 0-5.0 at 1.25x
4. 12.0-16.5: shot4 0.5-5.0
5. 16.5-19.42: shot5a 0.5-4.0 at 1.2x, 125% crop (right side kept so the doorway stays in frame)
   19.42-22.5: shot5b 0-4.0 at 1.3x, 125% crop
6. 22.5-27.0: shot6 0.5-5.0
Video-model audio was nearly silent and was thrown away, as the bible says.

## Sound
Everything was synthesized from scratch in numpy (episodes/ep01/assets/ep01_sound.wav). No samples or outside music were used, so there are no licensing issues.
- Music: 115 BPM marimba and pizzicato groove in C (C-F-G-C). It stops dead at mom's first pop (16.73s), followed by ~0.35-0.4s of total silence, a rising slide whistle, staccato tiptoe marimba, a pop cascade when she sits, a 'boing', a marimba resolve chord (24.55s), and the glockenspiel do-mi-sol Minho theme (25.35s).
- SFX: bubble-wrap pops (noise burst, resonance and thud), squeaky toy, paws, wrap crinkle, tape zip, sparkle, ding, door latch, footsteps, box thump, breath 'sigh' noise, and laundry flutter.
- Loop: the first pop (0.30s) and last pop (26.55s) are the same sample.
- No dialogue, no subtitles, and no voice (the giggles and 'heup' breath from the script were not synthesized).

## Self-review: weak spots
- Shot 1: the finger in the foreground pressing the bubble is a large separate hand. It doesn't read clearly as Minho's own finger, since he sits behind holding a sheet.
- Shot 4: the master shows the cape on Minho's shoulders, not Bori's. Bori sits on the sofa without his cape, which breaks continuity from shot 3 (where Bori gets the cape). The cape comes back on Bori in shot 5B.
- Shot 4: an extra unwrapped potted plant appears center-left. Minho dives head-first into the box with his body lying out (red socks visible), not fully hidden under it. His face is never covered by plastic.
- Shot 5A: as mom enters, the box flips open and Minho effectively vanishes, leaving only a red sock and something dark inside the box. This is a small continuity glitch, readable as 'he's hiding in the box'. Mom's face is not hidden by the basket on entry; she carries it to the side.
- Shot 5 runs at 1.2-1.3x speed to fit 6s. The slapstick still reads, but it is brisk.
- 4->5->6 room details drift slightly (sofa bow and cushions). Shot 6 is a new angle, so the jump is acceptable.
- Mom enters through the right arched doorway: OK. Red sock on mom's head: OK (21.6s onward, slides off in shot 6). Star sparkle and sly eyebrow/wink at the end: OK. No text or logos seen.
