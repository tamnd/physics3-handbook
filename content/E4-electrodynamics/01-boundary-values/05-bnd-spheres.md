---
title: A sphere in a uniform field
---

F4 put a metal ball in a uniform field and found its potential with one Legendre term (@sec:lgd-spheres). This section takes that answer as known and asks what it tells us. The ball has a dipole moment, and so a polarizability, which makes a ball a model of an atom. Half of the ball, standing on a grounded plane, is a bump that triples the field. A charge on the ball moves the line where its surface charge changes sign. The Earth, with the conducting air high above it, is a charged sphere in fair weather.

## The ball in one paragraph

A ball of radius $a$, insulated and neutral, sits in a field $E_0$ along $z$. Outside it the potential is
$$ V = -E_0\left(r - \frac{a^3}{r^2}\right)\cos\theta $$
(@eq:lgd-ball). The field at the surface is $3E_0\cos\theta$, and the charge on the surface is $\sigma = 3\varepsilon_0E_0\cos\theta$ (@eq:lgd-ball-sigma). Where the field meets the ball head on, at the poles, it is $3E_0$. On the equator it is zero. F4 found this by choosing the one Legendre term that the far field allows. Uniqueness says the choice was safe: the potential vanishes on the ball, becomes $-E_0z$ far away, and gives the ball no net charge, so by @thm:bnd-second it is the only answer. For a ball of \qty{5}{cm} in a field of \qty{100}{V/m}, the lower half carries \qty{20.9}{pC} (@ex:lgd-ball).

## A ball as a dipole: the polarizability

