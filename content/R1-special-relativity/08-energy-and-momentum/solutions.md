---
title: Solutions
---

## Check yourself

::: answer chk:emc-ready
1. $\gamma = 1/\sqrt{1 - 0.36} = 1.25$ at $0.6c$, and $1/\sqrt{1 - 0.64} = 5/3 = 1.667$ at $0.8c$.
2. By @eq:lrt-add-across with $u'_x = 0$, $u_x = 0.6c$ and $u_y = 0.5c/1.25 = 0.4c$.
3. $E = 1.25 \times 938.272 = \qty{1172.84}{MeV}$ and $p = 0.75 \times 938.272 = \qty{703.70}{MeV}/c$.
4. $(1 - x)^{-1/2} \approx 1 + \tfrac{1}{2}x + \tfrac{3}{8}x^2$. At $x = 0.01$ this gives 1.0050375, while $1/\sqrt{0.99} = 1.0050378$.
:::

::: answer chk:emc-momentum
1. $u_x = 0.6c$ and $u_y = -0.3c/1.25 = -0.24c$.
2. $p = \beta_u\gamma_u mc = 0.75 \times 938.272 = \qty{703.70}{MeV}/c$. Newton gives $0.6 \times 938.272 = \qty{562.96}{MeV}/c$.
3. At low speed the factor is known, $f(u) \to 1$, and that fixes $f(v)$. The check with $\gamma_w = \gamma_v\gamma_u$ then shows that the condition holds at every $u$, not only in the limit.
4. The momentum $Ft$ has no upper limit. The speed has one, $c$, which it never reaches.
:::

::: answer chk:emc-energy
1. $K = (5/3 - 1) \times 0.511 = \qty{0.3407}{MeV}$. Newton gives $0.32 \times 0.511 = \qty{0.1635}{MeV}$.
2. When $\gamma_u = 2$, so $u = \sqrt{1 - 1/4}\,c = 0.866c$.
3. By $\qty{1}{J}/c^2 = \qty{1.11e-17}{kg}$.
4. Yes. The hot tea has more energy at rest, so it has more mass. A cup of \qty{0.3}{kg} that cools by \qty{60}{K} gives off $0.3 \times 4186 \times 60 = \qty{75348}{J}$ and loses \qty{8.4e-13}{kg}.
:::

::: answer chk:emc-relation
1. $E = \sqrt{2} \times 938.272 = \qty{1326.92}{MeV}$, and $u/c = pc/E = 1/\sqrt{2} = 0.70711$.
2. $mc^2 = \sqrt{25 - 16} = \qty{3}{GeV}$, so $m = \qty{3}{GeV}/c^2$. The speed is $u/c = 4/5 = 0.8$.
3. No. A particle of zero mass moves at $c$ in every frame.
4. For particles of zero mass, such as the photon.
:::

::: answer chk:emc-bertozzi
1. Newton's $\tfrac{1}{2}mu^2$ equals $K$ at $u = c$ when $K = \tfrac{1}{2}mc^2 = \qty{0.255}{MeV}$. A proton has $u = 0.5c$ when $\gamma_u = 1/\sqrt{0.75} = 1.15470$, so $K = 0.15470 \times 938.272 = \qty{145.15}{MeV}$.
2. $u/c = \sqrt{0.5 \times 1.522}/1.011 = 0.86286$, and $t = \qty{8.4}{m}/(0.86286c) = \qty{3.247e-8}{s}$.
3. To check that the electrons had the energy that the accelerator gave. The heat for each electron matched it, so the slow speeds were not due to lost energy.
4. At \qty{15}{MeV} the electron moves at $c$ to within $5.4 \times 10^{-4}$. Any rest energy far below \qty{15}{MeV} gives almost the same time, so the run shows only that $u$ does not pass $c$ by more than the error of the timing.
:::

::: answer chk:emc-nuclear
1. Barium and krypton have $56 + 36 = 92$ protons, as many as uranium, so the neutral atoms on both sides hold 92 electrons.
2. $B/A = 28.296/4 = \qty{7.074}{MeV}$. The mass defect is $28.296/931.494 = \qty{0.030377}{u}$, which is $7.53 \times 10^{-3}$ of the $\qty{4.032980}{u}$ of two atoms of hydrogen 1 and two neutrons.
3. From the kinetic energy of the particles that go in. The products have more mass than the reactants.
4. Iron 56 lies near the top of the curve, with $B/A = \qty{8.790}{MeV}$. Two of them would make tellurium 112, with only \qty{8.401}{MeV}. Every nucleus lighter than iron 56 has a smaller $B/A$, so every split lowers it too. In both cases @eq:emc-q-binding gives $Q < 0$. A light partner can still join iron with a gain, as in $^{56}\mathrm{Fe} + {}^{4}\mathrm{He} \to {}^{60}\mathrm{Ni}$ with $Q = \qty{6.3}{MeV}$, since the light nucleus climbs.
:::

