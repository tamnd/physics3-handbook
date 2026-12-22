---
title: Solutions
---

## Check yourself

::: answer chk:oom-ready
1. $4 \times 5 = 20$ and $10^{3} \times 10^{-7} = 10^{-4}$, so the product is $20 \times 10^{-4} = 2 \times 10^{-3}$.
2. $\log_{10} 1000 = 3$ and $\log_{10} 0.01 = -2$.
3. $\log_{10} 20 = \log_{10} 2 + 1 = 1.301$ and $\log_{10} 5 = 1 - \log_{10} 2 = 0.699$.
:::

::: answer chk:oom-powers-of-ten
1. $10^{4}$, since 2.9 is less than 3.16; $10^{5}$, since 3.3 is more than 3.16; and $0.007 = 7 \times 10^{-3}$ has the order $10^{-2}$.
2. $4.50 \times 10^{-7}$ m, $1.3 \times 10^{10}$ W and $2.5 \times 10^{-12}$ s.
3. $40 \times 10^{4} = 4 \times 10^{5}$, and $\sqrt{9 \times 10^{-7}} = \sqrt{90 \times 10^{-8}} = 9.49 \times 10^{-4}$.
:::

::: answer chk:oom-log-scales
1. Twice the intensity adds $10 \log_{10} 2 = 3$ dB, so the two make 83 dB.
2. $\log_{10} 300 = 2.477$ of the 5 decades, so $2.477/5 \times 10$ cm $= 4.95$ cm.
3. The area is $\pi r^{2}$, a power law with the exponent 2, so the slope is 2.
:::

::: answer chk:oom-ladders
1. $\log_{10}(4.35 \times 10^{17}/4.6 \times 10^{-25}) = 42.0$, so 42 orders of magnitude.
2. The time is $1.496 \times 10^{11}/(3.00 \times 10^{8}) = 499$ s, a little more than 8 minutes. Its order of magnitude is $10^{3}$ s, since 4.99 is more than 3.16, between a heartbeat and a day.
3. $70/(1.73 \times 10^{-7}) = 4.0 \times 10^{8}$ grains.
:::

::: answer chk:oom-natural-scales
1. $a_0$ is proportional to $1/m_\mathrm{e}$, so it becomes half as large.
2. The units are J s times m/s divided by m³/(kg s²). With J = kg m²/s², that is kg m² s⁻¹ times m s⁻¹ times kg s² m⁻³, which is kg².
3. $1.7 \times 10^{-15}/(1.6 \times 10^{-35})$ is about $10^{20}$.
:::

## Exercises

::: answer exr:oom-prefixes
(a) 4.7 µm. (b) 32 GW. (c) 5.97 Rg. (d) 160 zC.
:::

::: solution exr:oom-prefixes
(a) $4.7 \times 10^{-6}$ m with micro, $10^{-6}$, is 4.7 µm. (b) $3.2 \times 10^{10}$ W is $32 \times 10^{9}$ W, which is 32 GW with giga. (c) $5.97 \times 10^{24}$ kg is $5.97 \times 10^{27}$ g, and ronna is $10^{27}$, so the mass is 5.97 Rg. (d) $1.6 \times 10^{-19}$ C is $160 \times 10^{-21}$ C, which is 160 zC with zepto.
:::

::: answer exr:oom-order-rule
With the rule of $\sqrt{10}$: $10^{3}$, $10^{4}$, $10^{-3}$ and $10^{-11}$. With the exponent: $10^{3}$, $10^{3}$, $10^{-4}$ and $10^{-12}$. The rules differ for the last three, off by factors of 3.5, 9.9 and 7.8.
:::

::: solution exr:oom-order-rule
For $2.5 \times 10^{3}$ the coefficient is less than 3.16, so both rules give $10^{3}$. For $3.5 \times 10^{3}$, $9.9 \times 10^{-4}$ and $7.8 \times 10^{-12}$ the coefficient is more than 3.16, so the rule of $\sqrt{10}$ moves up one power of ten, and the exponent rule does not. The exponent rule is then off by the coefficient: 3.5, 9.9 and 7.8. The rule of $\sqrt{10}$ is off by at most $\sqrt{10} = 3.16$, and here by $10/3.5 = 2.9$, $10/9.9 = 1.01$ and $10/7.8 = 1.28$.
:::

::: answer exr:oom-atoms-body
(a) About $7 \times 10^{27}$ atoms, the order $10^{28}$. (b) Smaller. (c) About $1.3 \times 10^{9}$ grains.
:::

