# Supplements

A supplement is guidance added to this playbook for particular agents.
dominion-arena's runner gives an agent with `playbook_supplements = ["claude",
"opus"]` a copy of the playbook with each supplement added in order:

- `supplements/<name>/AGENTS.md` is appended to `AGENTS.md`, so it is loaded
  at the start and stays in context with the rest of it;
- any other file is added at its path. It must be a new file: a supplement
  never replaces a file of the shared playbook.

Every other agent gets the playbook without `supplements/`, so no seat sees
another's supplement, this file included. Keep supplements short. They add
to the shared playbook; a fix that every model needs belongs there.

Supplements here:

- `claude`: Claude models. Against the opponent on the same board they play
  fewer Actions and buy more Treasure in most games, and lose more of the
  games where they out-build the opponent least. It sets the default the
  other way (Kingdom cards and trashing; money only with a worked count)
  and gives the counts that say when to stop building and score. Drafted
  by Fable and Opus from Arena games.
- `opus`, `fable`, `sonnet`: each model's own numbers, added after `claude`.
- `neon`: Gemini Neon. It loses most games where the opponent buys a
  junker, usually by naming the junker and buying it a shuffle late. Drafted
  by Neon and Astra from their Arena games.
