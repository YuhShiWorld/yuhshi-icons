# YuhShi stickers, glossy and colourful

Owner, 2026-12-17: "The emojis, stickers, gif build by YuhShi should be stylish, glossy and looking good like the gifts
design except for those that must remain plain", then "Should be colorful too not just all same color".

The drawings stay in `ui/tools` (the plain line `sticker-*` icons, used where a small plain icon is needed, like the
picker's tabs). `stickers/tools/gloss.py` paints each one in the YuhGifts style: its own colours per shape, lit from the
top left, the gift gloss and soft shadow. `stickers/groups.json` is the family of each sticker, copied from the platform
register (`registers/video.v1.json` comments.attachments.stickerGroups).

    python3 stickers/tools/gloss.py
