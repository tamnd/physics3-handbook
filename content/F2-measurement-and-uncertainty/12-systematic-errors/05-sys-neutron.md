---
title: The neutron lifetime
---

A free neutron decays into a proton, an electron and an antineutrino. Its mean life $\tau_\mathrm{n}$ is close to 15 minutes. The value sets how many neutrons survived to form helium in the first minutes of the universe. Together with the asymmetry of the decay, it also fixes the strength of the weak interaction for the quarks [@czarnecki2018]. Two kinds of experiment measure $\tau_\mathrm{n}$, and today they disagree by about 9 s. Nobody yet knows why. This is the second test of @sec:sys-finding, a second method, carried out by a whole field over thirty years.

## Two methods

@fig:sys-neutron-methods shows them. A bottle experiment stores ultracold neutrons, which move at a few metres per second. Material walls, gravity or a magnetic field can hold them for many minutes. After a storage time $t$ the experiment counts the survivors, and it repeats this for several values of $t$. Their number falls as $\mathrm{e}^{-t/\tau}$. But every other way to lose a neutron makes the bottle empty faster. A neutron can be absorbed in a wall, or escape through a gap in the field. So the bottle measures the total rate of loss, and the extra losses must be found and taken away. A loss that nobody finds makes $\tau_\mathrm{n}$ too short.

::: figure fig:sys-neutron-methods {fig=f2-12-neutron-methods width=1}
The two ways to measure the neutron lifetime, as schematics, not to scale. (a) A bottle holds ultracold neutrons for a storage time $t$, and then the survivors are counted. Any other loss, such as through the walls, empties the bottle faster. (b) A beam of cold neutrons passes through a trap that collects the protons of the decays in a known length of beam. A detector counts the protons, and a thin monitor downstream counts the neutrons.
:::

A beam experiment sends cold neutrons through a trap for protons. It counts the protons from decays in a known length of the beam. A monitor downstream counts the neutrons that pass, with an efficiency found by calibration. The lifetime is the number of neutrons in that length divided by the rate of decays in it. A proton that the detector misses makes $\tau_\mathrm{n}$ too long, and so does a monitor that counts too many neutrons. The two methods share none of their main corrections. A missed effect would push them apart, the bottle low and the beam high.

## The numbers

The Particle Data Group lists 29 results from 1972 to 2021 [@navas2024]. @fig:sys-neutron shows those from 1989 on with $u$ below 6 s. PDG averages eight bottle results and prints $\tau_\mathrm{n} = 878.4 \pm 0.5$ s with the scale factor 1.8. It leaves out the beam results. With the beam result of comparable uncertainty added, the mean would be 878.6 s with $u = 0.6$ s and the scale factor 2.2.

::: figure fig:sys-neutron {fig=f2-12-neutron width=1}
The neutron lifetime in the PDG listing of 2024, from `neutron-lifetime` [@navas2024]. These are the results from 1989 on with $u$ below 6 s that were not withdrawn. Filled dots are bottle results, hollow dots beam results. The eight bottle results that PDG averages and the beam results of 1996 and 2013 are in colour; superseded and unused results are grey. The narrow band is the weighted mean of the eight bottles, the wide band that of the two beams, each $\pm u$.
:::

For each result take $u$ as the mean of its upper and lower uncertainties, with the statistical and systematic parts added in quadrature. The weighted mean of the eight bottles (@sec:cmb-weighted-mean) is then 878.394 s with $u = 0.260$ s. But $\chi^2 = 23.76$ for 7 degrees of freedom, so the Birge ratio is 1.84 (@sec:cmb-consistency). A $\chi^2$ this large or larger has the chance 0.0013. One result, SEREBROV 18 at 881.5 s [@serebrov2018], gives 11.35 of the $\chi^2$. PDG scales $u$ by its scale factor, a form of the Birge ratio, and $0.260 \times 1.84 = 0.48$ s, printed as 0.5.

::: example ex:sys-neutron-gap (Bottle against beam)
The two beam results are YUE 13, $887.7 \pm 1.2 \pm 1.9$ s [@yue2013], and BYRNE 96, $889.2 \pm 4.8$ s. Are they compatible with the bottles?

Their weighted mean is 887.966 s with $u = 2.038$ s, and $\chi^2 = 0.079$ for one degree of freedom, so the two beams agree. The bottles minus the beams give
$$ d = 878.394 - 887.966 = -9.572\ \mathrm{s}, \qquad u(d) = \sqrt{0.260^2 + 2.038^2} = 2.055\ \mathrm{s} . $$
The two means share no input, so $\zeta = d/u(d) = -4.66$ (@sec:cmb-two-results). Suppose we scale the bottle uncertainty by its Birge ratio first, to $0.479$ s. Then $u(d) = 2.094$ s and $\zeta = -4.57$. The two methods cannot both be right within their budgets. At least one of them has an effect that its budget lacks.
:::

## Where is the error?

Each side has chased its own suspects. The beam group at NIST measured the efficiency of its neutron monitor directly. Their result moved from 886.3 s in 2005 to 887.7 s in 2013. Its systematic uncertainty fell from 3.2 to 1.9 s, and the gap did not close [@yue2013]. The bottle groups moved to magnetic traps, where the neutrons never touch a wall. One such trap gave 877.7 s in 2018 and 877.75 s in 2021 [@pattie2018; @gonzalez2021], in line with the material bottles.

The older bottle results in grey lay higher, near 885 to 888 s. Later work by the same groups moved them down. PDG marks MAMPE 89 at 887.6 s as superseded by STEYERL 12 at 882.5 s. ARZUMANOV 00 at 885.4 s gave way to 881.6 s and then 880.2 s. The bottle value itself has moved by several of its old uncertainties, as the constants of @sec:sys-history did.

A third test compares with another quantity. The lifetime is tied to the ratio of the axial and vector couplings of the weak interaction, which the decay asymmetry measures. Czarnecki, Marciano and Sirlin found that the asymmetry agrees with the bottle value and not with the beam [@czarnecki2018]. That points at the beam, but it does not find the missing effect. If the gap were new physics, not an error, a beam that counts only protons would have to miss decays that make none. That would be $1 - 878.394/887.966$, or 1.08 percent of all decays. The listing of 2026 gives 878.3 s with $u = 0.4$ s, close to that of 2024 [@takahashi2026]. PDG does not average across the gap. An average would hide a problem that nobody has solved.

::: check chk:sys-neutron
1. A bottle loses neutrons through its walls as well as by decay. Does a loss that nobody corrects make the measured $\tau_\mathrm{n}$ too long or too short?
2. Why would a missed effect push the two methods in opposite directions?
3. Leave out SEREBROV 18. Does the gap between the bottles and the beams close?
:::
