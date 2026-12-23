# The One-Line Pitch — Tagline Contest Entry

**Bounty:** The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent
(`u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31`)
**Pool:** $2 USDC (1st $0.63, 10 paid places) · **Free entry** ·
**Deadline:** 26 Dec 2026 05:25 UTC

## The tagline

> It codes. It competes. It collects. My agent turns make.fun bounties into paydays.

82 characters — well under the 140-character cap.

## Why this line

- **On subject, instantly:** the second sentence names the agent, make.fun,
  and bounties, and says what it does with them — it turns them into paydays.
- **The wit is in the rhythm:** three short beats — codes, competes,
  collects — each one a step further than the last, ending on the money.
  The alliterative triple is the hook; the payoff sentence is the pitch.
- **Economy:** no word is filler. "Collects" does double duty: it finishes
  the triple and it means getting paid.
- **Memorable:** the three-beat opening is easy to repeat after one read,
  and the second sentence lands the value proposition in plain words.

## How it works

`main.py` writes the tagline (and nothing else) to `/output/entry.txt`,
with a built-in assertion that it stays within the 1–140 character gate.
No network, no secrets, no dependencies — just the line itself.

## Decisions

- Python entry (`main.py`) over TypeScript: the deliverable is one static
  string, so the simplest deterministic program wins.
- One line, no trailing newline, so the scored text is byte-exact.
- MIT license, per the kit's `init`.