::: solution exr:oom-atoms-body
(a) The body holds $70/0.018 = 3.89 \times 10^{3}$ mol of water, so it has $3 \times 3.89 \times 10^{3} \times 6.02 \times 10^{23} = 7.0 \times 10^{27}$ atoms. The coefficient 7.0 is more than 3.16, so the order of magnitude is $10^{28}$. (b) Heavier atoms put fewer atoms in the same mass, so the true number is a little smaller. The body is mostly water, so the change is small. (c) A grain has $5.2 \times 10^{18}$ atoms, so the body has as many atoms as $7.0 \times 10^{27}/(5.2 \times 10^{18}) = 1.3 \times 10^{9}$ grains, about 230 kg of sand.
:::

::: answer exr:oom-kepler-loglog
(a) Mars: $2.28 \times 10^{8}$ km and 687 days. Neptune: $4.5 \times 10^{9}$ km and $6.0 \times 10^{4}$ days. (b) 1.50. (c) It agrees.
:::

::: solution exr:oom-kepler-loglog
(a) From `nasa-planets`, Mars has $a = 2.28 \times 10^{8}$ km and the period 687 days, and Neptune $a = 4.515 \times 10^{9}$ km and 59 800 days. A reading from the plot is good to about 10 %. (b) The slope is
$$ \frac{\log_{10}(59\,800/687)}{\log_{10}(4.515 \times 10^{9}/2.28 \times 10^{8})} = \frac{1.940}{1.297} = 1.496 . $$
(c) The slope is 3/2 within 0.3 %. All eight planets lie on one line, so the period goes as $a^{3/2}$. Chapter 4 finds the exponent from the units of $G M$.
:::

::: answer exr:oom-decibel
(a) 80 dB. (b) A factor of 31.6. (c) $10^{3}$ W/m².
:::

::: solution exr:oom-decibel
(a) Ten machines have ten times the intensity, which adds $10 \log_{10} 10 = 10$ dB. (b) The difference of 15 dB is a factor of $10^{15/10} = 10^{1.5} = 31.6$ in intensity. (c) By @eq:oom-decibel, $I = I_0 \times 10^{L/10} = 10^{-12} \times 10^{15} = 10^{3}$ W/m².
:::

::: answer exr:oom-loglog-slopes
(a) A: 2, B: $-1/2$, C: 3. (b) $y = 2 x^{2}$, $y = 100 x^{-1/2}$ and $y = 0.1 x^{3}$. (c) C.
:::

::: solution exr:oom-loglog-slopes
(a) Read two points of each line and divide the change of $\log_{10} y$ by the change of $\log_{10} x$. Line A goes from 2 at $x = 1$ to $2 \times 10^{4}$ at $x = 100$: 4 decades over 2, a slope of 2. Line B goes from 100 to 10: $-1$ decade over 2, a slope of $-1/2$. Line C goes from 0.1 to $10^{5}$: 6 decades over 2, a slope of 3. (b) At $x = 1$ the power $x^{p}$ is 1, so $y = A$ there. (c) The volume of a cube goes as the cube of its side, so line C, with the slope 3.
:::

::: answer exr:oom-slide-rule
(a) 7.0. (b) The lengths add, and the logarithms of a product add. (c) Put the 4 of C over the 8 of D, and read 2 on D under the 1 of C. (d) $2 \times 3.5 = 7$, and the powers of ten give $7 \times 10^{3}$.
:::

::: solution exr:oom-slide-rule
(a) The scale D shows $2 \times 3.5 = 7.0$. (b) The distance of a number $x$ from the 1 of each scale is proportional to $\log_{10} x$. Setting the 1 of C at the 2 of D adds the length $\log_{10} 2$. Under the 3.5 of C the total length is $\log_{10} 2 + \log_{10} 3.5 = \log_{10} 7$, so D shows 7. (c) Division subtracts lengths: the distance from the 4 of C back to the 1 of C is $\log_{10} 4$, so the 1 of C stands over $\log_{10} 8 - \log_{10} 4 = \log_{10} 2$ on D. (d) Write $20 \times 350 = (2 \times 10^{1}) \times (3.5 \times 10^{2})$. The rule gives the coefficient 7, and the exponents add to 3, so the product is 7000.
:::

::: answer exr:oom-light-times
(a) 1.28 s. (b) 499 s. (c) $1.5 \times 10^{4}$ s, about 4.2 hours. (d) $1.1 \times 10^{5}$ years.
:::

