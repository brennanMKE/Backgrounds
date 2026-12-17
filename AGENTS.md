# AGENTS.md — Backgrounds

Hosts extra background image sets for Batty at **https://backgrounds.sstools.co**. Users add
`https://backgrounds.sstools.co/catalog.json` as a catalog URL in Batty's Settings.

This file is binding guidance for every agent session. `CLAUDE.md` only imports it. It
condenses what worked, and what didn't, while making Batty's eight built-in sets (the source
is `~/Developer/brennanMKE/Batty/docs/background-image-prompts.md`, which holds every prompt
written so far and is worth reading before writing a new set).

## Layout

- `prompts/NN-<set-slug>.md`: one file per set, holding the set's name, palette, rules block
  and eight prompts, each with the exact output path.
- `site/`: the web root. `site/catalog.json`, `site/index.html`, and `site/<set-slug>/` with
  `NN-<name>.png` and `NN-<name>-thumb.png`.
- `raw/<set-slug>/NN-<name>.png`: the generator's original output (about 1586 × 992), kept so
  an image can be upscaled again. `raw/_rejected/` holds failed attempts and is git-ignored.
- `tools/check-backgrounds.py` validates the catalog against `site/`;
  `tools/build-index.py` rebuilds `site/index.html` from the catalog.
- Images are tracked with Git LFS (`*.png`, `*.jpg`, `*.jpeg` under `site/`, `*.png` under `raw/`). Check
  `git lfs ls-files` lists them before deploying.

## Sets

- **Eight images per set**, so a set fills two even rows of four in the gallery.
- A set has one theme and one palette of one or two main hues plus a restrained accent.
- Don't repeat Batty's built-in sets: Future Cities, Cool Vehicles, Beautiful Landscapes,
  Deep Space, San Francisco, Circuit Boards, World Cities, Winter Snow. A new set can take a
  neighbouring theme (for example Harbor Nights, or Deserts at Night), not the same one.
- Write the whole prompt file first, then generate. Each prompt is: the set's rules block,
  then a two-to-four-sentence scene that says where the subject sits (right third, bottom
  fifth), what fills the calm area (smooth sky gradient, fog, still dark water), and the light.

## The design rules (every image)

An image sits behind lines of monospaced text, usually at 20 to 40 percent opacity over a dark
theme. Text must stay readable, and the picture should still look good faded.

1. **Dark.** Most of the frame in deep shadow, large areas close to black, only small soft
   highlights and nothing near pure white. When in doubt, go darker: night or late twilight
   beats daytime fog. Overcast and foggy daytime scenes came out mid-grey and were the weakest
   images behind text.
2. **Low contrast, muted, slightly desaturated**, one or two main hues.
3. **Calm upper-left two-thirds.** That's where text appears. Fill it with smooth sky, fog,
   haze, still water, soft gradients or soft out-of-focus light. Put the subject toward the
   right side and the bottom third.
4. **No fine, busy detail**: no wires, dense foliage, sharp branches, window grids, grain,
   noise, small repeating patterns or star fields, above all in the calm area.
5. **No text of any kind**: letters, numbers, signs, logos, brand marks, license plates,
   watermarks, frames or UI.
6. **No people facing the camera.** No real vehicle makes or models; vehicles, ships and
   hardware are original, unbranded designs.
7. **16:10 landscape.**

### The base rules block

Paste this at the top of every prompt in a set unless the set defines its own block:

> Background wallpaper for a terminal app, shown behind lines of monospaced text. 16:10
> landscape. No text, letters, numbers, signs, logos, brand marks, license plates, watermarks,
> frames or UI of any kind. Dark overall: most of the frame in deep shadow, with only small,
> soft highlights and nothing near pure white. Low contrast, muted and slightly desaturated,
> limited to one or two main hues. Keep the upper-left two-thirds of the frame calm and simple
> (smooth sky, fog, haze, soft gradients or soft out-of-focus light) because that is where text
> appears; place the main subject toward the right side and the bottom third. Avoid fine,
> busy, high-frequency detail such as wires, dense foliage, grain, noise, small repeating
> patterns or star fields, especially in the calm area. Soft focus, atmospheric haze and shallow
> depth of field are welcome. Cinematic, painterly photorealism. No people facing the camera,
> no recognizable real landmarks, and no real vehicle makes or models: every design is
> original and unbranded. The image should still read as a pleasant picture when shown at
> 20–40% opacity over a black background.

### When a set needs its own block

A set replaces the base block when its theme fights a rule. Keep every rule except the one the
theme has to change, and change it in a way that still serves rule 1 and rule 3. What worked:

- **Real places** (landmarks, city skylines): allow recognizable, geometrically accurate
  landmarks, and ask for an unretouched long-exposure tripod photograph, not painterly. The
  first painterly attempt read as illustration because it got its calm area by blurring the
  subject. Keep the subject sharp and small instead, and get calm from dark sky, low fog and
  still water. City lights read as soft distant glow, not sharp window grids.
