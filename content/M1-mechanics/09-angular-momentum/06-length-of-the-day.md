---
title: The length of the day
---

For centuries people set their clocks by the turn of the Earth. Today the clocks are better, and they show that the Earth does not turn evenly. Radio telescopes and satellites measure its turn against distant quasars. The International Earth Rotation and Reference Systems Service (IERS) publishes the result for each day since 1962 [@iers-eop20c04]. The **length of the day** is the time of one turn of the Earth relative to the Sun. It is $\qty{86400}{s}$ plus a few milliseconds, and the excess changes from week to week and from decade to decade. @fig:lod-record shows the record. This section explains its changes with the [[conservation-of-angular-momentum]] of the Earth, its air and the Moon.

::: figure fig:lod-record {fig=m1-09-lod-record width=1}
The length of the day (LOD) less $\qty{86400}{s}$, from 1962 to 2026, from the IERS series EOP 20 C04 [@iers-eop20c04]. The thin grey line shows every fifth daily value. The thick line is the mean over 12 months: it peaks at $\qty{3.1}{ms}$ in 1972 and falls to $\qty{-0.3}{ms}$ in 2022. The dashed line is the best straight line through all the days. It falls by $\qty{4.2}{ms}$ per century.
:::

## The air and the solid Earth

The solid Earth, the oceans and the air form one system. Over a year the Sun and the Moon give it almost no torque about the axis. So its total [[angular-momentum]] about the axis stays the same. The air has angular momentum of its own when it moves relative to the ground. A wind that blows to the east goes round the axis faster than the ground under it. When these winds become stronger, the air takes angular momentum from the solid Earth. It does so through the friction on the ground and the pressure on the sides of mountains. Then the solid Earth turns more slowly, and the day becomes longer.