::: answer chk:emc-masses-lab
1. A single proton has nothing to bind. @eq:emc-binding gives $B = (m(^1\mathrm{H}) - m(^1\mathrm{H}))\,c^2 = 0$.
2. Towards larger $B/A$, that is, towards the top of the curve near iron and nickel: light nuclei by fusion, heavy nuclei by fission.
3. $10^{-6} \times \qty{931.494}{MeV} = \qty{0.93}{keV}$, about \qty{1}{keV}.
:::

## Exercises

::: answer exr:emc-newton-fails
(a) $(0.8c, -0.18c)$, speed $0.82c$. (b) $-0.24\,mc$. (c) $-0.6290\,mc$ for $A$ and $+0.6290\,mc$ for $B$.
:::

::: solution exr:emc-newton-fails
(a) By @eq:emc-ball-b with $\gamma_v = 5/3$, $u_x = 0.8c$ and $u_y = -0.3c/(5/3) = -0.18c$. The speed is $\sqrt{0.64 + 0.0324}\,c = \sqrt{0.6724}\,c = 0.82c$. (b) Ball $A$ changes Newton's momentum along $y$ by $-2 \times 0.3\,mc = -0.6\,mc$, ball $B$ by $+2 \times 0.18\,mc = +0.36\,mc$. The total changes by $-0.24\,mc$. (c) $\gamma_u = 1/\sqrt{0.91} = 1.0483$, so ball $A$ changes $\gamma_u m u_y$ by $-2 \times 1.0483 \times 0.3\,mc = -0.6290\,mc$. Ball $B$ has $\gamma_w = 1/\sqrt{1 - 0.6724} = 1.7471$, which is $(5/3) \times 1.0483$. It changes $\gamma m u_y$ by $+2 \times 1.7471 \times 0.18\,mc = +0.6290\,mc$. The changes cancel.
:::

::: answer exr:emc-middle
(a) $v_m = (c^2/v)\,(1 - \sqrt{1 - v^2/c^2})$: $c/3$ for $v = 0.6c$, and $0.5c$ for $v = 0.8c$. (b) Both have $u/\gamma_m$ along $y$, with opposite signs. (c) It holds in one frame only.
:::

::: solution exr:emc-middle
(a) In a frame that moves at $v_m$ along $x$, ball $A$ moves along $x$ at $-v_m$ and ball $B$ at $(v - v_m)/(1 - v v_m/c^2)$ by @eq:lrt-add-inverse. Set the second equal to $v_m$: $v - v_m = v_m - v v_m^2/c^2$, or $(v/c^2)\,v_m^2 - 2v_m + v = 0$. The root below $c$ is $v_m = (c^2/v)(1 - \sqrt{1 - v^2/c^2})$. For $v = 0.6c$ it is $(c/0.6)(1 - 0.8) = c/3$, and for $v = 0.8c$ it is $(c/0.8)(1 - 0.6) = 0.5c$. (b) The rule across the motion, in the form of @eq:lrt-add-across that goes from $S$ to the new frame, divides $u_y$ by $\gamma_m(1 - u_x v_m/c^2)$. Ball $A$ has $u_x = 0$, so it gets $u/\gamma_m$. Ball $B$ has $u_x = v$ and $u_y = -u/\gamma_v$. By (a), $1 - v v_m/c^2 = \sqrt{1 - v^2/c^2} = 1/\gamma_v$, so it gets $-u/\gamma_m$. After the collision both signs turn over. (c) A law of physics must hold in every inertial frame. In any other frame along $x$, Newton's sum changes in the collision, as @sec:emc-momentum showed for $S$.
:::

::: answer exr:emc-field
(a) \qty{1.7045}{ns}, $u = 0.70711c$. (b) $K = \qty{0.21166}{MeV}$, after \qty{21.2}{cm}. (c) The momentum is $Ft$ in both theories.
:::

