# One Packet, One Genius Upgrade

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/abdurrohman69/one-packet-genius-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/abdurrohman69/one-packet-genius-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

A tiny Python program (stdlib only, no network) that composes the single
best one-sentence upgrade for a packet of instant noodles and writes it
to `/output/entry.txt`.

## How it works

`main.py` drafts four genuinely different upgrades — blooming the
seasoning in smoking-hot oil, charring spring onions, toasting the dry
noodle cake, and a tahini-and-black-vinegar finish — scores each against
the judge's brief (one real technique, kitchen-plausible tonight, vivid
through aroma / texture / sound / colour / taste, tight wording, and
fresh past the obvious egg / cheese / chili-oil additions), validates
the winner against the gate (1–180 characters, exactly one sentence),
writes it with no trailing newline, then re-reads the file to self-check
it.

## Run

```sh
python3 main.py
```

The winning sentence (177 characters):

> Bloom the seasoning in smoking-hot oil with a smashed garlic clove
> until it crackles, then flood it with the broth so the noodles come
> out glossy, garlicky and slick with spice.

Set `ENTRY_OUTPUT` to write somewhere else, e.g.
`ENTRY_OUTPUT=/tmp/entry.txt python3 main.py`.

## License

MIT — see `LICENSE`.