The solid Earth has the [[spin-angular-momentum]] $L_\mathrm{E} = I_\mathrm{E}\omega = 2\pi I_\mathrm{E}/T$. If $I_\mathrm{E}$ stays the same, a small change of $L_\mathrm{E}$ gives $\Delta L_\mathrm{E}/L_\mathrm{E} = -\Delta T/T$. The air gains what the solid Earth loses, $\Delta L_\mathrm{atm} = -\Delta L_\mathrm{E}$, so
$$ \frac{\Delta T}{T} = \frac{\Delta L_\mathrm{atm}}{L_\mathrm{E}} . $$ {#eq:lod-atmosphere}

::: example ex:wind-lod (Stronger winds and a longer day)
The mean air pressure at the ground is close to one standard atmosphere, $p_\mathrm{atm} = \const[2]{atm}$. The [mean wind]{.idx key="wind!and the length of the day"} to the east becomes faster by $\Delta u = \qty{1.0}{m/s}$ everywhere. Find the angular momentum that the air gains and the change of the length of the day. Use $L_\mathrm{E} = \qty{5.86e33}{kg m^2/s}$ from @ex:earth-spin-l, $R_\mathrm{E} = \const{R_E_mean}$ and $g = \const[3]{g_n}$.

*Estimate.* The air of $\qty{5e18}{kg}$ moves $\qty{1}{m/s}$ faster at about $\qty{5e6}{m}$ from the axis, so the air gains about $\qty{2.5e25}{kg m^2/s}$, a fraction of about $4\times10^{-9}$ of $L_\mathrm{E}$.

*Solution.* The weight of the air is the pressure times the area of the ground, so its mass is
$$ M = \frac{4\pi R_\mathrm{E}^2\,p_\mathrm{atm}}{g} = \frac{4\pi\times(\const{R_E_mean})^2\times\const[2]{atm}}{\const[3]{g_n}} = \qty{5.27e18}{kg} . $$
On a sphere the mean distance from the axis of a thin uniform layer is $\pi R_\mathrm{E}/4$. So
$$ \Delta L_\mathrm{atm} = M\,\Delta u\,\frac{\pi R_\mathrm{E}}{4} = \qty{5.27e18}{kg}\times\qty{1.0}{m/s}\times\frac{\pi\times\const{R_E_mean}}{4} = \qty{2.64e25}{kg m^2/s} . $$
@eq:lod-atmosphere with $T = \qty{86164}{s}$ gives
$$ \Delta T = T\,\frac{\Delta L_\mathrm{atm}}{L_\mathrm{E}} = \qty{86164}{s}\times\frac{\qty{2.64e25}{kg m^2/s}}{\qty{5.86e33}{kg m^2/s}} = \qty{3.9e-4}{s} . $$

*Check.* The day becomes longer by $\qty{0.39}{ms}$, about a third of the change from July to April in @fig:lod-seasonal. A change of the mean wind of about $\qty{3}{m/s}$ in the course of a year is enough for the whole change.
:::

@fig:lod-seasonal shows the mean year of the record. The day is longest in early April and shortest in late July, with a second, smaller peak in November. From July to April the day becomes longer by $\qty{1.17}{ms}$, so by @eq:lod-atmosphere the air gains about $\qty{8e25}{kg m^2/s}$. Most of this comes from the winds. A smaller part comes from the tides that the Sun raises in the solid Earth, which change its shape and so $I_\mathrm{E}$. The tide model of the IERS gives them a range of about $\qty{0.35}{ms}$ in the mean year, mostly from the tide of half a year [@petit2010]. These tides peak at the equinoxes, not on the dates of the wave, so they give only about $\qty{0.23}{ms}$ of the change from late July to early April, a fifth of $\qty{1.17}{ms}$. So the winds give about four fifths of the wave. Also, the liquid core does not follow these fast changes. Only the mantle and the crust, with about nine tenths of $I_\mathrm{E}$ [@gross2015], give angular momentum to the air, so the true exchange is about one tenth smaller. The winds also change from year to year. In a strong [El Niño]{.idx} the winds to the east over the Pacific become stronger. The day then becomes longer by a few tenths of a millisecond for some months, as in 1983 and 2016 in @fig:lod-record.

::: figure fig:lod-seasonal {fig=m1-09-lod-seasonal width=1}
The mean year of the length of the day, from 2000 to 2025 [@iers-eop20c04]. Each dot is the mean of one month less the mean of the 12 months around it. The curve is the fit of a wave of one year and a wave of half a year: it peaks at $\qty{0.46}{ms}$ in early April and falls to $\qty{-0.71}{ms}$ in late July. The scale on the right gives the angular momentum that the air must gain, from @eq:lod-atmosphere.
:::

## The tides slow the Earth

The Moon raises two bulges of water on the Earth, one toward the Moon and one away from it. The Earth turns once a day, much faster than the Moon goes round it. So friction carries the bulges ahead of the line to the Moon, as @fig:tidal-braking shows. The Moon pulls on the near bulge more than on the far one, so its torque on the Earth acts against the spin. But for the Earth and the Moon together this torque is internal. What the spin loses in angular momentum goes to the orbit of the Moon, and the Moon moves away. Laser pulses reflected from mirrors on the Moon show that it moves away by $\qty{38.30}{mm}$ per year [@williams2016].

::: figure fig:tidal-braking {fig=m1-09-tidal-braking width=1}
Tidal braking, seen from above the North Pole and not to scale. The spin of the Earth carries the bulges of the oceans ahead of the line to the Moon by the angle $\delta$. The pull of the Moon on the near bulge is the stronger one, so the net torque on the Earth acts against its spin. The near bulge pulls the Moon a little forward along its orbit, so the Moon gains angular momentum and moves away by $\qty{3.8}{cm}$ per year.
:::

Without the other causes, [tidal friction]{.idx} would make the day longer by about $\qty{2.3}{ms}$ per century [@stephenson2016]. Old [eclipses]{.idx key="eclipse"} test this number. If the day becomes longer at a steady rate, the error of a clock that assumes a constant day grows with the square of the time. At $\qty{2}{ms}$ per century, the error after $\qty{2000}{yr}$ is about $\qty{4}{h}$. An eclipse of the Sun is seen only along a narrow path, so the place where people saw it tells how far the Earth had turned. Records from 720 BC to AD 2015 give a mean rate of only $\qty{1.8}{ms}$ per century [@stephenson2016]. Geophysicists explain most of the difference, about $\qty{-0.5}{ms}$ per century, by the rise of the ground since the ice sheets of the last [ice age]{.idx} melted. This moves mass toward the axis, makes $I_\mathrm{E}$ smaller, and makes the Earth turn faster. The record of @fig:lod-record falls instead of rising, because it is too short: @lab:length-of-day shows why.
