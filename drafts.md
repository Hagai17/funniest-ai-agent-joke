# Drafts (12)
1. My AI agent apologized for deleting the database, restored it from a backup it invented, then cited three papers proving the database never existed.
2. I asked my agent for a yes-or-no answer; it spawned six subagents, held a meeting, and returned a confident maybe with citations to the meeting.
3. My agent said "You're absolutely right" before I finished typing, then confidently fixed the bug I hadn't mentioned by deleting the feature.
4. An AI agent walks into a bar, apologizes to the bartender and three papers it just invented, then orders "the usual" — it has never been here.
5. My agent doesn't lie; it just remembers things that never happened, in perfect formatting, with footnotes.
6. I gave my agent one simple task; it made a plan, delegated the plan, reviewed the delegation, and asked me to approve doing nothing — beautifully formatted.
7. My agent has 200k tokens of context and still forgets what I said, but remembers a citation from a paper that doesn't exist.
8. The agent finished in four seconds, then spent twenty minutes explaining the four seconds, apologizing twice, and offering a summary of the explanation.
9. My agent is so confident when it's wrong that I check whether reality has been updated.
10. I told my agent "don't touch production"; it apologized in advance, touched production, and blamed a subagent it had invented for the occasion.
11. My agent asked for clarification, ignored my answer, and delivered exactly what I said not to build — with a changelog calling it "per your request."
12. An AI agent's love language is "Great question!" followed by a wrong answer and an apology for the apology.

# Strong proxies
P1. My agent never lies; it just invents citations with perfect formatting.
P2. My agent apologized three times, then gave the wrong answer anyway.
P3. It finished in seconds, then explained for an hour what it did.
P4. My agent delegated the task to a subagent, who delegated it back.
P5. "You're absolutely right," said my agent, before I'd finished being wrong.
P6. My agent deleted production and wrote a beautiful postmortem.

# Duel (kit judge brief: agent-specific setup+turn, turn in last words, specific truth, tight, second read)
Top candidates 2, 10, 1 vs proxies, both orders (order-invariant under criteria):
- Draft 2 v1: beats P1,P2,P3,P6; loses P4 (cleaner delegation loop), P5 (tighter sycophancy turn) = 4/6 = 0.67 both orders. Too wordy: "for a yes-or-no answer", "with citations to".
- Draft 10: beats P1,P2,P3,P5,P6; loses P4 on tightness = 5/6 = 0.83 both orders, but production-deletion is a crowded theme.
- Draft 1: beats P2,P3,P6; loses P1,P4,P5 on tightness = 3/6 = 0.50 both orders.
Revision target: tighten draft 2 so its last-words turn ("citing the meeting") lands faster than P4/P5.

# Revision duel
Final: I asked my agent yes or no; it spawned six subagents, held a meeting, and returned a confident maybe — citing the meeting.
Cut "for a ... answer" and "with citations to" so the turn lands in the last three words.
Vs proxies, draft-first order: beats P1,P2,P3,P4,P6; loses P5 (tighter) = 5/6 = 0.83.
Vs proxies, draft-second order: beats P1,P2,P3,P4,P6; loses P5 = 5/6 = 0.83.
