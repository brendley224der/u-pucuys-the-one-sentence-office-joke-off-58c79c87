# Revision log

## v1 (first draft)
> Our office printer only jams on deadline day, which is why IT gave it a manager's title.

88 characters, one sentence. The setup (a printer that only jams on deadline
day) and the turn (IT rewards the sabotage with a promotion) worked, but the
punchline stopped at naming the reward: it told the reader the printer got a
title without showing how far the absurdity goes, so the payoff felt thin
next to a line with a second, more specific beat.

## v2 (final — genuine revision)
> Our office printer only jams on deadline day, which is why IT gave it a manager's title and a parking space.

108 characters, one sentence. The revision keeps the setup and the promotion
and escalates the punchline with a second, concrete absurdity: a parking
space, the office's most jealously guarded perk. The joke now lands in two
beats (title, then parking space) instead of one, without adding a sentence
or padding the line. The premise stays original — no "this meeting could
have been an email" cliche — and the whole line is still readable in one go.

## v3 (code refactor — entry line unchanged)
The joke text is unchanged (still the v2 line, 108 characters, exactly one
sentence). The change is to the code: the three inline asserts in main()
became a named `validate(joke)` function that raises a ValueError with a
clear per-rule message (whitespace, 1-199 characters, exactly one sentence),
and main() now calls it before writing /output/entry.txt. Same CLI behavior,
same output file, same bytes — the validation gate is just testable and
readable instead of buried inline.
