# Backgrounds

More background images for [Batty](https://batty.sstools.co), the macOS terminal multiplexer,
hosted at **https://backgrounds.sstools.co**.

Batty ships with eight built-in sets. This site hosts more, as a background catalog Batty can
load.

## Use it in Batty

1. Open **Settings** and find the background catalog URL field.
2. Enter `https://backgrounds.sstools.co/catalog.json`.
3. The sets from this site show up next to the built-in ones. Pick an image to download it and
   apply it to a Session.

## What's here

```
Backgrounds/
├── AGENTS.md          # how images are designed, generated, processed and published
├── prompts/           # one file per set: its palette, rules block and eight prompts
├── raw/               # the generator's original images, before upscaling
├── tools/             # check-backgrounds.py (catalog checker), build-index.py (gallery page)
└── site/              # the web root deployed to backgrounds.sstools.co
    ├── catalog.json   # the catalog Batty reads
    ├── index.html     # a gallery page built from the catalog
    └── <set-slug>/    # full-size images (3840 × 2400) and 480 × 300 thumbnails
```

## The images

Every image is a 3840 × 2400 (16:10) PNG or JPEG designed to sit behind terminal text, usually
at 20 to 40 percent opacity over a dark theme. They are dark, calm and low contrast, with their
subject toward the lower right and the upper-left two-thirds left simple, because that's where
text appears. The full guidance is in [AGENTS.md](AGENTS.md).

## Catalog format

```json
{
  "sets": [
    {
      "name": "Harbor Nights",
      "images": [
        { "title": "Pier in the Fog", "thumbnail": "harbor-nights/01-pier-fog-thumb.png", "full": "harbor-nights/01-pier-fog.png" }
      ]
    }
  ]
}
```

Paths are relative to `catalog.json`. Batty identifies an image by its `full` URL, so a
published file is never replaced in place: a changed picture gets a new file name.

## License

- **Images** (everything under `site/` and `raw/` that is a PNG or JPEG) are licensed under
  [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
  Credit: "Backgrounds by Brennan Stehling, https://backgrounds.sstools.co".
- **Everything else** (prompts, documentation, catalog and scripts) is under the MIT License in
  [LICENSE](LICENSE).
