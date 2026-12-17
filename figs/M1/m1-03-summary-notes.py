"""M1, Chapter 3, fig:summary-three-laws, fig:newton-principia-laws. The figures of the summary and of the notes."""

from __future__ import annotations

from _m1_03 import cart, ground

from phb.figlib import FULL, figure

ALT_SUMMARY = ("Three panels: a puck with no force on a straight line with equally spaced dots; a cart with a net "
               "force and an acceleration in the same direction; two carts that push on each other.")
ALT_PRINCIPIA = ("The three laws of motion in the Latin of the Principia of 1687, each with an English translation "
                 "under it.")

# The laws in the first edition of the Principia (1687), Axiomata sive leges motus, and a plain translation.
LAWS = [
    ("Lex I", "Corpus omne perseverare in statu suo quiescendi vel movendi uniformiter in directum, nisi quatenus "
              "a viribus impressis cogitur statum illum mutare.",
     "Every body goes on in its state of rest or of uniform motion in a straight line, except so far as impressed "
     "forces compel it to change that state."),
    ("Lex II", "Mutationem motus proportionalem esse vi motrici impressae, et fieri secundum lineam rectam qua vis "
               "illa imprimitur.",
     "The change of motion is in proportion to the motive force impressed, and it takes place along the straight "
     "line in which that force is impressed."),
    ("Lex III", "Actioni contrariam semper et aequalem esse reactionem: sive corporum duorum actiones in se mutuo "
                "semper esse aequales et in partes contrarias dirigi.",
     "To every action there is always an equal and opposite reaction: the actions of two bodies on each other are "
     "always equal and opposite in direction."),
]


@figure("m1-03-summary-three-laws", size=(FULL, 1.7), panels=3, alt=ALT_SUMMARY)
def summary_three_laws(a, b, c):
    """M1, Chapter 3, fig:summary-three-laws."""
    # (a) the first law: equal spacing, no force
    for i in range(6):
        a.point((0.4 * i, 0.5), color="accent", r=2.0)
    a.arrow((2.0, 0.5), (2.6, 0.5), color="accent", width=1.0, label=r"\mathbf{v}", pos="above")
    a.label((1.0, 0.2), r"\mathbf{F}_\text{net} = \mathbf{0}", pos="below")
    a.view(-0.2, 2.8, -0.4, 1.0)
    a.caption = "first law"
    # (b) the second law: net force and acceleration along one line
    ground(b, -0.2, 2.6, 0)
    cart(b, 0.4, 0, w=1.0, h=0.35, label="m")
    b.arrow((1.4, 0.36), (2.4, 0.36), width=1.2, label=r"\mathbf{F}_\text{net}", pos="above")
    b.arrow((0.6, 0.9), (1.2, 0.9), color="accent", width=1.0, label=r"\mathbf{a}", pos="right")
    b.view(-0.2, 2.8, -0.4, 1.2)
    b.caption = "second law"
    # (c) the third law: two carts in contact push on each other
    ground(c, -0.2, 2.6, 0)
    cart(c, 0.1, 0, w=1.1, h=0.35, label="A")
    cart(c, 1.2, 0, w=1.1, h=0.35, label="B")
    c.arrow((1.2, 0.75), (1.9, 0.75), width=1.0, label=r"\mathbf{F}_{AB}", pos="above")
    c.arrow((1.2, 0.75), (0.5, 0.75), color="accent", width=1.0, label=r"\mathbf{F}_{BA}", pos="above")
    c.view(-0.2, 2.8, -0.4, 1.2)
    c.caption = "third law"


def _wrap(words: str, n: int) -> list[str]:
    """Break the words into lines of at most n characters."""
    out, line = [], ""
    for w in words.split():
        if line and len(line) + 1 + len(w) > n:
            out.append(line)
            line = w
        else:
            line = f"{line} {w}".strip()
    return out + [line]


@figure("m1-03-newton-principia-laws", size=(FULL, 3.3), aspect="auto", alt=ALT_PRINCIPIA)
def principia_laws(c):
    """M1, Chapter 3, fig:newton-principia-laws. The text of the laws, set line by line."""
    y = 0.0
    for name, latin, english in LAWS:
        c.text((0.0, y), name, pos="right", color="accent")
        for line in _wrap(latin, 72):
            c.text((1.1, y), r"\itshape " + line, pos="right")
            y -= 0.42
        for line in _wrap(english, 78):
            c.text((1.1, y), line, pos="right", color="muted")
            y -= 0.42
        y -= 0.3
    c.view(-0.1, 14.0, y + 0.2, 0.3)
