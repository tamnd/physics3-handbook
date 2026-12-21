"""M2, Chapter 9, fig:fou-lab-vowels. Simulated readings of lab:fou-voice-spectrum, not a measurement: the lines of
the vowels of hod, heed and who'd of the model reader (_m2_09), from the Hann spectrum of 0.25 s at 48 kHz, in dB
below the strongest line. The line 10, which gives the pitch, has a hollow dot, and the strongest line of each of the
first two humps, the readings of F_1 and F_2, is drawn in the accent colour."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import lab_lines, lab_reading

ALT = ("Three line spectra, one above the other, for the vowels of hod, heed and who'd, from 0 to 3.5 kilohertz "
       "and from minus 50 to 0 decibels. The lines are evenly spaced, about 125 hertz apart. In each spectrum the "
       "tenth line, near 1.2 to 1.3 kilohertz, has a small open circle, and two lines are coloured: for hod at 0.73 "
       "and 1.10 kilohertz, for heed at 0.26 and 2.33 kilohertz, and for who'd at 0.26 and 0.89 kilohertz.")


@figure("m2-09-lab-vowels", size=(FULL, 3.6), alt=ALT)
def lab_vowels(c):
    for k, w in enumerate(("hod", "heed", "who'd")):
        y0 = 2.4 * (2 - k)
        fr = ph.Frame(c, (0, 3500), (-50, 3), box=(0, y0, 9.0, y0 + 1.8))
        last = k == 2
        fr.axes("f" if last else "", "", "kHz" if last else "", "", xticks=[0, 500, 1000, 1500, 2000, 2500, 3000, 3500],
                xticklabels=["0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5"] if last else [""] * 8,
                yticks=[-50, -25, 0], grid=True)
        lv = lab_lines(w)
        l10, r1, r2 = lab_reading(w)
        for n, (f, db) in sorted(lv.items()):
            if f > 3500 or db < -50:
                continue
            col = "accent" if n in (r1[0], r2[0]) else "ink"
            c.segment(fr(f, -50), fr(f, db), color=col, width=style.VECTOR if col == "accent" else style.CTRL)
            if n == 10:
                fr.point(f, db, color="ink", hollow=True, r=1.6)
        for n, f in (r1, r2):
            c.label(fr(f, lv[n][1]), f"{f:.0f}", pos="above", gap=2, color="accent")
        c.label(fr(3500, 0), f"\\text{{{w}}}", pos="left", gap=2)
    c.label((-0.55, 3.6), "\\text{level}\\;(\\mathrm{dB})", pos="center")
