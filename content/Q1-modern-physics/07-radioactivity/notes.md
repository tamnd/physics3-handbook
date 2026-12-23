---
title: Notes
---

## History

::: note {for=history}
Rutherford named the alpha and beta rays in 1899 [@rutherford1899]. He had found that a thin foil of aluminium stopped one kind and not the other. Paul Villard found the third kind, which a magnet did not bend, in 1900, and Rutherford later called it gamma. In the same year Rutherford measured the fall of the thoron current and wrote down the exponential law [@rutherford1900]. In 1903 he bent the alpha rays in strong magnetic and electric fields, and found them positive [@rutherford1903].
:::

In 1902 and 1903 Rutherford and Frederick Soddy, at McGill University in Montreal, put forward a bold idea. Each atom of a radioactive element changes by itself into an atom of another element. Chemists had thought for a century that elements never change. The law of the constant chance made the idea concrete: a fixed share of the atoms changes in each second.

At Manchester, Rutherford and Geiger counted alpha particles one by one in 1908 and measured their charge [@rutherford1908]. In the same year Rutherford received the Nobel Prize in chemistry, for his work on the disintegration of the elements. With Royds he then showed in 1909 that alpha particles become helium [@rutherford1909]. In 1910 Rutherford and Geiger tested the randomness of the decays, and Harry Bateman gave the Poisson law in a note to their paper [@rutherford1910]. In 1928 Geiger and Walther Müller built the counter that clicks.

Bateman solved the decay chains in 1910 [@bateman1910], the year of his note on the Poisson law. In 1928 Gamow explained the rule of Geiger and Nuttall by tunnelling [@gamow1928]. Ronald Gurney and Edward Condon found the same explanation at the same time. Frederick Reines shared the Nobel Prize in physics of 1995 for the detection of the neutrino. Clyde Cowan had died in 1974.

Willard Libby measured the first radiocarbon ages in 1949, on wood from Egyptian tombs of known age. He received the Nobel Prize in chemistry in 1960. Clair Patterson found, while he measured the lead of meteorites, that lead from the air of his laboratory spoiled his samples. He built a clean room, and went on to show that the lead of petrol had spread around the whole world. His work helped to end leaded petrol.

Hans Geiger and Walther Müller built the sealed tube with a thin wire in 1928 at Kiel. It was cheap and loud, and within a few years it became the tool of every laboratory that counted decays.

## Uses today

A smoke alarm holds a source of americium-241. Its alpha rays make the air in a small chamber conduct, and smoke lowers the current. Cobalt-60 sources treat tumours with gamma rays, and hospitals give iodine-131 to treat the thyroid. A doctor plans each dose with @eq:dcy-decay-law, since the activity falls while the source waits in its store.

Every count of a detector carries the error of @sec:dcy-poisson. A scan in nuclear medicine, a test for radon in a house and a measurement of a weak source all report $N \pm \sqrt{N}$. The time to count follows from the uncertainty that you need, as in @exr:dcy-count-time.

The half-lives of the nuclides are collected in the evaluated table NUBASE2020 [@kondev2021]. Its file gives measured half-lives for more than 2800 nuclides in their ground states. They go from far below a microsecond to far beyond the age of the Universe.

Hospitals use transient equilibrium every day. A generator holds molybdenum-99, with a half-life of about 66 hours, on a small column. Its daughter technetium-99m, with about 6 hours, is washed off in the morning for scans of bones and of the heart. By @eq:dcy-tmax it grows back to its largest amount in about 23 hours.

In many countries radon is the second cause of lung cancer after smoking [@who2009]. A test for a house leaves a small detector in a room for days or months. It reports the mean activity of radon per cubic metre of air.

Laboratories now count the carbon-14 atoms themselves with an accelerator mass spectrometer, and a milligram of carbon is enough. Doctors weigh each scan against its dose: by @fig:dcy-doses a CT of the chest gives about as much as three years of natural background.

Hospitals and laboratories check benches, hands and waste with Geiger counters every day. After the accident at Fukushima in 2011, many people bought small counters and published their own records of the background.

## Other books

Krane treats the decay law, the activity and the three kinds of decay at the level of this chapter [@krane2019]. Eisberg and Resnick give more on the theory of alpha and beta decay [@eisberg1985]. Knoll is the standard book on detectors, and his chapter on counting statistics goes further than @sec:dcy-poisson [@knoll2000]. F2 treats the Poisson law and the $\chi^2$ test as tools of data analysis (@sec:dis-poisson).

A1 uses the same isochron of Patterson for the age of the Sun (@sec:str-energy-source).

## Talk about it

- A nucleus has no memory, but a person ages. What would a population of people look like if each person had the same chance to die in each year?
- The decay constant does not depend on temperature. What would change in the world if it did?
- A count of 100 is uncertain by 10, but a count of 10 000 by only 100. Why does a larger count give a smaller relative error?
- Rutherford fitted a straight line to $\ln I$, and so do we. What does the logarithm do to the scatter of the readings?
- The helium of Royds came from inside a glass wall. How did the experiment rule out helium that leaked in from the air?
- A $\chi^2$ of 12.96 with 10 degrees of freedom does not show for certain that decays are random. What could a $\chi^2$ of 40 have told Rutherford?
- Radon is a noble gas. Why does that make radon, and not radium, the dangerous link of the uranium series?
- Ellis and Wooster measured heat, not electrons. Why was a calorimeter the right tool to find where the energy of a beta decay went?
- Radiocarbon ages count back from 1950, not from today. What happened to the carbon-14 of the air after 1950 that made a fixed year useful?
- Patterson's isochron assumes that no lead and no uranium came in or went out for thousands of millions of years. What would a meteorite that lost some of its lead do to the line?
- The simulated record of the lab has a ratio $s^2/\bar{n}$ of 1.17 with the salt. What would you need to decide whether this is chance?
- Bananas, salt substitute and granite all hold potassium-40 or uranium. Why is it hard to make a dose from them sound large or small to a friend?

## Where it goes

This chapter named the three rays, set up the decay law and tested the randomness of single decays. It then followed the daughters of a decay down a chain and found the energy of each decay from the masses of AME2020. In @sec:dcy-dating the decay law became a clock for bones, lavas and meteorites, and we set up the units of dose. The lab of @sec:dcy-geiger-lab tested the same Poisson law on the clicks of your own room. Chapter 8 puts the electrons on orbits around the nucleus. Later volumes treat alpha decay as a tunnel effect and beta decay as an effect of the weak force.
