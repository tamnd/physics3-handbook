"""B1, Chapter 11, fig:wth-thunder, Section 4 (clouds and fog). Thunder at Noi Bai in 2024: the reports whose weather
holds the code TS (TS, TSRA, VCTS and the like; _b1_11.REPORTS). (a) The number of days of each month, local time,
with at least one such report: 74 days, from April (7) to October (1), most in June (18). (b) The number of reports
in each hour of the day, local time: 269 in all, 121 of them (45 %) from 17:00 to 22:59, the most (26) at 20:00."""

from collections import Counter

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import REPORTS

TS = [r for r in REPORTS if "TS" in r["wx"]]
DAYS = Counter(d.month for d in {r["local"].date() for r in TS})
HOURS = Counter(r["local"].hour for r in TS)
assert len(TS) == 269 and sum(DAYS.values()) == 74
assert dict(DAYS) == {4: 7, 5: 10, 6: 18, 7: 14, 8: 12, 9: 12, 10: 1}
assert sum(HOURS[h] for h in range(17, 23)) == 121 and max(HOURS.values()) == HOURS[20] == 26

ALT = ("Two bar charts. Left: the number of days with thunder in each month of 2024, months 1 to 12. There are no "
       "bars from January to March; the bars rise from 7 in April to a peak of 18 in June, stay at 12 to 14 until "
       "September and drop to 1 in October. Right: the number of reports with thunder in each hour of the day, "
       "from 0 to 23. The bars are 3 to 14 through the night and the day, and rise to between 17 and 26 from 17 "
       "to 22 hours, with the tallest at 20.")


def bars(c, counts, keys, w):
    for k in keys:
        n = counts.get(k, 0)
        if n:
            c.region([(k - w, 0), (k + w, 0), (k + w, n), (k - w, n)], color="accent", k=0.45, edge="ink",
                     width=0.4)


@figure("b1-11-thunder", size=(5.2, 2.4), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def thunder(a, b):
    ph.plot_frame(a, 0.3, 12.7, 0, 20, x="", y="n", xticks=list(range(1, 13)), yticks=[0, 5, 10, 15, 20],
                  grid=False)
    bars(a, DAYS, range(1, 13), 0.35)
    a.caption = "days with thunder in each month"
    ph.plot_frame(b, -0.7, 23.7, 0, 30, x="", y="n", xticks=[0, 3, 6, 9, 12, 15, 18, 21],
                  yticks=[0, 10, 20, 30], grid=False)
    bars(b, HOURS, range(24), 0.4)
    b.caption = "reports with thunder in each hour"