::: solution exr:emc-field
(a) The product $pc$ grows by \qty{0.29979}{MeV} each nanosecond, so it reaches \qty{0.511}{MeV} after $0.511/0.29979 = \qty{1.7045}{ns}$. Then $E = \sqrt{2} \times 0.511 = \qty{0.72266}{MeV}$ by @eq:emc-relation, and $u/c = pc/E = 1/\sqrt{2} = 0.70711$ by @eq:emc-velocity. (b) $K = 0.72266 - 0.51100 = \qty{0.21166}{MeV}$. The force does \qty{1}{MeV} of work in each metre, so the electron has gone \qty{0.21166}{m}, or \qty{21.2}{cm}. (c) Both theories write the law as $dp/dt = F$, so both give $p = Ft$. Newton's momentum $mu$ equals $mc$ when $p = mc$, which is the moment of (a).
:::

::: answer exr:emc-k-electron
$K = \qty{0.07905}{MeV}$, \qty{0.6613}{MeV} and \qty{3.1114}{MeV}. Newton gives \qty{0.0639}{MeV}, \qty{0.2070}{MeV} and \qty{0.2504}{MeV}.
:::

::: solution exr:emc-k-electron
By @eq:emc-kinetic, $K = (\gamma_u - 1) \times \qty{0.511}{MeV}$. At $0.5c$, $\gamma_u = 1.1547$ and $K = 0.1547 \times 0.511 = \qty{0.07905}{MeV}$, against $\tfrac{1}{2} \times 0.25 \times 0.511 = \qty{0.0639}{MeV}$. At $0.9c$, $\gamma_u = 2.2942$ and $K = 1.2942 \times 0.511 = \qty{0.6613}{MeV}$, against $0.405 \times 0.511 = \qty{0.2070}{MeV}$. At $0.99c$, $\gamma_u = 7.0888$ and $K = 6.0888 \times 0.511 = \qty{3.1114}{MeV}$, against $0.49005 \times 0.511 = \qty{0.2504}{MeV}$. Newton's value can never pass $0.5 \times 0.511 = \qty{0.2555}{MeV}$ below $c$.
:::

::: answer exr:emc-speed-from-k
(a) $0.87503c$; Newton gives $1.4600c$. (b) $0.30184c$; Newton gives $0.31281c$.
:::

::: solution exr:emc-speed-from-k
(a) $\gamma_u = 1 + 1000/938.272 = 2.0658$, so $u/c = \sqrt{1 - 1/2.0658^2} = 0.87503$. Newton gives $u/c = \sqrt{2 \times 1000/938.272} = 1.4600$, faster than light. (b) $\gamma_u = 1 + 0.025/0.511 = 1.04892$, so $u/c = \sqrt{1 - 1/1.04892^2} = 0.30184$. Newton gives $\sqrt{2 \times 0.025/0.511} = 0.31281$, which is 3.6% too fast. Designers of picture tubes had to use the speed of relativity.
:::

::: answer exr:emc-one-percent
(a) $0.1155c$. (b) $0.1148c$. (c) About \qty{34400}{km/s}.
:::

::: solution exr:emc-one-percent
(a) By @eq:emc-k-series the ratio of $K$ to $\tfrac{1}{2}mu^2$ is about $1 + \tfrac{3}{4}\beta_u^2$. Setting $\tfrac{3}{4}\beta_u^2 = 0.01$ gives $\beta_u = \sqrt{0.04/3} = 0.1155$. (b) At $\beta_u = 0.1148$, $\gamma_u - 1 = 0.0066554$ and $\tfrac{1}{2}\beta_u^2 = 0.0065895$, with the ratio 1.0100. At $\beta_u = 0.1155$ the ratio is 1.0101, a little too high. So $\beta_u = 0.1148$. The estimate is a little high, since the next term of the series adds to the ratio. (c) $0.1148 \times \qty{299792}{km/s} = \qty{34416}{km/s}$.
:::

::: answer exr:emc-kettle
\qty{5.59e-12}{kg}, which is $3.7 \times 10^{-12}$ of its mass.
:::

::: solution exr:emc-kettle
The heat is $1.5 \times 4186 \times 80 = \qty{502320}{J}$. Divided by $c^2 = \qty{8.988e16}{m^2/s^2}$, it is \qty{5.59e-12}{kg}, a few nanograms. As a part of \qty{1.5}{kg}, this is $3.7 \times 10^{-12}$.
:::

