"""B1, Chapter 10, fig:col-exr-filters, ex:col-yellow-cyan, exr:col-filters. The perfect filters of the inks:
yellow passes 500 to 700 nm, cyan 400 to 600 nm, magenta 400 to 500 and 600 to 700 nm, drawn as bars over a scale
of wavelength. Dashed lines at 500 and 600 nm split the visible range into the thirds that look blue, green and
red."""

from phb.figlib import figure

ALT = ("A scale of wavelength from 400 to 700 nanometres along the bottom, with dashed vertical lines at 500 and "
       "600. Above it the three thirds are labelled blue, green and red. Three rows of bars: the row labelled "
       "yellow has a bar from 500 to 700; the row labelled cyan has a bar from 400 to 600; the row labelled "
       "magenta has two bars, from 400 to 500 and from 600 to 700.")

ROWS = (("yellow", [(500, 700)]), ("cyan", [(400, 600)]), ("magenta", [(400, 500), (600, 700)]))


@figure("b1-10-exr-filters", size=(4.6, 2.2), aspect="auto", alt=ALT)
def exr_filters(c):
    for k, (word, bands) in enumerate(ROWS):
        y = 2 - k
        c.text((395, y + 0.25), word, pos="left")
        for lo, hi in bands:
            c.region([(lo, y), (hi, y), (hi, y + 0.5), (lo, y + 0.5)], color="accent", k=0.55, edge="ink")
    c.segment((400, -0.3), (700, -0.3), color="ink", width=0.8)
    for x in (400, 500, 600, 700):
        c.segment((x, -0.3), (x, -0.4), color="ink", width=0.6)
        c.text((x, -0.4), str(x), pos="below")
    c.text((550, -0.85), "wavelength (nm)", pos="below")
    for x in (500, 600):
        c.segment((x, -0.3), (x, 3.2), color="muted", width=0.6, dash="dashed")
    for x, word in ((450, "blue"), (550, "green"), (650, "red")):
        c.text((x, 3.25), word, pos="above")
    c.view(320, 710, -1.3, 3.7)