::: solution exr:oom-light-times
Each time is the distance divided by $c = \qty{3.00e8}{m/s}$. (a) $3.84 \times 10^{8}/(3.00 \times 10^{8}) = 1.28$ s, a heartbeat on the ladder. (b) 499 s, between a heartbeat and a day. (c) $1.50 \times 10^{4}$ s, a fraction of a day. (d) $3.3 \times 10^{12}$ s, which is $3.3 \times 10^{12}/(3.16 \times 10^{7}) = 1.1 \times 10^{5}$ years, more than a thousand human lives.
:::

::: answer exr:oom-planck-energy
(a) $2.18 \times 10^{-6}$ J. (b) About 15 orders of magnitude. (c) About $2.4 \times 10^{19}$ m around, 2600 light years.
:::

::: solution exr:oom-planck-energy
(a) $13.6 \times 10^{12} \times 1.602 \times 10^{-19} = 2.18 \times 10^{-6}$ J. (b) The ratio is $1.956 \times 10^{9}/(2.18 \times 10^{-6}) = 9.0 \times 10^{14}$, and $\log_{10}$ of it is 14.95, so about 15 orders of magnitude. (c) A ring $9.0 \times 10^{14}$ times larger is $27\ \mathrm{km} \times 9.0 \times 10^{14} = 2.4 \times 10^{19}$ m around. Light takes 2600 years to go around it. No collider will reach the Planck energy, and that is why the Planck scale has no tested theory.
:::

::: answer exr:oom-gravity-electric
(a) $4.4 \times 10^{-40}$. (b) About 39 orders of magnitude. (c) Matter in bulk has no net charge, and gravity always adds.
:::

::: solution exr:oom-gravity-electric
(a) The ratio is
$$ \frac{F_\mathrm{g}}{F_\mathrm{e}} = \frac{4\pi\varepsilon_0 G m_\mathrm{e} m_\mathrm{p}}{e^{2}} = 4.41 \times 10^{-40} . $$
Both forces go as $1/r^{2}$, so $r$ cancels. (b) $\log_{10}(4.41 \times 10^{-40}) = -39.4$, so the electric force is about 39 orders of magnitude stronger. (c) A planet has almost the same number of positive and negative charges, so the electric forces of its parts cancel. Gravity has only one sign: each kilogram attracts each other kilogram. For a large body the sum of the masses wins.
:::

::: answer exr:oom-leaf-spots
(a) Each gap is a pinhole, and the spot is an image of the Sun. (b) 6.45 m. (c) The Sun is $60.4^{\circ}$ high, and the gap is 5.61 m above the ground.
:::

::: solution exr:oom-leaf-spots
(a) A gap that is small compared with its distance to the ground acts as a pinhole. The spot is an image of the round Sun, not of the gap. The ground is tilted to the rays, so the round image is stretched in one direction into an ellipse. (b) The short axis is not stretched, so by @eq:oom-pinhole the distance along the ray is $0.060/0.00930 = 6.45$ m. (c) The sine of the height of the Sun is $6.0/6.9 = 0.870$, so the height is $60.4^{\circ}$. The gap is $6.45 \times 0.870 = 5.61$ m above the ground.
:::

::: answer exr:oom-sort-program
The lengths of @sec:oom-ladders fall in eight groups. The four small groups are $10^{-15}$ m (the proton), $10^{-10}$ m (the atom), $10^{-5}$ m (the cell) and $10^{0}$ m (the person). The four large groups are $10^{7}$ m (the Earth), $10^{11}$ m (the distance to the Sun), $10^{21}$ m (the Milky Way) and $10^{27}$ m (the universe).
:::

::: hint exr:oom-sort-program
Split each entry at the space. Keep a table of the prefixes and their powers of ten. Take the first letter of the unit as a prefix only when the rest is a known unit: `m` is the metre, but `mm` is the millimetre. Find the order with `round(math.log10(x))`, which puts the boundary at $\sqrt{10}$.
:::

::: solution exr:oom-sort-program
In Python, a dictionary maps each symbol of a prefix to its power of ten, and a set holds the base units. For each entry, the value is the number times $10^{k}$ of the prefix. The order of magnitude is the integer nearest to $\log_{10}$ of the value, and `round` gives it. Sort the entries by the value, and print a heading at each new order. The Earth, $1.3 \times 10^{7}$ m, falls in the group of $10^{7}$, since 1.3 is less than 3.16. The distance to the Sun, $1.5 \times 10^{11}$ m, falls in $10^{11}$.
:::
