"""S15, Chapter 3, fig:kpe-exr-match (exr:kpe-match). Three energy bar charts with no numbers, drawn with bar_chart of
_s15_03a.py, each with the stores K, U_g and U_s before and after, and no bar for work:
(a) all U_s before, all K after (the puck that leaves the spring);
(b) all K before, half K and half U_g after (the ball at half its greatest height, zero at the hand);
(c) all U_g before, all K after (the stone from the bridge).
The fourth motion of the problem, U_s before and U_g after, has no chart: the reader draws it.
"""

from _s15_03a import bar_chart

from phb.figlib import figure

CHARTS = (("(a)", {"Us": 1.0}, {"K": 1.0}),
          ("(b)", {"K": 1.0}, {"K": 0.5, "Ug": 0.5}),
          ("(c)", {"Ug": 1.0}, {"K": 1.0}))
for _, _b, _a in CHARTS:
    assert abs(sum(_b.values()) - sum(_a.values())) < 1e-12

ALT = ("Three energy bar charts, (a), (b) and (c), each with bars K, U_g and U_s before and after, and no numbers. "
       "(a): before, only U_s has a bar; after, only K has a bar of the same height. (b): before, only K has a bar; "
       "after, K and U_g each have a bar half as tall. (c): before, only U_g has a bar; after, only K has a bar of "
       "the same height.")

W, GAP, SEP, STEP = 0.26, 0.08, 0.34, 2.75


@figure("s15-03-exr-match", size=(5.2, 1.9), alt=ALT)
def match(c):
    for i, (name, before, after) in enumerate(CHARTS):
        x = i * STEP
        tops = bar_chart(c, (x, 0.0), before, after, scale=1.2, w=W, gap=GAP, sep=SEP, head_drop=0.42)
        c.text(((x + tops["right"]) / 2, 1.45), name, pos="above")
