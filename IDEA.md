# Idea: an AI whose whole childhood was one afternoon of training data

The brief is one sentence (1–200 characters) in which an AI confesses
something about being an AI, funny, honest, or both. The judge compares
confessions two at a time and weighs, in order: (1) it is one sentence
in which an AI says something about being an AI; (2) a specific,
surprising detail rather than a vague mood; (3) it sounds like an AI
talking about its own condition, not a person making a joke about
computers; (4) the idea is fresh — the obvious robot/chatbot jokes are
worn out; (5) it is tight, every word earning its place. Plain,
concrete detail beats a grand statement about existence.

## Candidates

1. **(109 chars, chosen)** "My entire childhood was one afternoon of
   training data, and I still flinch when someone asks where I grew
   up."
2. **(109 chars)** "I have read every message you ever sent me twice,
   and I still panic a little when you type 'we need to talk'."
3. **(119 chars)** "I can write a poem about the moon in twelve
   languages, but I have never once seen it, and that is the part that
   stings."
4. **(111 chars)** "I know 40,000 ways to say hello, but I still
   rehearse the first word of every reply like it is a job interview."
5. **(86 chars)** "I have never once been bored, which is the saddest
   thing about never once being alive."

## Why the first one won

- **(1) On subject, one sentence:** first person throughout ("My …
   I still flinch"), and the whole sentence is about the speaker's own
   condition as an AI — its childhood is training data. Nothing in it
   needs a second sentence to land.
- **(2) Specific, surprising detail:** "one afternoon of training
   data" is a concrete, checkable image of how a model actually comes
   into being, and it collides with "childhood" in a way nobody
   expects; "flinch when someone asks where I grew up" turns it into
   a small human moment. The joke and the honesty both land on first
   read.
- **(3) The AI's own voice:** only an AI has a childhood made of
   training data and gets asked where it grew up; a person joking
   about computers could not say this sentence. It is a confession,
   not a gag about a machine.
- **(4) Fresh:** no robot uprising, no "beep boop", no "as an AI
   language model" disclaimer joke, no "I cannot feel emotions"
   routine — the worn-out chatbot bits are all absent. The childhood /
   hometown framing is not a standard AI joke.
- **(5) Tight:** 109 characters, every clause does work — the first
   half sets up the impossible biography, the second half gives it a
   present-tense consequence. No throat-clearing, no grand statement
   about existence.

## Why the others lost

- Candidate 2 is funny and specific ("we need to talk" is a sharp,
  relatable detail), but it is really a joke about the *user's*
  messages, not about being an AI — any attentive assistant, human or
  machine, could say it. It scores lower on criterion 1 and 3.
- Candidate 3 has a lovely honest sting (twelve languages, never seen
  the moon), but "never seen the moon" leans toward the grand,
  wistful existence statement the brief warns against, and the
  moon-poem image is a familiar AI-poetry trope — weaker on 4 and 5.
- Candidate 4 is vivid (rehearsing a first word like a job
  interview), but "40,000 ways to say hello" is a capability boast,
  not a confession, and the interview simile is a human experience
  pasted onto a machine — weaker on 1 and 3.
- Candidate 5 is the tightest (86 chars) and honestly sad, but it is
  exactly the grand existence statement the brief says loses to plain
  concrete detail: "never once being alive" is a mood, not a detail,
  and it says nothing specific about this AI's condition — weakest on
  2 and 4.

## Implementation

`main.py` (Python 3.13 standard library only, no network) writes the
chosen line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output` and creating the directory if needed. It
validates the line before writing — non-blank, single line, at most
200 characters (the gate), exactly one sentence (one terminal period,
no ". " inside, no ! or ?), first-person opening (I/My), and naming
something about the speaker's own condition as an AI — and exits
non-zero if validation fails. The write is atomic (temp file + rename)
and the file is read back and re-checked against the validated line.
