# Decisions at the table

**Opening.** Compare the two strongest openings for the actual split. Use the
Supply, Victory piles and setup effects to judge whether an engine can outscore
a money plan. How can this deck play two different terminals on the same turn?
Check `+2 Actions`/Villagers, **Action multipliers played on a `+1 Action`
card** (playing a cantrip or non-terminal twice or three times yields `+2` or
`+3` Actions, making the multiplier an effective village—e.g. King's Court on a
cantrip—and a high-priority bottleneck once thin enough to pair them), and free
plays. If that Action engine needs thinning, a later buy, or a split pile to
rotate, say when it comes online and what early thinning or non-terminals set
it up. Only if none of those exist, treat the board as single-terminal: name
the terminal you most want to play, how many copies the next shuffle supports,
and build multiples from non-terminal Actions. Whenever real thinning exists
(especially multi-card trashing), treat it as a default priority unless the
board gives a specific reason to skip it—it both accelerates draw and makes
combo-reliant pieces (such as a multiplier plus its `+1 Action` target) collide
reliably. Identify which draw, thinning or attack this opening uses and what
each opening does on the first reshuffle, including any terminal collisions.
When buying a card with an on-gain effect, count what remains in hand after
paying. Use known hand counts when supplied. If the next hand is uncertain,
give the condition that changes the buy.

**Clock.** Keep the first plan within the opening budget. With several minutes
banked, spend under a minute. With about a minute left, use at most ten seconds.
At LOW TIME, make a legal move immediately. Use the card text and any ratings
already supplied. Revisit close calls on later turns as the clock permits.
Plan a sequence once, then play its routine steps promptly. If the desired buy
is offered directly and Treasure order is immaterial, select the buy. On long
engine turns (many cantrips, sifters, or optional prompts), each prompt past
free time drains the bank—keep start-of-turn planning brief so you don't run
out mid-turn. Even under clock pressure, play free cantrips and sifters before
terminals rather than spending remaining Actions on terminals and stranding draw.

**Terminals and repeat copies.** Before gaining a terminal (an Action with no
+Action) for its play, compare the terminals you expect to draw together with
your **recurring Actions per turn** (starting Action plus spare Actions from
villages, multipliers paired with `+1 Action` cards, Durations,
played/triggered Villager sources, and free plays you can reliably line up) — keep banked one-shot on-gain Villagers separate, trace the actual Action count across the sequence (if a tiered or conditional Action source hits 0 Actions before reaching its next Action-giving copy, later copies and extra terminals are unreachable without an external Action source or free-play card — fix that bottleneck instead of adding more terminals or draw), and count
every terminal with an on-gain bonus as a permanent terminal. With just one
slot, five-card hands support about one terminal per ten cards, fewer once the
deck draws. Once your terminals already fill or exceed your recurring Actions,
**default to permanent Action support, a non-terminal, a Treasure, or passing
(even with a spare Buy or leftover $2–$3)**: never buy another terminal for its
one-shot tokens to "refill" a depleting bank or "bridge" until villages arrive,
because each copy widens the steady-state deficit once the pile empties.
Overturn that default only when recurring +Actions went unused on recent turns,
a worked count shows the game ends before the bank hits zero (`bank ÷ tokens
spent per turn`), you have a concrete way to remove the card before the bank
runs dry, or the new terminal is a strict upgrade over the ones you hold (not
another copy of a terminal you already own multiples of). Draw and deck
ordering find more terminals, not the Actions to play them. Before adding
another copy of any card for its effect, check whether recent copies delivered
it; if they stranded or you declined it, name what changes for this copy.

**Stop cards and draw capacity.** Cantrips (`+1 Card +1 Action`) replace
themselves; every non-drawing card in your deck (terminals, Treasures, unplayed
Durations, Victory cards) consumes one stop-card slot. Your draw capacity on a
turn is `5 + net +Cards` from card-positive draw you actually play that turn.
Duration draw (such as Rope or Wharf) stays in play across turns, so copies you
own fire only on alternating turns while unplayed copies sit in the deck as stop
cards themselves. Before gaining another non-drawing terminal or payload card,
count your stop cards against your low-Duration-turn draw capacity (leaving
margin for Victory cards you will soon add): if stop cards already fill or
exceed that capacity, default to adding card-positive draw, cantrips, or points
rather than another non-drawing engine card. This includes taking a surplus village or action
mainly to trigger a bonus payload gain (such as a Loot or Gold): once your deck
already has spare Actions and stop cards exceed draw capacity, **default to
card-positive draw** over another village-plus-payload — extra payload buried
in a deck that cannot draw itself does less than draw that finds the payload
you already own. Overturn that default only when the bonus card itself fixes
your bottleneck (e.g., unique draw or gaining) or directly closes the game.

