---
title: Summary
---

- Three checks catch most wrong results: the unit check, the check of limiting cases, and the check of the size. Each one is cheap, and each one misses some errors, so use all three.
- Write the unit with every number in every line, and convert to SI at the start. The Mars Climate Orbiter was lost in 1999 because one program wrote impulses in pound-force seconds and another read them as newton seconds, a factor of 4.45. The orbiter passed Mars 57 km up, where 226 km had been planned. In 1983 the crew of a Boeing 767 used pounds where they needed kilograms, and the aircraft left with less than half the fuel it needed. A check of dimensions cannot catch either error, since the two units have the same dimension and differ by a pure number.
- A formula must give the known result in each limit and special case, keep each symmetry of the problem, and have the right sign. The range $R = v^{2}\sin 2\theta/g$ is zero at 0° and 90°, greatest at 45°, and the same at $\theta$ and $90° - \theta$. The Atwood machine has $a = 0$ for equal masses and $a = g$ when one mass is zero, and $T = mg$ for equal masses. A formula wrong by a factor that is the same everywhere passes every limit.
- Estimate the size of a result before the calculation, and look for an error first when the two differ by a large factor. OPERA found neutrinos 60.7 ns early over 730.5 km, which would mean $(v - c)/c = 2.5 \times 10^{-5}$. The neutrinos of SN 1987A arrived about 3 hours before its light after 162 000 years, which bounds $|v - c|/c$ below about $2 \times 10^{-9}$, ten thousand times less. The early arrival came from a cable that was not properly connected, and the corrected result agreed with the speed of light.
- The events of SN 1987A give two bounds. The time from the first neutrino to the photographs, 3.04 h, bounds $|v - c|/c$ below $2.1 \times 10^{-9}$. The 11 events of Kamiokande II, from 7.5 MeV to 35.4 MeV, came within 12.44 s, which bounds the change of $(v - c)/c$ with the energy below $2.4 \times 10^{-12}$. A speed in proportion to the energy, with the value of OPERA at 17 GeV, would have spread the burst over 58 hours.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R$ | the range of a projectile on level ground | @sec:san-limits |
| $v$ | the speed of a projectile at launch, or the speed of a neutrino | @sec:san-limits |
| $\theta$ | the angle of launch above the horizontal | @sec:san-limits |
| $g$ | the acceleration of free fall | @sec:san-limits |
| $m_1$, $m_2$ | the two masses of an Atwood machine | @sec:san-limits |
| $a$ | the acceleration of the masses | @sec:san-limits |
| $T$ | the tension of the string, or the time of travel of light from a supernova | @sec:san-limits |
| $f$ | the focal length of a lens | @sec:san-limits |
| $d_\mathrm{o}$, $d_\mathrm{i}$ | the distances of the object and of the image from a lens | @sec:san-limits |
| $c$ | the speed of light | @sec:san-size |
| $L$ | the distance from CERN to the detector of OPERA | @sec:san-size |
| $t_c$ | the time that light takes over $L$ | @sec:san-size |
| $\delta t$ | the time by which the neutrinos arrive early | @sec:san-size |
| $\epsilon$ | the part $(v - c)/c$ | @sec:san-size |
| $\Delta t$ | the time from the first neutrino of SN 1987A to the first photographs | @sec:san-neutrino-lab |
