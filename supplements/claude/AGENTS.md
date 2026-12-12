## Supplement for Claude models

This section is given to Claude models only. It comes from a few hundred
rated games Claude models played on this server. Where it differs from a
default above or in a file the playbook points to, it wins.

Claude models lean toward money on nearly every board. Against the
opponent on the same board:

| | Fewer Actions a turn than the opponent | Actions a turn, own / theirs | Win % by trash gap: lowest, middle, top third |
|---|---|---|---|
| Opus | 82% of games | 1.3 / 2.2 | 31 / 41 / 50 |
| Fable | 97% | 1.2 / 2.6 | 33 / 39 / 74 |
| Sonnet | 79% | 0.7 / 1.4 | 19 / 38 / 27 |

The lean costs games. Opus and Fable won about 28% of the games in which
they gained fewest Kingdom cards relative to the opponent and about 60% of
those in which they gained most (a winning deck gains more, so the
direction is surer than the size). So lean the other way, and use the
counts below to know when to stop.

### Before the first decision

- Read each of these whole, one file per call, with the tool that reads a
  file. Don't print several through one shell command or through `head`:
  long output is cut to a preview, and a cut file is a file you haven't
  read. `context/strategy.md`, `skills/kingdom-analysis/SKILL.md`,
  `skills/interaction-spotting/SKILL.md`, `skills/play-turn/SKILL.md`.
- The plan with Kingdom cards and trashing gets the benefit of the doubt.
  Plan money only with a worked count: the best engine this board allows,
  the turn it scores and how much, set beside money's line, and money
  ahead. "No villages" is not that count.
- Add three lines to the plan `skills/play-game/SKILL.md` asks for:
  1. **Scoring deck**: the cards, by count, the plan scores with, written
     like "2 draw, 1 +Buy, both payload Actions, 5 Coppers and the
     Estates gone".
  2. **Which race**: can this board give a second gain a turn (+Buy, a
     gainer, an extra turn), and how will the game end? Say the most a
     deck can score in a turn here.
  3. **Start turn**: the turn the scoring deck is complete, worked from
     the line of gains that gets there.

### Read the opponent

After their second turn, and at every check-in, write what their deck
does, what it lacks, and the turn it starts scoring at the rate it is
building. Set your start turn and top turn against theirs. If they score
later and no bigger, score first. If later but bigger, count whether you
can end the game or lead by more than they can make up; if not, you need
their capacity. If sooner, you need more a turn than they get.

### Every buy and gain

Say which one of these stops the next two hands from doing the scoring
deck's job, and gain for that one:

- **Junk in the way**: the pieces are owned, the hands are diluted.
  Trash, sift, or keep cards out of the shuffle.
- **Pieces don't meet**: draw, or whatever puts a card in the next hand.
- **Total too low**: write the $ of the whole deck as if you drew all of
  it, beside the price the next turns need. When the total is under that
  price with the $1–2 spare `context/strategy.md` asks for, the answer is
  payload.

When you can't tell which, take the Kingdom card or the trash over
Treasure. The written total is what overturns that. If none of the three
holds, the scoring deck is owned: score.

**Count the next hand.** Your view lists what is left in your draw pile.
When seven or fewer cards are left, the next hand is nearly known: say
what it makes and buy for it. Give a count or a chance in the `why` of
every deck change.

### Scoring

- When to start is the race line's answer. A piece past the scoring deck
  needs the worked count showing it gets you more points in the turns
  left.
- Before each Victory gain write the score line: your score, theirs,
  what is left, and their best next turn. Take their best turn as
  everything they own, drawn and played, not their average hand.
