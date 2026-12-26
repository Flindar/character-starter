# character-starter

Two simple 3D heroes in code, a viking and a plague doctor, and one command that turns them into a finished vertical video: hit, effect, turn, editor panel and sound. No downloaded models, no gaming GPU.

![Viking and plague doctor](example.jpg)

![Finished video frame](panel.jpg)

## You need

- Windows with Chrome or Edge
- [Blender](https://www.blender.org/download/), tested with 5.3.1
- [ffmpeg](https://ffmpeg.org/download.html) in your PATH

## Make a video

```powershell
powershell -ExecutionPolicy Bypass -File make.ps1 -Hero viking
```

or `-Hero doctor`. You get `viking.mp4`: 6 seconds, 1080 x 1440, 30 fps, with sound. It took about 9 minutes on a laptop with a Ryzen 5 7430U and integrated graphics.

Look at a few frames first:

```
blender -b -P heroes.py -- --hero viking --out test --still 0,17,24,32,94
```

## Make your own hero

- `viking()` and `doctor()` in `heroes.py` build the body. Copy one of them and change it
- `pose(f)` is the whole animation. Every pose comes from the frame number
- `HIT` is the frame of the impact for the body, the effect and the camera shake. The sound time is in `make.ps1`: frame 24 is 0.8 seconds
- your name for the panel: change `@yourname` in `heroes.py`

Prompt for an AI agent that can run programs on your computer:

> Read heroes.py and shapes.py. Add a new hero: [your idea]. Keep a bold silhouette that reads at thumbnail size. Render frames 0, 17, 24, 32 and 94, look at the pictures, name the weakest part and fix it. Repeat three times, then run make.ps1.

## Files

- `shapes.py`, `hand.py`, `fx.py`: shapes, the hand and the effects
- `heroes.py`: both heroes, the motion, camera and light
- `panel/`, `sound.ps1`, `render.ps1`: panel, sound and video
- `make.ps1`: runs everything

## The set

Start here: [character-starter](https://github.com/Flindar/character-starter), a simple viking and a plague doctor, one command to a finished video

1. [blender-shapes](https://github.com/Flindar/blender-shapes): build a detailed object from Python
2. [blender-hand](https://github.com/Flindar/blender-hand): a realistic hand that holds something
3. [impact-fx](https://github.com/Flindar/impact-fx): ice, shockwave, sparks and lightning
4. [mouse-orbit](https://github.com/Flindar/mouse-orbit): turn any model like a person with a mouse
5. [parallel-render](https://github.com/Flindar/parallel-render): render with several Blender processes, stop and resume
6. [studio-hud](https://github.com/Flindar/studio-hud): put it inside a 3D editor panel
7. [hit-sounds](https://github.com/Flindar/hit-sounds): make the sound
8. [html-to-mp4](https://github.com/Flindar/html-to-mp4): turn the page into a video

This is a cleaned up, simplified version of the code behind the character videos on [@8Flindar8](https://x.com/8Flindar8). It was written with Claude. The full characters from the videos are not included.

MIT license.