**Their deck.** Revisit the plan after the opponent's opening, whenever they
start taking an uncontested Kingdom pile or open a new VP route, and whenever
they use a card, Event, or Way your plan dismissed. Say what it actually
produced for them and whether the same line or pile is open to you.

**Contested piles.** Weigh what one more copy does for your next shuffle
against what the best other gain enables, and how soon you can hit each
price again. Keep engine parts (villages, draw, terminals) in step: a
contested piece your deck can use usually beats uncontested payload,
passive `+Buy` Projects you won't spend soon, or early green, while a
missing core piece (e.g., a rare chance at draw when villages already
supply spare Actions) usually beats widening a lead on a pile you already
have enough of. Push a split mainly for denial only when the pile is
running low and who gets the last copies could decide which deck works; don't
chase a terminal pile split past the permanent Actions (or ending clock) that
can play it, or you end up holding the dead cards. Never justify a buy as
"denial" for an average card on top of a deep shared deck (such as the Loot
deck): taking a middling card just flips a fresh one for the opponent; treat a
visible top card as a denial target only when it is a clear outlier (e.g.,
Endless Chalice) or the pile itself is nearly empty. Check too that a card's
side effect doesn't destroy the fuel another engine piece requires (e.g.
trashing Treasures that your draw card needs to discard).

**Standing and reality checks.**
- *No scoreboard illusion:* Adjust VP for already-queued output first (active
  Durations/gainers in play, mats, Coffers, Villagers, Favors). While
  meaningful points remain, judge standing from deck control (draw,
  village/multiplier splits, thinning, dead-card ratio) and ending control, not
  raw VP. Leading in VP while losing core engine splits usually means you are
  **behind**, not ahead.
- *No self-fantasies (first-gate & sudden-death checks):* Judge a turn from
  what the current hand already holds plus what remains in your draw pile and
  the first draw gate (`outs / cards in draw pile`), never total deck coins. If
  the very first draw misses more than half the time, treat the turn as likely
  to stall rather than rating yourself ahead on a ceiling. If the opponent can
  end and win on their next turn unless they whiff—and you cannot end and win
  first—you are at most `even`, with equity upper-bounded by
  `P(close now) + (1 - P(close now)) × P(they whiff)`.
- *No opponent-fantasies (cover outs ahead, play to outs behind):* Separate
  **guaranteed** opponent output (active Durations, banked tokens/mats, a deck
  that already draws itself every turn) from **probabilistic** high-rolls
  (drawing the right five cards from a greened deck). Treat a quiet or setup
  turn from the opponent (Durations, Exile, banked tokens, or a junk-clearing
  brick) as queued output that strengthens their next hand, not a stall. When
  **ahead**, cover their plausible high-roll and cut variance. When **behind**
  — or when their average turn already beats you — stop playing around their
  best case: name the whiff you need from them to win and maximize your win
  rate conditional on that whiff. Never trade a line that wins if they stumble
  for a "safe" line that loses even when they whiff.
