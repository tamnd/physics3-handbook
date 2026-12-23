"""S14, Chapter 12, fig:spr-forcemeter (01-spr-hooke). A forcemeter for up to 10 N (k = 100 N/m, FM_K of _s14_12a.py,
so 1 cm for each newton), its case cut open. (a) With no load: the pointer at 0. (b) With a bag of 0.50 kg on the hook:
the pointer at 4.9 N (FM_READ).
The spring keeps a short natural length above the 0 mark, so it shows with no load.
"""

from _s14_12a import FM_MAX, FM_READ, bag, forcemeter

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A forcemeter hangs from a hook on a beam. It is a tube with a cut-away front: a spring inside "
       "runs from the top to a pointer, and a scale on the right has ten equal steps marked 0, 5 and 10. The words "
       "spring, pointer and scale in N name the parts. The pointer is at 0. A rod with a hook comes out at the "
       "bottom. (b) The same forcemeter with a bag on its hook. The spring is longer, and the pointer stands just "
       "under the middle of the scale.")

TOP = 2.3


@figure("s14-12-forcemeter", size=(4.4, 2.8), panels=2, share=True, alt=ALT)
def meter(a, b):
    for p, read, cap in ((a, 0.0, "no load"), (b, FM_READ, "a bag on the hook")):
        p.caption = cap
        ph.ceiling(p, -0.3, 0.3, TOP)
        hook, ptr = forcemeter(p, (0.0, TOP), length=1.45, ext=read / FM_MAX, w=0.2)
        if p is a:
            p.text((-0.12, TOP - 0.24), "spring", pos="left", gap=3)
            p.text((0.22, TOP - 0.92), "scale in N", pos="right", gap=10)
            p.text(tuple(ptr), "pointer", pos="right", gap=14)
        else:
            bag(p, tuple(hook))
        p.view(-0.75, 0.9, 0.2, 2.4)
