# vcop3-recomp translations

Fan translations of Virtua Cop 3's in-game text for [vcop3-recomp](https://github.com/KG2G/vcop3-recomp).

The game's own subtitles are pictures. vcop3-recomp hides a subtitle picture and draws the translated line in its
place, in the game's own subtitle style; the words in the game's pictures (the how-to-play panels, the calibration
screen, ...) are repainted the same way. This repository holds those translations, one text file per language.

**Nothing from the game is in here**: no pictures, no game files, and not the original English or Japanese lines.
Only the subtitle IDs (like `N010_000`) and the translations people write.

## Using them

The vcop3-recomp launcher downloads the pack for its language setting from here (Game files), into
`translations/<code>.txt` in the install folder. The game is in English without one. Japanese plays the game's own
Japanese version; its pack holds only the words that version keeps in English.

Languages: Deutsch (`de`), Français (`fr`), Español (`es`), Italiano (`it`), 日本語 (`ja`), 한국어 (`ko`), Русский (`ru`),
简体中文 (`zh`). They are machine-assisted first versions: corrections from native speakers are welcome.

## Files

- `subtitles/_template.txt`: every subtitle ID and every word in the game's pictures (like `RELOAD`), empty. Copy it
  to start a language.
- `subtitles/<code>.txt`: one language each, named by its code: `de`, `fr`, `es`, `it`, `ja`, `ko`, `ru`, `zh`, ... (`ja`: only the words the Japanese version keeps in English)

## Format

```
# a comment
N010_000 = The translated subtitle
N010_010 = A subtitle on two lines:\nthis is the second line
N010_020 =
```

- One subtitle per line: its ID, ` = `, then the text. UTF-8.
- `\n` starts a new line inside a subtitle.
- An empty line keeps the game's own subtitle there, so a language can be filled in bit by bit.
- IDs marked "(Japanese only)" in the template exist only in the Japanese version of the game.
- Named entries (`RELOAD = ...`) are words drawn in the game's own pictures, in the game's style; keep them short.

## Translating

To see what a subtitle says, look at it in your own copy of the game: a vcop3-recomp option to save the subtitle
pictures from your installed game is planned. Please don't paste the original lines into this repository.

Before sending changes, run `python3 tools/check.py`: it lists unknown IDs, broken lines and other mistakes.

## License

The translations are licensed under [Creative Commons Attribution-NonCommercial 4.0](LICENSE) (CC BY-NC 4.0):
share and change them freely, with credit to the translators, but not commercially. By sending a translation you
agree to release it under this license. The license covers the translators' own words only; Virtua Cop 3 and its
script belong to their owners.