- *Current bottleneck (don't anchor on earlier reads):* Before repeating a
  prior buy pattern or taking piecemeal VP, re-derive the deck's single current
  bottleneck (draw, recurring Actions, thinning, payload, or closing) from
  current deck counts rather than carrying forward last turn's `read`. When a
  newer analyst note or current deck count contradicts your prior line, give
  the fresh read the benefit of the doubt unless concrete board math overturns
  it.

**Play order & Ways.** A card you put onto your deck is your very next draw:
play cantrips and card draw before cards that force you to topdeck from hand (a
cantrip played after a topdecker just redraws the card you put back; don't
accept that to fish for a low-probability reveal bonus), and clear a known dead
top card with a cantrip before multi-card draw. A Way replaces the card's
entire effect: before taking a Way's flat bonus, check what playing the card
normally draws or enables against the known remaining deck. Buying any card
ends Treasure play for the turn: before choosing a Buy, play every Treasure
you intend to spend (unless holding one for a restriction like Grand Market).

**Ending a phase.** Before passing, check unused Actions and Buys against the
plan. Price one more play, including anything it must trash. If a recurring
effect forces you to trash, name what the next hand can afford to lose. When
fodder is scarce, spend a spare Buy on a cheap or free card if it can enter
the next shuffle and protect something better. Otherwise leave it in the Supply.

**Forfeiting Actions for small VP (e.g., Arena).** Default to **playing** any
playable Action in hand — including spending banked Villagers you won't
otherwise exhaust before the game ends — whenever it draws into a live deck,
crosses a key buy threshold (e.g., reaching a missing draw card or Province),
or trashes/passes a Curse, even when a finite VP token pool is shrinking.
Overturn that default only when the Action is genuinely dead (nothing useful
left in deck, or extra coin changes no buy) or a worked ending count shows
those exact tokens decide a finish within 1–2 turns. Never dismiss trashing or
passing a Curse back (e.g., with Shaman) as "temporary" against 2 permanent VP:
forcing a Curse into the opponent's deck costs them a draw and a trashing play
while removing a dead card from yours.

**Greening.** Every Victory card — Province, Duchy, or Estate — is a dead card
that taxes draw and lowers future ceilings. Default to holding off on early
Provinces and Duchies while you can still gain a contested engine piece your
deck wants (or passing would concede a decisive split), or while your deck
lacks draw surplus to absorb dead cards, unless a worked ending clock shows
you close the game before the drag costs you. Once scoring has started—or the
opponent can already threaten multi-Province turns—stop widening payload or
setup past the shuffles left to pay back, and default to scoring, draw
reliability, or VP-clearing instead. Taking a Duchy while behind
in engine or gains both clogs your deck and lowers Duchy toward an opponent's
three-pile finish; prefer deck control or Victory-clearing cards unless the
points decide an imminent ending.

**Endgame remodeling.** When you play an optional trash-for-gain card (such as
Butcher or Remodel) during the scoring phase, don't default to declining: check
whether any card in hand is already redundant—an extra terminal past your Action
or stop-card budget, a card already stranded with no Actions left to play it
this turn, an outlived early card, or surplus payload—and convert it into a
Province, Duchy, or higher-impact card. Remodeling an excess card both
discounts scoring and removes a stop card from future shuffles.

For Estates specifically, default to passing (or taking a useful card such as
Silver) over gaining an Estate into your deck — whether with a spare Buy,
leftover $2–$3, or a cheap gainer — even when Provinces are low. Overturn that
default only when the Estate stays out of your shuffle (e.g. Exiled directly,
as with Way of the Worm, or Exiled from hand for free), when a Landmark scores
card copies or unique names (price every spare Buy and $0 gain in net VP before
passing), when it ends the game
or your worked scores show that exact point decides the win (covering their
plausible high-roll when ahead, or winning on the whiff you need when behind),
or when your shuffle count (draw pile ÷ cards drawn per turn vs. turns left at
recent Province or pile pace, assuming the longer game when unsure) shows it
won't shuffle in and it doesn't feed a pile the opponent can empty. Don't pad a
comfortable lead with Estates when winning means reaching the last Province or
pile-out, and watch for compounding: "just one" Estate over several turns dumps
a stack of dead cards into the next shuffle.

**Pile endings.** Before emptying the second pile in a two-player game, check
who gets the next opportunity to end it. For their quickest third pile, count
the cards left, Buys or gains needed, cost after discounts, and points gained
by each seat. Compare those requirements with what their deck has shown it can
produce (distinguishing guaranteed start-of-turn/full-deck output from a
greened deck that can whiff). A player ahead now can lose on the points in that
last pile. When passing lets the opponent's guaranteed output end and win, you
must end this turn to win: check whether using a start-of-turn or free gain to
empty the final pile directly lowers your Buy-phase `$`/Buy threshold and keeps
a dead Victory card out of an imminent mid-turn reshuffle. When either player
could end soon, before a setup gain name its first scoring turn and compare it
with scoring now or keeping the game open.