::: answer exr:emc-stick-rest
(a) $M = \sqrt{4.5}\,m = 2.1213\,m$, at $c/3$. (b) $0.25\,mc^2$ before and $0.1287\,mc^2$ after. (c) The loss is $0.1213\,mc^2$.
:::

::: hint exr:emc-stick-rest
The total energy and momentum before are $(\gamma_u + 1)\,mc^2$ and $\gamma_u m u$. Apply @eq:emc-relation to the new lump with these values, and @eq:emc-velocity for its speed.
:::

::: solution exr:emc-stick-rest
(a) At $0.6c$, $\gamma_u = 1.25$. The energy before is $E = (1.25 + 1)\,mc^2 = 2.25\,mc^2$, and the momentum is $pc = 1.25 \times 0.6\,mc^2 = 0.75\,mc^2$. Both are conserved. For the new lump, @eq:emc-relation gives $(Mc^2)^2 = (2.25^2 - 0.75^2)(mc^2)^2 = (5.0625 - 0.5625)(mc^2)^2 = 4.5\,(mc^2)^2$, so $M = \sqrt{4.5}\,m = 2.1213\,m$. Its speed is $pc^2/E = (0.75/2.25)\,c = c/3$. (b) Before, $K = (1.25 - 1)\,mc^2 = 0.25\,mc^2$. After, $K = E - Mc^2 = (2.25 - 2.1213)\,mc^2 = 0.1287\,mc^2$. (c) The loss is $(0.25 - 0.1287)\,mc^2 = 0.1213\,mc^2$, and $(M - 2m)c^2 = 0.1213\,mc^2$. The energy $E$ is $K + 2mc^2$ before and $K + Mc^2$ after. Since $E$ is conserved, the kinetic energy that disappears reappears as mass.
:::

::: answer exr:emc-muon
$E = \qty{226.19}{MeV}$, $K = \qty{120.53}{MeV}$, $u = 0.88421c$, $\gamma_u = 2.1408$.
:::

::: solution exr:emc-muon
By @eq:emc-relation, $E = \sqrt{200^2 + 105.658^2} = \sqrt{40000 + 11163.61} = \sqrt{51163.61} = \qty{226.19}{MeV}$. The kinetic energy is $226.19 - 105.658 = \qty{120.53}{MeV}$. By @eq:emc-velocity, $u/c = 200/226.19 = 0.88421$. The Lorentz factor is $226.19/105.658 = 2.1408$.
:::

::: answer exr:emc-lhc-lap
(a) 7247.4. (b) \qty{0.2538}{mm}. (c) 11 245 turns, and $11245 \times \qty{0.2538}{mm} = \qty{2.854}{m}$.
:::

::: solution exr:emc-lhc-lap
(a) $\gamma_u = E/mc^2 = 6800/0.938272 = 7247.4$. (b) By @eq:emc-gap, $1 - \beta_u = \tfrac{1}{2}(0.938272/6800)^2 = 9.519 \times 10^{-9}$. While the proton goes once round, the flash goes $\qty{26659}{m}/\beta_u$, which is longer by $26659 \times 9.519 \times 10^{-9} = \qty{2.538e-4}{m}$, or \qty{0.2538}{mm}. (c) The proton makes $\qty{299792458}{m/s}/\qty{26659}{m} = 11245$ turns each second. The flash gains $11245 \times \qty{0.2538}{mm} = \qty{2.854}{m}$, which is $c\,(1 - \beta_u)$ as in @sec:emc-relation.
:::

::: answer exr:emc-sn1987a
(a) \qty{0.0265}{s}. (b) About \qty{26}{eV}/$c^2$. (c) Its rest energy is below about 30 eV.
:::

::: hint exr:emc-sn1987a
Use @eq:emc-gap, $1 - \beta_u \approx \tfrac{1}{2}(mc^2/E)^2$. Light takes $t = 168000 \times \qty{3.156e7}{s} = \qty{5.30e12}{s}$.
:::

