# Buddha pictures by verse

`image-verse-map.json` says which picture to show beside which verse of the Confession of Downfalls (text 06 of this vault, `1-SOURCES/Text/06-ལྟུང་བཤགས།-bo.md`).

- `rows`: one row per showing, one Buddha per verse of homage, 35 in all. Show `image` from `start_verse` to `end_verse`, inclusive.
- Rows are in display order (`order`). Where no row covers a verse, keep the last picture. No picture is linked before `1-2` or after `1-13`.
- `seconds` is `null` in every row: the chanting has not been measured. Follow the verse. No picture is shown for less than `min_seconds` (3); if a verse ends sooner, catch up during the next verses.
- Verse ids are the block ids of the text without the leading `^` (`1-3a` is `^1-3a`), the same in the Tibetan, English (`en-plain`) and Chinese (`zh-plain`) files. They are not valid for text 22, which repeats the same homages under other ids.
- Full address of a picture = `base_url` + `image`. Pictures are square WebP, 720 x 720. The addresses work once this folder is on the `main` branch on GitHub.
- `kind` is `final` in every row: these are finished coloured pictures, not sketches. If a picture is replaced, the row keeps its `image_id`.
- `version` changes whenever the list or a picture changes. GitHub may serve an old copy of a file for about 5 minutes after an update.

The pictures are Tibetan woodblock prints (Three Hundred Icons) coloured by machine. Body colours follow Tsongkhapa, `སངས་རྒྱས་སོ་ལྔའི་མངོན་རྟོགས།` (collected works, Zhol edition, vol. 11, pp. 672-674, https://library.bdrc.io/show/bdr:MW635_27E49B), read from the scans. Colours of robes, haloes and landscape are free choices. No specialist has reviewed the pictures or the mapping yet.

**Rights.** The woodblock prints come from Himalayan Art Resources (himalayanart.org), which allows personal, educational and non-commercial use with citation. Check with them before any other use. The thangka details in `sku-par-so-lnga/color/` are cropped from "35 Buddha.jpg" by Birajz, Wikimedia Commons, CC BY-SA 4.0.

`sku-par-so-lnga/` keeps the full set the pictures were made from: uncoloured prints of both systems, the thangka details, the coloured prints with their borders, and a comparison page (`index.html`). The app does not need it.
