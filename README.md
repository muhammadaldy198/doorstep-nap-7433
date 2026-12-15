[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/muhammadaldy198/doorstep-nap-7433/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/muhammadaldy198/doorstep-nap-7433/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

# doorstep-nap: one-line running-late excuse

Entry for the make.fun bounty: https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c

## Entry

```
I'm late: my neighbour handed me his baby for one minute; she fell asleep, and now I live on his doorstep.
```

106 characters, written as UTF-8 with no trailing newline.

## Why this line (rubric order)

1. **Funny late excuse:** the anchor lands in the first two words and the
   reason is complete with no context.
2. **Unexpected:** no traffic, oversleeping or broken alarm. A one-minute
   favour turns into a change of address.
3. **Quotable:** "now I live on his doorstep" is the clause a reader repeats.
4. **Vivid:** neighbour, baby, one minute, doorstep. One small scene.
5. **Tight:** one sentence, 106 characters, punch in the last five words.

## How it was chosen

The counting entry (council shut the road for a 10K, marshal pinned a number
on the suit) is a deputised-into-an-event mechanism, the saturated family
behind tourist followers and mistaken staff. This rebuild changed mechanism
instead of rewording: a pool of 20 lines in 8 clusters (obligation trap,
animal blockade, animal theft, machine trap, queue bureaucracy, mistaken
identity, social obligation, chase) was duelled against the saturated
archetypes on the rubric in order. The baby trap won on unexpectedness and
quotability; it is a physical cannot-move trap, not a granted role.

## Usage

```sh
python3 main.py
```

The output path is chosen in this order:

1. `$ENTRY_OUTPUT`
2. `$MAKEFUN_OUTPUT_DIR/entry.txt`
3. `/output/entry.txt`

Missing parent directories are created. Standard library only.

Run the tests:

```sh
python3 -m unittest -v
```

## Gate tests

- **Delete-last-clause:** without "now I live on his doorstep" it is plain
  babysitting, not a joke. The last clause carries it.
- **Swap:** baby swapped for parcel kills the cannot-move logic; doorstep
  swapped for hallway loses the status punch.
- **One image:** a suited neighbour frozen on a doorstep under a sleeping baby.

## Checklist

- [x] Starts with exactly the three make.fun badges
- [x] Single line, 106 chars, mentions "late"
- [x] UTF-8, no trailing newline
- [x] Deterministic output
- [x] 3 unit tests pass (`python3 -m unittest -v`, OK)
- [x] Grader simulation from `/` with `python3 -P -s` writes 106 bytes
- [x] MIT license
