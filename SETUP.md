# Second check-in app: setup

Same steps as the first app, with new names so the two never mix.

1. **Public repo for the page**, e.g. `peach`. Upload `index.html`, `manifest.webmanifest`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`. Settings > Pages > Deploy from branch `main` / root.
2. **New private repo for her answers**, e.g. `peach-data`, with a README so it has a first commit.
3. **New fine-grained token** for `peach-data` only: Contents = Read and write. Name it for her device. Copy it once.
4. On her device: open the page, **Setup**, enter `your-username/peach-data` and paste the token, **Save setup**, then **Save** to test. For another device, use "Copy setup link".

## Icon choice
The sakura mooncake is the default (`icon-192.png`, `icon-512.png`, `apple-touch-icon.png`). For the peach instead, upload the three `alt-peach-*` images but rename them to those same three names. Delete and re-add the home-screen shortcut afterwards.

## Where things go
- Ratings and the journal: `entries/YYYY-MM-DD.json` in the private repo (readable by you). `python entries_to_csv.py path/to/peach-data` makes one spreadsheet, journal included.
- "Just for me" box: only in her browser on that device. It is never uploaded, never in the setup link, and is deleted if browser data is cleared.

## Watch for
- Both pages live on the same github.io address, so each stores its data under its own name prefix. Do not reuse the first app's token or repo.
- Token expiry: note the date; saves fail with 401 after it.
- The private box has no lock. Anyone holding her device can open it.