- **Space**: allow a handful of small, dim, soft stars, only in the lower and right parts of
  the frame, never in the upper-left two-thirds; no Milky Way band. Nebulas dim, wide and
  smooth, without filaments or bright cores. Ships with smooth hulls and a thin rim light, no
  greebles. No real spacecraft, agency markings, ships from films or games, or recognizable
  planets.
- **Macro hardware**: extreme macro with very shallow depth of field. A small sharp area in the
  lower right, the rest dark bokeh. Unmarked chips, no silkscreen, no labels. Low-key studio
  light with a single rim light; at most one tiny LED glow. Not a 3D render.
- **Snow**: snow pulls every image toward white. Night, moonlight or late blue hour only;
  snow reads as dim blue-grey, never bright, and no large bright snow fields. Animals
  anatomically accurate; no holiday-card kitsch.

Write a set's block into its prompt file, under the set's heading, with a short paragraph on
why it differs from the base block.

## Generating with Codex

One `codex exec` per image works, four in parallel, about 40 s each:

```
codex exec --skip-git-repo-check -C <scratch-dir> -s workspace-write -o <scratch-dir>/last.txt \
  "Use your built-in image generation tool to generate exactly ONE image from the prompt below. \
Request the largest landscape size available, as close to 16:10 as possible. Do not write code. \
After the image is generated, copy the generated PNG file to ./out.png in the current directory. \
PROMPT: <rules block> <scene>" < /dev/null
```

Without `< /dev/null` it hangs reading stdin. Codex also keeps each image under
`~/.codex/generated_images/<session>/`. Landmarks are the most common failure: check each one
is recognizably right, and regenerate (or sharpen the scene text) when it isn't. Check that
objects make physical sense, not only that they lack text: the first payphone held its handset
with the mouthpiece turned away, and a "period" payphone came out as a modern steel prison
phone. Hands holding things go wrong often; a still life is safer. Figures seen from behind
read as goofy; show the gear instead. Keypads may carry their real digits when the scene needs
them (a payphone, a blue box), allowed by name in the scene text.

## Output

- **Exactly 3840 × 2400 pixels.** Generators usually can't produce that directly (Codex's
  image generation gives about 1586 × 992). Then:
  1. Generate at the largest size the generator offers, as close to 16:10 as it allows.
  2. Upscale 4× with Real-ESRGAN, using the official macOS release
     (`realesrgan-ncnn-vulkan-20220424-macos.zip` from
     https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0):
     `realesrgan-ncnn-vulkan -i in.png -o up.png -n realesrgan-x4plus -m <unzipped>/models`.
     It needs Metal, which Codex's macOS sandbox blocks, so run this step on the host, outside
     Codex. It's installed at `~/.local/opt/realesrgan/` (models in `models/`), with
     `realesrgan-ncnn-vulkan` on the PATH via `~/.local/bin`; about 40 s per image on an M4.
  3. If the source isn't close to 16:10, crop it to 16:10 first; never stretch.
  4. `sips -z 2400 3840 up.png --out NN-name.png`, then confirm with
     `sips -g pixelWidth -g pixelHeight NN-name.png`.
- **Format**: PNG preferred. JPEG at quality 90 or higher where PNG is too large; it uses
  `.jpg`, and the real type must match the extension.
- **Thumbnails**: never generate them. Make each from its full-size image at 480 × 300:
  `sips -z 300 480 NN-name.png --out NN-name-thumb.png` (add `-s format jpeg` for a JPEG).
- **Review** every image at full size and faded before it goes in the catalog: does it pass
  rules 1 to 5 at 30 percent opacity over black? Regenerate the ones that don't. Look for
  stray text, signage and logos, which generators add on their own.

## Catalog

`site/catalog.json`: `{ "sets": [ { "name": …, "images": [ { "title", "thumbnail", "full" } ] } ] }`.

- Paths are relative to the catalog and end up https. Each `full` is unique.
- A new set goes at the end of `sets`, its images in prompt order, 01 first. Titles are short
  (Batty allows up to 100 characters).
- Batty's limits: catalog 1 MB, 50 sets, 100 images per set and 1,000 per catalog;
  thumbnails 2 MB and 1024 px on the longest side; full-size 50 MB and 8192 px.
- **Never replace the bytes behind a published path.** Batty knows a downloaded image by its
  `full` URL; a changed picture gets a new file name.
- Every file the catalog names must exist, and every image under `site/` must be in the
  catalog. Before deploying, `python3 -I tools/check-backgrounds.py site/catalog.json` must
  print `OK`, and `python3 -I tools/build-index.py` rebuilds the gallery page.

## Deploying

`site/` is served from photon (`/var/www/vhosts/backgrounds.sstools.co`, Apache, set up by
the AWS project through Dumont). `scripts/deploy.sh` runs the checks, rsyncs `site/` there and
verifies `catalog.json`; `--dry-run` shows what would change. Deploy only when asked. After a deploy, `catalog.json` should return 200 with
`Content-Type: application/json`, and files must be world-readable (mode 644).

## Conventions

- No emojis in files or commits unless asked.
- Commit only when asked. Never commit secrets.
