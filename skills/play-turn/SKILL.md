---
name: play-turn
description: Choose plays in a Dominion game in progress, including play order, which cards to play or hold, what to buy or gain, when to change plan, the endgame, and responses to attacks (e.g. what to discard to Militia). Use for every decision while playing or advising on a game, each turn and each prompt, not only when asked; also when given a hand and game state and asked what to do, or when reviewing a played turn.
---

# Play a turn

Turn the current game state into plays and a buy. Briefly explain important
choices using the relevant game facts: nothing for routine moves such as
playing Treasures, a line or two for an Action play, and a short gain
explanation for every buy or gain (step 6). Report the choice and the
evidence supporting it, rather than a running account of the deliberation.
The sections cited below are in `context/strategy.md`, which `play-game`
has you read before the first decision. If you haven't read it in this game,
read it whole now, once; don't re-read it each turn.

Decide one play at a time. Work out what the hand could do, then look at
the state again after anything that draws, reveals or asks for a choice.
Only moves that can't change what you know, such as playing Treasures, can
be decided together.

## 1. Read the situation

- Get the hand, cards in play, Durations and mats, and whatever is known
  about your deck and discard pile: their size, what's left in the deck
  since the last shuffle, and good cards waiting in the discard.
- Get the scores, the pile counts (Provinces/Colonies and any pile close to
  empty), and your available Actions, Buys, $, Coffers, Villagers and
  Favors.
- Use the card text supplied with the state. Don't reconstruct it from
  memory. If something needed is missing, say what you assumed.
- Decide what this turn is for: building, greening, ending the game, or
  several of these. Name the price or gains it needs (e.g. "$8 + a Buy",
  "gain 2 villages"). Ground that goal in what your hand already holds plus
  the **first draw gate** (`outs / cards in draw pile`), not a best-case
  chain: if the opening draw misses more than half the time, treat the turn
  as likely to stall. A good draw can make room for both an engine piece
  and a Duchy; a bad one can make the best play a modest gain and a strong
  next hand.
- Ask what your deck is most short of right now, and let the answer guide
  every gain, trash and choice this turn, not only the buy. It is often
  not a missing card but a balance: Actions spent faster than they come
  in, trash fodder running out, draw that finds nothing to play. Revisit it
  after each draw: what the deck lacks can change in the middle of a turn.
- When a card that wasn't part of the plan shows up (a Black Market reveal,
  a Loot, a Reward, a card an attack hands you, something the opponent just
  started buying), check it against the board before judging it: what here
  supplies what it wants, and what wants what it supplies? See
  "Interactions to look for" in `context/strategy.md`. A card that is weak
  on most boards can be the best buy on this one.

## 2. Order the plays

- Play draw first, so later choices are made with the most information.
  Play villages before terminals as needed to keep Actions.
- A card you put onto your deck is your next draw: play cantrips and draw
  before cards that topdeck junk, and clear a known dead top card before
  multi-card draw.
- A Way replaces the card's entire effect: before choosing a Way's flat bonus,
  check what playing the card normally draws or enables against the known
  remaining deck.
- Play cards that trash from your hand last, so you've seen the most
  targets. While starting junk remains, don't repeatedly skip or discard
  your early trasher for minor short-term bonuses (such as a couple of VP
  or a modest terminal play): compounding thinness usually beats them.
- Hold Throne Room or King's Court until you know what you lack. The best
  target is often another multiplier, or a card that produces what this
  turn still needs.
- Play a gainer just before a reshuffle if you want the gained card soon,
  and late if you don't.