::: solution exr:emc-sn1987a
(a) With $mc^2 = \qty{1e-6}{MeV}$ and $E = \qty{10}{MeV}$, $1 - \beta_u = \tfrac{1}{2}(10^{-7})^2 = 5 \times 10^{-15}$. The delay is $\qty{5.30e12}{s} \times 5 \times 10^{-15} = \qty{0.0265}{s}$. (b) The neutrino of energy $E$ is late by $t\,(mc^2)^2/(2E^2)$. With $E$ in MeV, the two delays differ by $\tfrac{1}{2}\,t\,(mc^2)^2\,(1/100 - 1/400) = \tfrac{1}{2}\,t\,(mc^2)^2 \times 0.0075$. Setting this to \qty{13}{s} gives $(mc^2)^2 = 2 \times 13/(5.30 \times 10^{12} \times 0.0075) = 6.54 \times 10^{-10}$, so $mc^2 = \qty{2.56e-5}{MeV}$, about \qty{26}{eV}. (c) The burst itself lasts a few seconds, so the spread of 13 s is not all due to the mass. A mass much above 30 eV would spread the arrivals over more than 13 s, with the slow neutrinos last, and this was not seen. Today, measurements of the decay of tritium put the mass below one electronvolt [@aker2022].
:::

::: answer exr:emc-proton-race
$u = 0.17670c$ and $t = \qty{1.586e-7}{s}$, more than five times the \qty{2.803e-8}{s} of the electron. Newton gives $0.17881c$, 1.2 percent faster.
:::

::: solution exr:emc-proton-race
By @eq:emc-beta-k, $u/c = \sqrt{15 \times (15 + 2 \times 938.272)}/(15 + 938.272) = \sqrt{28373.16}/953.272 = 168.443/953.272 = 0.17670$. The time is $\qty{8.4}{m}/(0.17670 \times \qty{2.99792e8}{m/s}) = \qty{1.586e-7}{s}$. The electron of \qty{15}{MeV} moves at $0.99946c$ and takes \qty{2.803e-8}{s}. Newton gives the proton $u/c = \sqrt{2 \times 15/938.272} = 0.17881$, which is 1.2 percent above $0.17670$. A proton of \qty{15}{MeV} is slow: its kinetic energy is $1.6$ percent of its rest energy.
:::

::: answer exr:emc-weigh-electron
(a) $u/c = 0.86747$, $\gamma_u = 2.0101$, $mc^2 = \qty{0.495}{MeV}$. (b) \qty{0.877}{MeV}; \qty{0.735}{MeV} and \qty{1.007}{MeV}. (c) Near $c$, a tiny change of the time changes $\gamma_u$ a lot.
:::

::: solution exr:emc-weigh-electron
(a) $u/c = \qty{8.4}{m}/(\qty{2.99792e8}{m/s} \times \qty{3.23e-8}{s}) = 8.4/9.6833 = 0.86747$. Then $1 - \beta_u^2 = 0.24749$ and $\gamma_u = 2.0101$, so $mc^2 = 0.5/1.0101 = \qty{0.495}{MeV}$, three percent below \qty{0.511}{MeV}. (b) At \qty{4.5}{MeV}, $u/c = 0.98660$ and $\gamma_u = 6.1286$, so $mc^2 = 4.5/5.1286 = \qty{0.877}{MeV}$. With $t = \qty{2.83e-8}{s}$, $\gamma_u = 7.1187$ and $mc^2 = \qty{0.735}{MeV}$. With $t = \qty{2.85e-8}{s}$, $\gamma_u = 5.4682$ and $mc^2 = \qty{1.007}{MeV}$. (c) Near $c$ the factor $1 - \beta_u^2$ is a small difference of two numbers close to 1. A change of 0.35 percent in the time changes it by about a quarter, and $mc^2$ follows. At \qty{15}{MeV} the measured speed, $1.0007c$, gives no $\gamma_u$ at all. The slow runs weigh the electron, and the fast ones test the limit.
:::

::: answer exr:emc-field-track
(a) \qty{15}{m}. (b) \qty{51.71}{ns}. (c) $0.9676c$.
:::

::: solution exr:emc-field-track
(a) The field raises the energy by \qty{1}{MeV} for each metre, so the electron needs \qty{15}{m}. (b) At \qty{15}{MeV}, $E = \qty{15.511}{MeV}$ and $pc = \sqrt{15.511^2 - 0.511^2} = \qty{15.5026}{MeV}$. The product $pc$ grows by \qty{0.29979}{MeV} each nanosecond, so the time is $15.5026/0.29979 = \qty{51.71}{ns}$. (c) The mean speed is $\qty{15}{m}/\qty{51.71}{ns} = \qty{0.29007}{m/ns}$, which is $0.9676c$. The electron spends most of the way near $c$.
:::