The second term of the potential is the field of a dipole at the centre, with the moment
$$ p = 4\pi\varepsilon_0a^3E_0 = \alpha E_0 , \qquad \alpha = 4\pi\varepsilon_0a^3 = 3\varepsilon_0\,\frac{4\pi a^3}{3} . $$ {#eq:bnd-polarizability}
The factor $\alpha$ that turns a field into a dipole is the [polarizability]{.idx}. For a metal ball it is $3\varepsilon_0$ times the volume. The induced charge is a surface charge, but from outside it looks like a dipole of this size at the centre, at every distance.

The [polarizability of an atom]{.idx key="polarizability" sub="of an atom"} is written in the same way, as $4\pi\varepsilon_0$ times a volume. For hydrogen the volume is $4.5\,a_0^3 = \qty{0.667e-30}{m^3}$, with $a_0$ the Bohr radius [@griffiths2017, Table 4.1]. A metal ball of the same polarizability would have the radius $4.5^{1/3}a_0 = \qty{0.087}{nm}$, about 1.65 times the Bohr radius. The model is crude, since the electron of an atom is a cloud, not a free charge on a surface. Yet it gives the right size, and it explains why large atoms are easy to polarize: caesium has nearly 90 times the polarizability of hydrogen. Chapter 3 builds the polarization of matter from these induced dipoles.

## A bump on a grounded plane

In the potential of the ball, the plane $\theta = 90°$ through the centre is at $V = 0$. Cut space along it and keep the upper half. What is left is the potential above a large grounded plane with a hemispherical bump of radius $a$ on it, in a field $E_0$ normal to the plane. Check the boundary: the plane and the bump are at $V = 0$, and far away the field is $E_0$. By @thm:bnd-first nothing else fits. So the field at the top of the bump is $3E_0$. At the foot of the bump the field is zero, and along the plane it climbs back to $E_0$ within a few radii (@fig:bnd-boss (a)).

The factor 3 does not depend on the size of the bump. A bead of solder on a grounded plate, a rivet on the roof of a car, a burr on a conductor of a power line all triple the field at their tops. The conductors of a power line are sized so that the field at their surface stays below the onset of corona, which for a thin wire lies above the \qty{3}{MV/m} of flat electrodes (@exr:bnd-twin-spark). A burr triples the field at its top and can start a corona where a smooth wire would not. Longer and thinner shapes raise the field more, as @sec:bnd-cylinders finds.

## A charged ball in a field

Give the insulated ball a charge $Q$. Add to the potential the term $Q/(4\pi\varepsilon_0r)$. It is constant on the ball, so the ball stays an equipotential, now at $Q/(4\pi\varepsilon_0a)$. It dies far away, so the field there is still $E_0$, and it carries the charge $Q$. By @thm:bnd-second this is the potential:
$$ V = -E_0\left(r - \frac{a^3}{r^2}\right)\cos\theta + \frac{Q}{4\pi\varepsilon_0r} , \qquad \sigma = 3\varepsilon_0E_0\cos\theta + \frac{Q}{4\pi a^2} . $$ {#eq:bnd-charged-ball}
The two parts of the charge add. On a neutral ball the line where $\sigma$ changes sign is the equator. A positive charge moves it toward the pole where the field enters the ball, the pole where $\sigma$ is negative, to the angle with
$$ \cos\theta_0 = -\frac{Q}{12\pi\varepsilon_0a^2E_0} . $$
When $Q$ reaches $12\pi\varepsilon_0a^2E_0$ the line closes at that pole, and for a larger charge the whole surface has one sign (@fig:bnd-boss (b)).

The force on the ball is $QE_0$, as if the dipole part were not there. A dipole in a uniform field feels no net force, only a torque, and here even the torque is zero, since $\mathbf{p}$ lies along $\mathbf{E}_0$. @exr:bnd-charged-ball-force checks this from the pull of the field on each part of the surface.

::: figure fig:bnd-boss {fig=e4-01-boss width=1}
Two uses of the ball in a field. (a) A hemispherical bump of radius $a$ on a grounded plane, in a field $E_0$ normal to the plane: the lines of the field (ink) crowd onto its top, where the field is $3E_0$, and the equipotentials (grey) bend over it; it is the upper half of @eq:lgd-ball. (b) The charge on a ball in a field, $\sigma/\varepsilon_0E_0$ against the angle $\theta$ from the pole where the field leaves the ball, for the charge $Q = 0$, $Q = 4\pi\varepsilon_0a^2E_0$ and $Q = 12\pi\varepsilon_0a^2E_0$ (@eq:bnd-charged-ball). The dots mark where $\sigma$ changes sign: at $90°$, at $109.5°$, and at $180°$, where the last curve only touches zero.
:::

## The Earth in fair weather

The ground is a conductor, and so is the air high above it. Cosmic rays and, higher up, the ultraviolet light of the Sun ionize the air, and its conductivity grows with height. Above about \qty{60}{km} the air conducts so well that it is nearly one equipotential. Far from thunderstorms there is a field of about \qty{130}{V/m} near the ground over the oceans, pointing down. E1 found from Gauss's law that the Earth then carries a negative charge of about \qty{6e5}{C} (@est:gau-earth-charge). Here the question is the region between: the Earth and the conducting upper air are two concentric conductors, and the air between them is the region where we solve for the potential.

::: example ex:bnd-earth (The charge of the Earth from 130 V/m)
The fair-weather field at the ground is $E_0 = \qty{130}{V/m}$, pointing down, and the upper air at \qty{60}{km} is at about \qty{+250}{kV} [@rycroft2000]. Find the charge of the Earth and the charge on each square metre of ground. What would the upper air be at if the air between held no charge? How must the field fall with height to give \qty{250}{kV}?

*Estimate.* The charge on the ground is $\varepsilon_0E_0$, about \qty{1}{nC} on each square metre, over an area of $5 \times 10^{14}$ square metres. A uniform field up to \qty{60}{km} would give several megavolts.

*Solution.* By Gauss's law the charge of the Earth is
$$ Q = -4\pi\varepsilon_0R^2E_0 = -(\qty{4516}{C} \text{ per V/m}) \times \qty{130}{V/m} = \qty{-5.87e5}{C} , $$
with $R = \const[3]{R_E_mean}$, and the ground carries $\sigma = -\varepsilon_0E_0 = \qty{-1.15e-9}{C/m^2}$. If the air held no charge, Laplace's equation between the two spheres would give the field of a charge at the centre, $E \propto 1/r^2$, which changes by only 2 % over \qty{60}{km}. The upper air would then be at $E_0h = \qty{130}{V/m} \times \qty{60}{km} = \qty{7.8}{MV}$, thirty times the measured value. So the field must fall much faster with height. A field that falls as $E_0e^{-z/H}$ gives the potential $\int_0^\infty E_0e^{-z/H}\,\mathrm{d}z = E_0H$ at the top. With $E_0H = \qty{250}{kV}$,
$$ H = \frac{\qty{250}{kV}}{\qty{130}{V/m}} = \qty{1.9}{km} . $$

*Check.* The field falls to $1/e$ of its value every \qty{1.9}{km}, so nearly all of the \qty{250}{kV} is reached in the lowest \qty{6}{km}. The model is rough, since higher up the conductivity grows more slowly, but it has the right scale. The scale height is small next to the radius of the Earth, which is why the plane picture of E1 works.
:::

A field that falls with height (@fig:bnd-earth) needs charge in the air. In Poisson's equation for the vertical field, $\mathrm{d}E_z/\mathrm{d}z = \rho/\varepsilon_0$, with $E_z = -E_0e^{-z/H}$ the field pointing down, the charge density is
$$ \rho(z) = \frac{\varepsilon_0E_0}{H}\,e^{-z/H} . $$ {#eq:bnd-air-charge}
It is positive and small, \qty{6.0e-13}{C/m^3} at the ground: about four more positive ions than negative ones in each cubic centimetre. The whole column above a square metre holds $\varepsilon_0E_0$, the same size as the charge on the ground under it. Seen from far above, the Earth and its air are neutral. The upper air, at \qty{250}{kV}, carries almost none of the balancing charge.

Why does the field fall in this way? Fair-weather air carries a small current down to the ground, about \qty{2}{pA/m^2} [@rycroft2000]. The current is steady, so it is the same at every height, $J = \sigma(z)E(z)$. Where the air conducts better, the field is weaker. The exponential field is the field of a conductivity that grows as $e^{z/H}$, a rough model of the lowest kilometres. At the ground,
$$ \sigma_\mathrm{air} = \frac{J}{E_0} = \frac{\qty{2e-12}{A/m^2}}{\qty{130}{V/m}} = \qty{1.5e-14}{S/m} , \qquad \tau = \frac{\varepsilon_0}{\sigma_\mathrm{air}} = \qty{580}{s} . $$
The time $\tau$ is how long the air takes to let the charge of the ground leak away, about ten minutes. Over the whole Earth the current is $J \times 4\pi R^2 \approx \qty{1}{kA}$, a power of about \qty{250}{MW}. Something must keep charging the Earth, or the fair-weather field would be gone within an hour. That something is the thunderstorms. About two thousand of them are active at any moment, and together they carry negative charge down to the ground and positive charge up to the conducting air. The Earth, the air and the storms form the [global electric circuit]{.idx}. The ratio $Q/V = \qty{5.87e5}{C}/\qty{250}{kV} = \qty{2.3}{F}$ is the capacitance of a spherical capacitor with the gap $H$, $4\pi\varepsilon_0R^2/H$, not with the gap \qty{60}{km}.

::: figure fig:bnd-earth {fig=e4-01-earth width=1}
The air between the ground and the conducting upper air in fair weather, with the field $E_0 = \qty{130}{V/m}$ at the ground and the upper air at \qty{250}{kV}. (a) The size of the field against the height, for a field that falls as $e^{-z/H}$ with $H = \qty{1.9}{km}$ (ink), and the charge density of @eq:bnd-air-charge on the top scale (accent). (b) The potential against the height: it rises to \qty{250}{kV} within a few kilometres (ink). A uniform field of \qty{130}{V/m} (dashed) would reach \qty{250}{kV} at \qty{1.9}{km} and keep rising, to \qty{7.8}{MV} at \qty{60}{km}.
:::

## The daily curve

The thunderstorms are not spread evenly over the day. Most of them break out in the afternoon over the land, and the land is mostly in the Americas, Africa and Asia. With a leak time of ten minutes, the charge of the Earth follows the storms from hour to hour. The ground is a good conductor and the upper air too, so the field rises and falls at the same universal time at every place in fair weather. Over land the local dust, smoke and fog hide this. Over the oceans the research ship *Carnegie* measured it on four cruises between 1915 and 1929 [@harrison2020].

@fig:bnd-carnegie shows the two sets of its measurements: cruises IV to VI, from 1915 to 1921, and cruise VII, of 1928 and 1929. The two curves were measured years apart on different routes, with different instruments. Both have their least value near 3 hours UT and their largest near 19 hours UT, and both swing by about a third of their mean. That is the sign of one circuit for the whole Earth. The mean fields differ, \qty{116}{V/m} against \qty{132}{V/m}. The field over a ship is distorted by the masts and the sails, and each set was scaled by its own comparison with measurements on flat open ground. By Gauss's law each field is a charge of the Earth: over a day of cruise VII the charge of the Earth swings from \qty{5.0e5}{C} to \qty{7.1e5}{C}.

::: figure fig:bnd-carnegie {fig=e4-01-carnegie width=0.9}
The fair-weather field over the oceans against universal time, from the harmonic fits of the measurements of the *Carnegie* [@harrison2020, Table 2]: cruises IV to VI, 1915 to 1921 (dashed), and cruise VII, 1928 and 1929 (accent), with the hourly values of the fits as dots. The right scale gives the size of the charge of the Earth, $4\pi\varepsilon_0R^2E$, in units of $10^5$ C. Both curves are least near 3 h and largest near 19 h UT.
:::

::: check chk:bnd-spheres
1. A metal ball of radius \qty{1}{cm} sits in a field of \qty{1}{kV/m}. What is its dipole moment?
2. A bump of radius \qty{1}{mm} on a grounded plane faces a field of \qty{1}{MV/m}. What is the field at its top, and does it depend on the radius?
3. How much charge must a ball of radius $a$ carry for its surface charge to have one sign everywhere in a field $E_0$?
4. If the air had no charge between the ground and the upper air, how would the field at \qty{10}{km} compare with the field at the ground?
:::
