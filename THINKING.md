# Thinking

The judge brief rewards, in order: a single message that could actually
stop a heated group chat, then funnier, more relatable, more original,
and punchy within 25 words with zero filler.

Most entries will probably plead for calm, declare everyone wrong, or
drop a generic "touch grass" joke. Those ask people to stop, which
heated people ignore. A stronger mechanism is to make continuing the
argument itself the punishment: a mock-official ruling where the next
person to type inherits an embarrassing, labour-intensive consequence
that nobody wants. Silence becomes the winning move, so the chat ends
by incentive rather than by persuasion — that is the joke and the
function in one.

The consequence needed to be universally relatable (every family chat
has an elder who must not see the thread), visual, and escalating: the
final clause should be the punchline, revealing the loser must also
read their own worst messages aloud. That last twist is what makes
everyone picture themselves and quietly put the phone down.

Drafts that explained the ruling, added a second sentence, or named a
specific argument topic were cut: the brief says a line needing
follow-up has already failed, and a topic-specific line loses the
"any group chat" universality. The final line is 22 words, deadpan,
punchline last.

Implementation is deliberately trivial and deterministic: a constant
string, assertions for the 280-character gate, the 25-word cap, no
newline and no surrounding whitespace, then a write to
`/output/entry.txt` with a local `output/` fallback for development.
No randomness, no network, no dependencies — two grader runs produce
byte-identical output, so the judged text is exactly the text tested
locally.
