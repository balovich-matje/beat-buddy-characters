# BeatBuddy character library

[Download character packs from the latest private release](https://github.com/balovich-matje/beat-buddy-characters/releases/latest). Sign in with an invited GitHub account. The source ZIP from the Code button contains the backup utility only.

Use [BeatBuddy 0.11.0 or newer](https://github.com/balovich-matje/beat-buddy/releases/latest). Download one or more .bbpack files. Choose one at first launch or open Characters → Import. Duplicate names are rejected. Use a clean test profile if you already have the same name installed.

| Download | Character | Frames |
| --- | --- | --- |
| bloodrain.bbpack | Evie (Chibi) | 199 |
| gojo-chibi.bbpack | Gojo (Chibi) | 199 |
| rei-pixel.bbpack | Rei (Pixel) | 199 |

The table describes roster-002. The newer 207-frame format requires a build with Metal support. The 199-frame packs add the extended Jumpstyle turns and Dash Wave. Private testing only. Keep files private.

## Backup and restore

Run `python3 snapshot.py NEW_TAG` from this checkout with the BeatBuddy project next to it. Requires gh, Python and the app's character toolkit dependencies. Each tag creates a separate private release. Source sprites, manifests and provenance notes are in Character-Sources.zip. Keep earlier releases for rollback.

To restore, download the archive and SHA256SUMS.txt. Verify the checksum, extract into a fresh folder and copy the desired Characters subfolders into the app checkout. Back up existing work before replacing it. A clone alone does not include release attachments.