- Some costs depend on what you gained this turn (a card that copies the
  last gain's cost, one that gets cheaper per gain). Then the order and
  choice of gains is part of the play: a cheap gain first can make the
  card you want affordable, and a gainer can take a cheap card to set the
  price the Buy can pay.
- With more than one Buy, or before buying an Event or Project, play all
  the Treasures you mean to use before the first purchase. Buying anything
  ends Treasure play for the turn (`context/rules.md`, "Buy phase"), so
  paying for one purchase with just the Treasures it needs strands the
  rest. Hold back only a Treasure that hurts you to play.
- Play the Treasures all at once only when neither their order nor which
  ones you play can matter. Otherwise play them one at a time:
  - a Treasure that counts or multiplies what is already in play goes
    last (Bank, Fortune);
  - a Treasure that asks a question or plays another Treasure (Loan,
    Crown, Counterfeit, Venture) needs its answer chosen with the rest in
    view;
  - hold back a Treasure that costs you to play when you don't need its $
    (Capital's Debt, Contraband letting the opponent name a card), or
    that blocks the buy you want (Copper in play stops a Grand Market
    buy).

## 3. Control the reshuffle

- Cards in your hand or in play when you reshuffle miss that whole pass
  through your deck. Trigger a reshuffle when your discard pile is strong
  and your hand is weak, not right after a big turn put your best cards in
  play. Drawing is a choice too: when a draw would reshuffle with your best
  cards in play, look for a way not to draw (take $ instead of cards,
  stop playing draw) if the turn already has what it needs.
- Don't fill your discard with junk (Cellar, Warehouse) just before you
  draw into a reshuffle.
- Cards that reveal or look at several cards (Sentry) reshuffle as soon as
  fewer cards are left than they look at.
- When buying: if a few cards remain in your deck, your next hand is mostly
  those cards plus the top of the new shuffle. Buy what improves that hand.
  Early in the game, buy what improves your very next shuffle.

## 4. Check in on the position

On the first turn after you reshuffle, write a short read of where you
stand. Also check when an attack, contested pile, unexpected deck problem
or signal from the plan could change a decision; don't wait for the next
shuffle. Usually one to three sentences cover the position, bottleneck
and response together. If unchanged, one line is enough. Expand only when
the evidence changes the read or the decision needs a closer comparison.
Use the state already available; fetch more only if missing information
could change the decision.

- **Position**: ahead, even, behind or unclear, with confidence and the
  evidence. "I'm clearly ahead: same engine, but mine is thinned and has
  spare draw" is stronger than "I think I'm behind: theirs looks faster,
  but I haven't established its reliability." Judge it as in "Who's
  ahead" in `context/strategy.md`: adjust VP for already-queued output
  first (active Durations/gainers in play, mats, tokens), then weigh the
  decks (core draw/village/multiplier splits, thinning, dead-card ratio),
  clocks and control of the ending. Leading on raw VP while losing the
  core engine splits usually means you are **behind**, not ahead, and
  never infer `ahead` from a best-case draw fantasy on the current hand.
  Near the end, calculate finishing scores.
- **Deck**: the one thing most likely to stop your deck doing its job next
  shuffle, and whether it is on pace for the plan's payoff before the
  opponent's clock runs out: count the pieces the plan's deck needs
  against the ones you own. Give the evidence: "4 terminals, 1 village:
  over-terminaled", "stalled twice because the only village missed the
  starting hand: needs reliability", "nothing at $5 yet". A shortage can be
  a rate rather than a count: "2 Villagers banked, spending 3 a turn,
  earning 3 only when Recruiter finds a Silver: short of Recruiter food".
  Count what comes in and goes out each turn. Distinguish a
  composition problem from an unlucky hand. Use observed counts or a
  worked estimate, not an invented success rate. If no bottleneck needs
  fixing, say so briefly. Once the deck draws most of itself, the limit
  is usually what it makes, not what it draws: give its total $ and Buys
  with every card played, against the price the plan needs
  (`context/strategy.md`, "Count what the deck makes").
- **So**: what the read changes: the next buys, how much risk to take
  (`context/strategy.md`, "Risk and luck"), when to green, a branch to
  choose. Being behind on score while building is expected, and so is
  a stalled turn: it calls for more draw or Actions, not a switch to
  money. Change plan when you won't reach your payoff before the
  opponent's clock runs out, or when the opponent's choices reveal a
  stronger loop or reopen a better plan. If they are buying from a pile you
  both need, check whether you can still get enough copies later and whether
  your deck can use another copy now. A new plan starts from the deck you
  have.

Later gain checks (step 6) start from this assessment, updated for any
cards gained or removed since it. Don't repeat the check-in at each prompt.

## 5. Don't play everything

Before ending Actions or Buys, compare passing with one more legal play or
gain. Could it reach the next useful price or score before the game ends?
For mandatory trashing, use the “Ending a phase” check in
`skills/play-game/references/live-decisions.md`.

- Skip plays that hurt you, such as forced trashing of a card you need, or
  that help the opponent, such as a "steal or swap" attack while they hold a
  Province, or effects that give them cards.
- With one Buy, once you've reached your price, consider stopping so good
  cards stay in your deck for next turn.
- Don't play dead cards that only reveal information to the opponent.

## 6. Choose the buy or gains

For every buy or gain, briefly explain how it serves the deck, including
one the plan seems to settle, gains from Action cards, and buying nothing.
Summarize the relevant points below, usually in two to four lines:

- **Composition**: look at the whole deck as it is now, not just this
  hand, and say what it is most short of right now, with the counts that
  show it, and only those. This is the main question for every gain: the
  best gain is usually whatever relieves the shortage that will stop the
  next shuffle. "3 villages,
  Militia, Smithy: Actions to spare, short of draw" is enough. Early, deck
  control and thinning usually beat payload; once the deck is reliable,
  payload usually wins. On an engine plan, until the deck draws itself, a
  draw card or village it can use beats Gold or a strong card that
  doesn't draw. A card that is strong in general can be wrong for
  this deck, such as more draw with nothing to play it with. Before adding
  another copy of a card for its effect, judge it by whether recent copies
  delivered that effect: if they stranded or you declined it, name what
  changes for this copy.
- **Candidates**: the card the plan names, and the best other card at each
  price you can pay.
- **Pick**: the gain, and what it is for: the next shuffle, the finished
  deck, or a pile that decides the game. The plan gives direction, not a
  shopping list. Any card that gives the deck what it needs serves it,
  and a chance the plan didn't foresee can be worth taking: a price you
  rarely hit, a pile about to run out, a bottleneck pile the opponent is
  contesting (`context/strategy.md`, "Contested piles"), a card the
  opponent's play made stronger. On a contested pile, weigh whether your
  deck can use another copy next shuffle against what the best alternative
  enables and how soon you can hit each price again: a contested piece you
  can use usually beats uncontested payload, premature `+Buy` Projects, or
  early green, whereas a missing core engine piece usually beats widening a
  lead on a pile you already have enough of. Buy mainly for denial only
  when the split is close to decisive. Check that a secondary card's side
  effect doesn't destroy the fuel your engine needs. When the pick doesn't
  address what the deck needs, or departs from the plan, say why in a line.
  What to avoid is a gain with no reason behind it, such as Silver by
  default, or a card that is good in general but does nothing for this
  deck. If no reason holds up, take what the plan says.
- **Terminal check**: before buying or gaining a terminal for its play,
  compare the terminals you expect to draw together with your **recurring
  Actions per turn** (your starting Action, spare Actions from cards you
  can line up, played/triggered Villager sources, and free plays) — keep
  banked one-shot on-gain Villagers separate, and remember that a terminal
  with an on-gain bonus still adds +1 permanent terminal to every future
  shuffle. With only one slot, keep to roughly one per 8–10 cards in
  ordinary five-card hands, fewer once the deck draws, and one in all once
  it draws itself (`context/strategy.md`, "Terminal slots and collision").
  Once the terminals you expect to draw already fill or exceed your
  recurring Actions, **default to permanent Action support, a non-terminal,
  a Treasure, or passing (even with a spare Buy or leftover $2–$3)** rather
  than adding another terminal — never buy another terminal for its
  one-shot tokens to "refill" a depleting bank or "bridge" until villages
  arrive, because each copy permanently widens the deficit. What overturns
  that default: spare recurring +Actions consistently left unused after
  your terminals on recent turns, a worked count showing the game ends
  before the token bank runs dry (`bank ÷ tokens spent per turn`), a
  concrete plan to remove the card from your deck before the bank runs out,
  a terminal whose margin over the ones you hold beats the best other gain
  (not another copy of a terminal you already own multiples of), or a late
  gain taken for immediate points rather than its play. A terminal left
  unplayed in hand on recent turns is evidence the deck is already over.
- **Stop-card check**: before adding another non-drawing terminal or payload
  card, count your stop cards (terminals, Treasures, unplayed Durations,
  Victory cards) against `5 + net +Cards` from the card-positive draw you
  reliably play on a turn (`context/strategy.md`, "Draw and villages"). When
  your draw is a Duration (such as Rope or Wharf), copies stay in play across
  turns and fire only on alternating turns while unplayed copies sit in the
  deck as stop cards themselves. If stop cards already fill or exceed your
  low-Duration-turn draw capacity (leaving margin for Victory cards), default
  to card-positive draw, cantrips, or points instead of another non-drawing
  engine card.

Choosing what to trash or Exile gets the same check in short form: what
leaves, and what the deck needs after. Which way the doubt goes depends
on the deck:

- **While a hand is a sample of the deck**, removing its worst cards is
  the default, Coppers included.
- **Once the deck draws most of itself**, a card that makes $ stays by
  default. Give the deck's total $ before and after the trash
  (`context/strategy.md`, "Count what the deck makes") and the price the
  turns left need. Trash it when the total after still clears that price
  with $1–2 spare, when the same turn replaces it, or when the game ends
  before it would be played again. A bonus for trashing it (VP, Villagers,
  a gain) is weighed against the $ it would make on each turn left.
- **In the scoring phase with an optional remodeler** (such as Butcher or
  Remodel), don't default to declining: check whether a card in hand is
  redundant (past your Action or stop-card budget), already stranded with no
  Actions left this turn, an outlived early card, or surplus payload, and
  convert it into a Province, Duchy, or higher-impact card to both discount
  scoring and shed a stop card.
- **A mandatory trash is part of the cost of the play that forces it.**
  Count it before playing that card. Choose the order and target that
  take least from the total, and skip the play if the turn doesn't need
  what it gives.

Also:

- Read the plan as adjusted to what has happened since the kingdom
  analysis: did the opponent commit to a plan, did a key pile run low?
- When asked whether one buy is right ("is Silver right here?"), don't
  confirm it from the plan alone. Compare it with the best other card at
  each price you can pay, and work out the next hand for any candidate that
  changes it (gained to hand, a when-gain effect, a Night card). If the
  comparison shows the plan misread a card, say so and redo the plan.
- Before a scoring buy, check the endgame (`context/strategy.md`, "Greening
  and the endgame"). Every Victory card — Province, Duchy, or Estate — is
  a dead card that taxes draw and lowers future ceilings: default to
  holding off on early Provinces and Duchies while you can still gain a
  contested engine piece your deck wants (or passing would concede a
  decisive split), or while your deck has no draw surplus to absorb dead
  cards, unless a worked clock shows you close the game first.
  When trailing in engine or gains, avoid Duchies that both clog your deck
  and feed the Duchy pile toward an opponent's three-pile finish. Before
  gaining any Victory card, weigh its VP against the later hands it will
  land in, and how much slack the deck has to hit its prices. Being in the
  endgame doesn't make Estates free: default to
  passing (or taking a useful cheap card such as Silver) over gaining an
  Estate into your deck — whether from a spare Buy, leftover $, or a
  cheap gainer — even when Provinces are low. Overturn that default only
  when the Estate stays out of your shuffle (e.g. gained straight to
  Exile, as with Way of the Worm, or Exiled from hand for free), when
  your worked score or pile count shows that exact point wins or saves
  the game (covering their plausible high-roll when ahead, or winning on
  the whiff you need when behind), or when the shuffle count shows it won't
  be drawn before the game ends (and doesn't feed a low pile the opponent
  can use to end).
  Watch for compounding: taking "just one" Estate across consecutive
  turns dumps several dead cards into the next shuffle and tanks later
  turns. If your reason is that the card won't be drawn before the game
  ends, write the count: turns until your next shuffle (cards in your draw
  pile ÷ cards you draw a turn, with your draw played) against turns the
  game has left (Provinces left ÷ Provinces both players have actually
  taken per turn lately, or the nearest pile-out; greening slows that
  further, so when unsure assume the longer game). If the game outlasts
  your next shuffle, the card will be drawn, and it isn't free. It also
  costs ceiling: a dead card takes a slot from the turns that would take
  two Provinces or close out the game. Once either player could end the game within a turn
  or two, work out the scores after each option and what the opponent
  would need on their next turn to win. Then apply:
  - if ending the game would win, the default buy or gain is the one that
    most raises your chance of ending it on your next turn or two
    (`context/strategy.md`, "When ending the game would win"). Take an
    Estate or Duchy instead only when your numbers show that point decides
    the win, not to widen a lead they already can't overcome;
  - the Penultimate Province Rule and its exceptions, to those numbers;
  - the opponent's whole next turn, separating **guaranteed** output
    (active Durations/gainers in play, unused extra turns, stored Coffers,
    Villagers or Favors, cards on mats, or a clean deck that draws itself
    every turn) from **probabilistic** high-rolls (drawing the right five
    cards from a greened deck, including +Buys and Golds left in their
    shuffle, scaling/alternative VP bursts, and negative VP they can
    inflict before ending). When **ahead**, cover their plausible
    high-roll; when **behind** (or when their average turn already wins),
    stop playing around their best case — name the whiff you need and
    maximize your win rate conditional on that whiff (`context/strategy.md`,
    "Risk and luck");
  - three-pile risk: how many gains each player needs to end the game,
    treating $0 and cheap piles (especially Curses) as emptyable whenever
    opponent's reachable Buys or gainers match the pile count, and avoiding
    dropping or feeding low piles while trailing. Before emptying the second
    pile, use the “Pile endings” check in
    `skills/play-game/references/live-decisions.md`, even when ahead. When
    passing lets the opponent's guaranteed output end and win, check
    whether a start-of-turn or free gain should empty the final pile
    directly to lower your Buy-phase `$`/Buy threshold and keep a dead
    Victory card out of an imminent mid-turn reshuffle.
- Decide whether to spend or keep Coffers and Villagers for a later price
  point or a bigger turn.

## 7. Responding to attacks

- **Discard attacks** (Militia): keep the best three-card *hand*, not the
  three best cards. A deck that draws can keep Village + Smithy and discard
  Golds.
- **Junking**: when given a choice (e.g. Torturer), don't always take the
  option that keeps your deck clean if it costs you your own key plays.
- Reveal Reactions only when the benefit beats keeping the card's normal
  use.

## Output format

```markdown
**Goal this turn:** <e.g. "$8 + Buy for Province + Duchy">
**Play:** 1. <card> — <why, if not obvious> 2. ...
**Buy/gain:** <what the deck needs now, with the counts that show it ·
candidates · pick, and the reason for any departure; for a terminal, the
count against the terminal budget>
**Trash/Exile:** <what leaves, and what the deck needs after; once the
deck draws itself, total $ before → after and the price still needed>
**Check-in:** <when due: position and confidence · deck bottleneck and
evidence · response; combine into a sentence if little changed>
**Endgame:** <once the game could end: scores after each option, and what
the opponent would need>
```

Where `step` takes `why`, `plan`, `standing` and `read`, the conclusions go
there instead of in these lines (`play-game`, "Answer decisions"): Buy/gain
and Trash/Exile in `why`, the Check-in as `standing` and `read`, a changed
plan in `plan`.

If the best line depends on unknown information, give the line for the
likely case and say what would change it.
