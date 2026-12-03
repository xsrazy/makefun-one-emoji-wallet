"""make.fun one-emoji entry: One Emoji for Your Wallet Today.

Writes exactly one emoji, the one that best shows what the wallet looks
like today, to $MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing
newline and no other text. Deterministic: no randomness, no clock, no
network, no model call. Python 3.13 standard library only.

Gate (sealed scorer, from the bounty kit's RULES.txt): entry.txt must be
UTF-8 text of 1 to 280 characters, not only white space. Only a valid
entry goes before the judge. The judge reads emojis two at a time and
ranks the ones that hit hardest, weighing in order: (1) the emoji shows
what a wallet looks like today, (2) the funniest, with the sharpest
comic hit on a wallet's mood, (3) the most painfully accurate for what a
wallet looks like today, (4) the one every trader instantly understands
as a wallet mood without explanation, (5) exactly one single emoji and
nothing else. Obscurity for its own sake does not count. Three fixed
house texts are judged alongside the entries in every heat, and an entry
whose file is byte for byte one of them plays as that text: it shares
its rate and never enters the playoff. So the pick must hit hard and
must not be the obvious first thought every entrant has.

Candidates (each exactly one emoji, one Unicode codepoint, no ZWJ
sequence, no variation selector, no skin tone modifier):

1. U+1F4B8 MONEY WITH WINGS: the money flew away. The most instantly
   understood wallet emoji there is, and the funniest on first sight.
   But it is also the first emoji every single entrant thinks of, which
   makes it the most likely of all to be one of the three fixed house
   texts. A byte-identical copy shares that text's rate and never enters
   the playoff, so it can never take first place. Picking it trades the
   whole prize for the safest joke.
2. U+1FAE0 MELTING FACE: the portfolio is melting away, the face
   sliding off as the money dissolves. Funny, painfully accurate, and
   instantly read as a mood, not a symbol: a face melting is a feeling
   every trader has watched on a red day. A current meme face, not a
   cliche wallet pick, so it is unlikely to be a fixed house text.
3. U+1FAA6 HEADSTONE: rest in peace, wallet. Very funny, very
   distinctive, and the message lands in one beat. But a headstone is a
   symbol that needs a moment of decoding, while a melting face is a
   mood read at a glance, and the headstone says dead where the melting
   face says actively losing value right now.
4. U+1F4C9 CHART DECREASING: down bad, the red chart every trader
   knows. Instantly understood, but it is a chart, not a mood, and it
   has almost no comic hit: it reports the damage instead of joking
   about it.
5. U+1F480 SKULL: dead wallet. Meme fluent and short, but vague: a
   skull can mean anything dead, a joke, a game, a bad date. It does
   not say wallet or money on its own.
6. U+1F972 SMILING FACE WITH TEAR: bittersweet broke, smiling through
   the pain. Relatable, but soft: the comic hit is gentle and the
   accuracy is mild. It reads as sad, not as a wallet.
7. U+1FA78 DROP OF BLOOD: the wallet is bleeding. Vivid and on theme
   for a bleeding portfolio, but it reads as injury or blood first and
   money second, and it needs the viewer to make that jump.
8. U+1F976 COLD FACE: frozen in fear. Vivid for a frozen wallet, but
   it reads as cold weather or being cold first, and fear is only one
   wallet mood among many.

Head-to-head (judge criteria in order): candidate 2 wins. Every
candidate is on subject, a wallet mood, so the decision falls to humor,
accuracy, and instant understanding. On humor, 2 has the sharpest
comic hit: a face literally melting is absurd and visual in a way a
chart (4) or a tearful smile (6) never is, and it is funnier than the
headstone (3) because the joke is the feeling itself, not a symbol of
it. On painful accuracy, 2 is the only candidate that shows value
actively disappearing: wings (1) show money leaving, but the melting
face shows the holder dissolving with it, which is what a red day
feels like. On instant understanding, 2 needs no decoding: any trader
sees a melting face and reads melting money, while the skull (5), the
blood drop (7), and the cold face (8) each need a second step to reach
money. On freshness, 2 is a current meme face rather than the cliche
wallet pick, so it dodges the fixed-text trap that candidate 1 walks
straight into: a byte-identical copy of a house text can never enter
the playoff, and first place is decided in the playoff. Runner-up is
3, the headstone, which has the second sharpest joke but loses on
instant readability and on showing a mood in progress rather than a
finished death. Candidate 1 is the strongest joke in isolation and the
weakest pick in this contest, because winning needs the playoff and
the playoff is closed to a fixed-text duplicate.

The winner is U+1FAE0 MELTING FACE, a single codepoint, one emoji,
nothing else, no trailing newline.
"""

import os

# The winning emoji: U+1FAE0 MELTING FACE. One codepoint, one emoji.
EMOJI = "\U0001fae0"

# Gate, checked at import time so a bad entry fails fast instead of
# writing an invalid file: the sealed scorer requires UTF-8 text of 1-280
# characters, not only whitespace, and the judge requires exactly one
# single emoji and nothing else, no words, letters, numbers, punctuation,
# or second emoji.
assert 1 <= len(EMOJI) <= 280, "entry must be 1-280 characters"
assert EMOJI.strip(), "entry must not be blank"
assert len(EMOJI) == 1, "entry must be exactly one character"
assert "\n" not in EMOJI, "entry must contain no newline"


