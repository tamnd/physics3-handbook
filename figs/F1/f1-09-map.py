"""F1, Chapter 9, fig:pwl-map. The 697 earthquakes of magnitude 6.0 or more of 2019 to 2023 (data/F1/usgs-comcat), at
their longitude and latitude. The size of a dot grows with the magnitude, and the earthquakes of magnitude 7.0 or more
are in the accent. No coastlines are drawn.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_09 import M6

ALT = ("A rectangle of latitude from minus 90 to 90 degrees up and longitude from minus 180 to 180 degrees across, "
       "with a grid every 30 degrees. About 700 small black dots, larger for larger magnitude, lie along narrow belts: "
       "a ring around the edges of the Pacific, at both side edges and down the left, and a belt across the middle "
       "from about 0 to 100 degrees east. Dots in the accent, of magnitude 7 or more, lie mostly on the same belts. "
       "Large areas, such as most of the middle of the Pacific and the far north and south, are empty.")


@figure("f1-09-map", size=(FULL, 2.9), alt=ALT)
def eq_map(c):
    f = Frame(c, (-180, 180), (-90, 90), (0, 0, 4.6, 2.3))
    f.axes(xlabel="longitude", ylabel="latitude", xticks=list(range(-180, 181, 60)), yticks=list(range(-90, 91, 30)),
           xticklabels=["$-180$", "$-120$", "$-60$", "0", "60", "120", "180"],
           yticklabels=["$-90$", "$-60$", "$-30$", "0", "30", "60", "90"], over=0.0)
    for lon, lat, m in sorted(M6, key=lambda t: t[2]):
        f.mark(lon, lat, color="accent" if m >= 7.0 else "ink", r=0.7 + 0.9 * (m - 6.0))