::: answer exr:emc-dd
$Q = \qty{3.269}{MeV}$ for helium 3 and a neutron, and $Q = \qty{4.033}{MeV}$ for hydrogen 3 and hydrogen 1. The neutron takes \qty{2.450}{MeV}, and the helium 3 \qty{0.819}{MeV}.
:::

::: solution exr:emc-dd
Each way has two protons on both sides, so the electrons cancel. Before, the mass is $2 \times 2.014101778 = \qty{4.028203556}{u}$. In the first way the products have $3.016029322 + 1.008664916 = \qty{4.024694238}{u}$, so $Q = 0.003509318 \times 931.494 = \qty{3.269}{MeV}$. In the second they have $3.016049281 + 1.007825032 = \qty{4.023874313}{u}$, so $Q = 0.004329243 \times 931.494 = \qty{4.033}{MeV}$. As in @ex:emc-dt, the products of the first share $Q$ in the inverse ratio of their masses. The neutron gets $3.269 \times 3.0160/4.0247 = \qty{2.450}{MeV}$, and the helium 3 the other \qty{0.819}{MeV}.
:::

::: answer exr:emc-deuteron-split
(a) $B = \qty{2.22457}{MeV}$. (c) $E_\gamma = \qty{2.22589}{MeV}$, \qty{1.32}{keV} more than $B$. The extra energy becomes the kinetic energy of the proton and the neutron.
:::

::: hint exr:emc-deuteron-split
At the least energy the proton and the neutron move off together, at rest relative to each other. Use the invariant $E^2 - (pc)^2$ of the whole system, before and after.
:::

::: solution exr:emc-deuteron-split
(a) The atom of hydrogen 1 and the neutron have $1.007825032 + 1.008664916 = \qty{2.016489948}{u}$. The atom of hydrogen 2 has $\qty{2.014101778}{u}$, so the defect is $\qty{0.002388170}{u}$ and $B = 0.002388170 \times 931.494 = \qty{2.22457}{MeV}$. (b) Before the split the gamma ray has the energy $E_\gamma$ and the momentum $E_\gamma/c$, and the deuteron at rest has the energy $Mc^2$. The total has $E = E_\gamma + Mc^2$ and $pc = E_\gamma$. After the split at the least energy, the proton and the neutron move together, so the invariant of the system is $(M_\mathrm{f}c^2)^2$. The invariant is the same before and after:

$$
(E_\gamma + Mc^2)^2 - E_\gamma^2 = (M_\mathrm{f}c^2)^2 .
$$

The terms $E_\gamma^2$ cancel, and $2E_\gamma Mc^2 = (M_\mathrm{f}^2 - M^2)\,c^4$, which gives the formula. (c) Write $M_\mathrm{f}^2 - M^2 = (M_\mathrm{f} - M)(M_\mathrm{f} + M)$, with $(M_\mathrm{f} - M)\,c^2 = B$ and $M_\mathrm{f} + M = 2M + B/c^2$. Then $E_\gamma = B\,(2Mc^2 + B)/(2Mc^2) = B + B^2/(2Mc^2)$. With $Mc^2 = 2.014101778 \times 931.494 = \qty{1876.12}{MeV}$, the extra term is $2.22457^2/(2 \times 1876.12) = \qty{0.00132}{MeV}$, and $E_\gamma = \qty{2.22589}{MeV}$. The gamma ray brings momentum, and the pair must carry it away. Their motion takes the extra \qty{1.32}{keV} as kinetic energy.
:::

::: answer exr:emc-sun-life
(a) $\qty{2.33e17}{s}$, about 7 billion years in all. (b) $\qty{9.92e26}{kg}$, five parts in ten thousand.
:::

::: solution exr:emc-sun-life
(a) The hydrogen that can burn is $0.1 \times 0.7 \times \qty{1.99e30}{kg} = \qty{1.393e29}{kg}$. At $\qty{5.98e11}{kg}$ each second it lasts $\qty{1.393e29}{kg}/\qty{5.98e11}{kg/s} = \qty{2.33e17}{s}$. A year has $\qty{3.156e7}{s}$, so this is $7.4 \times 10^{9}$ years. About 4.57 billion years of it are already over. Detailed models of the Sun give about 10 billion years, since in the end more than a tenth of the hydrogen burns. (b) The hydrogen loses $7.12 \times 10^{-3}$ of its mass when it burns. The Sun then loses $\qty{1.393e29}{kg} \times 7.12 \times 10^{-3} = \qty{9.92e26}{kg}$, which is $4.98 \times 10^{-4}$ of its mass.
:::