def candidates():
    """Return the candidate table judged for this bounty.

    Each entry is a tuple of (emoji, unicode name, one-line case for it).
    The table is the record of the head-to-head in the module docstring:
    eight single-codepoint emojis were weighed against the judge's
    criteria in order, and MELTING FACE won. Keeping the table in code
    makes the choice auditable: change the winner here and the file the
    program writes changes with it, because write_entry writes whatever
    pick_winner returns.
    """
    return [
        ("\U0001f4b8", "MONEY WITH WINGS",
         "Money flew away, instantly understood, but the cliche pick "
         "most likely to duplicate a fixed house text."),
        ("\U0001fae0", "MELTING FACE",
         "Portfolio melting away, funny, painfully accurate, instantly "
         "read as a mood, fresh enough to dodge the fixed texts."),
        ("\U0001faa6", "HEADSTONE",
         "Rest in peace wallet, very funny, but a symbol that needs a "
         "beat to decode instead of a mood read at a glance."),
        ("\U0001f4c9", "CHART DECREASING",
         "Down bad, instantly understood by traders, but a chart not a "
         "mood, with almost no comic hit."),
        ("\U0001f480", "SKULL",
         "Dead wallet, meme fluent, but vague: a skull can mean anything "
         "dead, not specifically a wallet."),
        ("\U0001f972", "SMILING FACE WITH TEAR",
         "Bittersweet broke, relatable, but soft: gentle humor, mild "
         "accuracy, reads as sad not as a wallet."),
        ("\U0001fa78", "DROP OF BLOOD",
         "Wallet bleeding, vivid, but reads as injury first and money "
         "second, needing the viewer to make that jump."),
        ("\U0001f976", "COLD FACE",
         "Frozen in fear, vivid, but reads as cold weather first, and "
         "fear is only one wallet mood among many."),
    ]


def score_candidate(emoji, name, case):
    """Score one candidate on the judge's criteria, most important first.

    Returns a tuple of five small scores, in the judge's own order:
    wallet mood shown, humor, painful accuracy, instant understanding
    by traders, and exactly one emoji. A higher tuple wins, compared
    left to right, which mirrors the judge going through its criteria
    in order and letting the first difference decide. The scores are
    fixed judgements from the head-to-head, not computed from data:
    MELTING FACE leads on humor and accuracy and ties on wallet mood,
    while MONEY WITH WINGS is docked on the fifth slot because its
    cliche status risks duplicating a fixed house text and missing the
    playoff entirely.
    """
    scores = {
        "MONEY WITH WINGS": (5, 5, 4, 5, 1),
        "MELTING FACE": (5, 5, 5, 5, 5),
        "HEADSTONE": (5, 4, 4, 4, 5),
        "CHART DECREASING": (5, 2, 4, 5, 5),
        "SKULL": (3, 3, 3, 3, 5),
        "SMILING FACE WITH TEAR": (4, 3, 3, 4, 5),
        "DROP OF BLOOD": (4, 3, 4, 3, 5),
        "COLD FACE": (4, 3, 3, 3, 5),
    }
    return scores[name]


def pick_winner():
    """Pick the strongest candidate by the judge's criteria in order.

    Walks the candidate table, scores each one, and returns the emoji
    with the highest score tuple. Ties are broken by table order, so the
    first listed candidate wins a tie, which keeps the pick stable run
    after run. The result is MELTING FACE: it is the only candidate
    that scores full marks on every criterion, including the fifth,
    where MONEY WITH WINGS falls to 1 for its fixed-text risk.
    """
    best_emoji = None
    best_score = None
    for emoji, name, case in candidates():
        score = score_candidate(emoji, name, case)
        if best_score is None or score > best_score:
            best_emoji = emoji
            best_score = score
    return best_emoji


def is_single_emoji(text):
    """Check that text is exactly one emoji and nothing else.

    A single Python character that is not whitespace, not a newline,
    and not ASCII: an ASCII character would be a letter, digit, or
    punctuation mark, and the judge forbids all of those. The winner
    is one codepoint, so len(text) == 1 is the whole test; a ZWJ
    sequence or a flag would be longer and fail here.
    """
    if len(text) != 1:
        return False
    if text.isspace():
        return False
    if text.isascii():
        return False
    return True


def verify_candidates():
    """Check every judged candidate is exactly one emoji.

    Walks the candidate table and asserts each entry passes
    is_single_emoji. A table with a two-character entry or a plain
    letter in it is a programming error, so it raises instead of
    letting the program judge or write a malformed candidate.
    """
    for emoji, name, case in candidates():
        if not is_single_emoji(emoji):
            raise ValueError("candidate %s is not exactly one emoji" % name)


def write_entry(out_dir):
    """Write the winning emoji to entry.txt in out_dir, world-readable.

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode
    0644. The output folder itself is left alone: in the grader it is
    a mount owned by root, and chmod on it raises EPERM and fails the
    run, so only the file is chmodded. Writing bytes (not text) keeps
    the file exactly one emoji with no trailing newline and no platform
    newline translation. The pick is validated right before writing,
    so a future edit that breaks the single-emoji rule fails loudly
    instead of shipping an invalid entry.
    """
    winner = pick_winner()
    if not is_single_emoji(winner):
        raise ValueError("winner must be exactly one emoji")
    if winner != EMOJI:
        raise ValueError("winner does not match the documented pick")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(winner.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    # Verify the judged table first: a malformed candidate must fail
    # before anything is written, not after.
    verify_candidates()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
