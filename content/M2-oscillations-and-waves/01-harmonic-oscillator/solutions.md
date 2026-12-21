---
title: Solutions
---

## Check yourself

::: answer chk:sho-ready
1. $F = kx = (\qty{40}{N/m})(\qty{0.050}{m}) = \qty{2.0}{N}$, and $U = \tfrac12 kx^2 = \qty{0.050}{J}$.
2. $\dot{x} = -A\omega\sin\omega t$ and $\ddot{x} = -A\omega^2\cos\omega t = -\omega^2 x$, for every $A$.
3. $e^{i\pi/3} = \tfrac12 + i\tfrac{\sqrt{3}}{2}$, and $|3 + 4i| = \sqrt{9 + 16} = 5$.
4. $\tfrac12$.
5. $I = \tfrac{1}{12}ML^2 + M(L/2)^2 = \tfrac13 ML^2$.
:::

::: answer chk:sho-restoring-force
1. By @eq:sho-sag, $T = 2\pi\sqrt{(\qty{0.040}{m})/\const{g}} = \qty{0.401}{s}$.
2. $-5x$ about $x = 0$, and $-5x + 2$ about $x = \qty{0.4}{m}$, where the force is zero. The force $-5x^3$ pulls back, but it is not linear, so the motion is periodic and not simple harmonic. The force $5x$ pushes the body away, and there is no oscillation.
3. Each half stretches half as much under the same force, so its constant is $2k$. The period falls by the factor $\sqrt{2}$.
:::

::: answer chk:sho-solution
1. $A = \qty{5.0}{cm}$, $\omega_0 = \qty{4.0}{rad/s}$, $T = 2\pi/\omega_0 = \qty{1.57}{s}$, $\varphi = \pi/3$, $x(0) = (\qty{5.0}{cm})\cos(-\pi/3) = \qty{2.5}{cm}$, and $x = A$ first at $t = \varphi/\omega_0 = \qty{0.262}{s}$.
2. $C = x_0 = 0$ and $S = v_0/\omega_0 < 0$, so $\cos\varphi = 0$ and $\sin\varphi = -1$: $\varphi = -\pi/2$, or $3\pi/2$.
3. The speed is largest in the middle, at $x = 0$. The acceleration is zero there too, because it is $-\omega_0^2 x$.
:::

::: answer chk:sho-energy
1. $k = 2E/A^2 = 2(\qty{0.40}{J})/(\qty{0.050}{m})^2 = \qty{320}{N/m}$. Twice the amplitude gives four times the energy, \qty{1.6}{J}.
2. Where $U = \tfrac12 E$, so $\tfrac12 kx^2 = \tfrac14 kA^2$ and $x = \pm A/\sqrt{2}$.
3. With $2f$: $K$ is largest at each pass through the middle, twice in each period.
:::

::: answer chk:sho-complex
1. $2\cos(\omega t + \pi/4) = \operatorname{Re}(2e^{i\pi/4}e^{i\omega t})$, so $\tilde{x} = 2e^{i\pi/4}$ and $\varphi = -\pi/4$.
2. The velocity has $i\omega_0\tilde{x} = 0.30i$ in metres per second, a quarter turn ahead. The acceleration has $-\omega_0^2\tilde{x} = -3.0$ in metres per second squared, opposite to the position.
3. $2 + 2e^{-2\pi i/3} = 2 - 1 - i\sqrt{3} = 1 - i\sqrt{3}$, an arrow of size 2 at $-60^\circ$. The sum is $2\cos(\omega t - \pi/3)$. The two arrows and the sum make an equilateral triangle.
:::

::: answer chk:sho-examples
1. $L = gT_0^2/(4\pi^2) = \qty{0.248}{m}$.
2. $T_0 \propto 1/\sqrt{g}$, so the period grows by the factor $\sqrt{\const{g}/(\qty{1.62}{m/s^2})} = 2.46$.
3. Half the volume raises $\omega_0$ by $\sqrt{2}$, by @eq:sho-bottle: the note is near \qty{153}{Hz}.
:::

::: answer chk:sho-phone-spring
1. The intercept is a small number, \qty{0.0275}{s^2}, found by drawing the line back from the lightest load, \qty{0.205}{kg}, to the axis. A small change in the slope moves the end of such a long extrapolation by a large amount. The slope uses the whole range of the loads.
2. If its constant is the same, the slope does not change. The line moves up: it meets the axis at $-m_\mathrm{eff} = \qty{-40}{g}$, so the intercept grows to about \qty{0.065}{s^2}.
3. The weight of the spring stretches it by the same amount with no load and with each load. The stretch is measured from the position with no load, so it counts the load only. The mass of the spring matters only when the spring moves.
:::

## Exercises

::: answer exr:sho-read-graph
$A = \qty{4.0}{cm}$, $T = \qty{0.80}{s}$, $\omega_0 = \qty{7.85}{rad/s}$, $\varphi = \pi/2$, the largest speed \qty{0.314}{m/s} and the largest acceleration \qty{2.47}{m/s^2}; $x = (\qty{4.0}{cm})\cos(7.85t - \pi/2)$ with $t$ in seconds.
:::

::: solution exr:sho-read-graph
The crests are at $x = \qty{4.0}{cm}$, so $A = \qty{4.0}{cm}$. They come every \qty{0.80}{s}, so $T = \qty{0.80}{s}$ and $\omega_0 = 2\pi/T = \qty{7.85}{rad/s}$. The first crest is at $t = \qty{0.20}{s}$, a quarter period, so $\varphi = \omega_0 \times \qty{0.20}{s} = \pi/2$. The largest speed is $A\omega_0 = (\qty{0.040}{m})(\qty{7.854}{rad/s}) = \qty{0.314}{m/s}$, and the largest acceleration is $A\omega_0^2 = \qty{2.47}{m/s^2}$. The curve is a sine: $\cos(u - \pi/2) = \sin u$.
:::

::: answer exr:sho-trampoline
$T = \qty{0.70}{s}$; it does not depend on her mass once the sag is known.
:::

::: solution exr:sho-trampoline
By @eq:sho-sag, $T = 2\pi\sqrt{(\qty{0.12}{m})/\const{g}} = \qty{0.695}{s}$. The mass is hidden in the sag: a heavier child sags more on the same trampoline and has a longer period. For a given sag the period is the same.
:::

::: answer exr:sho-start
$A = \qty{5.15}{cm}$ and $\varphi = \qty{1.97}{rad}$ ($112.9^\circ$). The block was at $x = -A$ \qty{0.185}{s} before $t = 0$, and it passes $x = 0$ at $t = \qty{0.063}{s}$. Its largest speed is \qty{0.326}{m/s}.
:::

::: solution exr:sho-start
$\omega_0 = \sqrt{(\qty{8.0}{N/m})/(\qty{0.20}{kg})} = \qty{6.32}{rad/s}$. Then $C = x_0 = \qty{-2.0}{cm}$ and $S = v_0/\omega_0 = \qty{4.74}{cm}$. By @eq:sho-initial, $A = \sqrt{(\qty{2.0}{cm})^2 + (\qty{4.74}{cm})^2} = \qty{5.15}{cm}$. Here $C < 0$ and $S > 0$, so $\varphi$ is between $\pi/2$ and $\pi$: $\cos\varphi = -2.0/5.15$ gives $\varphi = \qty{1.97}{rad}$. The phase of the motion is $\omega_0 t - \varphi$, and it grows with time. The block is at $x = -A$ when the phase is $-\pi$, at $t = (\varphi - \pi)/\omega_0 = (1.97 - 3.14)/(\qty{6.32}{rad/s}) = \qty{-0.185}{s}$, so \qty{0.185}{s} before $t = 0$. It passes $x = 0$ toward $+x$ when the phase is $-\pi/2$, at $t = (1.97 - 1.57)/(\qty{6.32}{rad/s}) = \qty{0.063}{s}$. The largest speed is $A\omega_0 = \qty{0.326}{m/s}$ at $x = 0$, from $A$ and $\omega_0$ with one more digit. The energy at the start is $\tfrac12 kx_0^2 + \tfrac12 mv_0^2 = \qty{0.0016}{J} + \qty{0.0090}{J} = \qty{0.0106}{J}$. At the middle all of it is kinetic: $\tfrac12 m v_\mathrm{max}^2 = \tfrac12(\qty{0.20}{kg})(\qty{0.326}{m/s})^2 = \qty{0.0106}{J}$.
:::

::: answer exr:sho-energy-share
At $x = \pm A/2$, a twelfth of a period after the pass through the middle.
:::

::: solution exr:sho-energy-share
If $K = 3U$, then $E = 4U$, so $\tfrac12 kx^2 = \tfrac14 \cdot \tfrac12 kA^2$ and $x = \pm A/2$. Count the time from a pass through the middle, where $x = A\sin\omega_0 t$. Then $\sin\omega_0 t = \tfrac12$ gives $\omega_0 t = \pi/6$, and $t = T/12$. The body covers the first half of the way out, from the middle to $A/2$, in a third of the time that it needs to reach $A$, because it is fast near the middle.
:::

::: answer exr:sho-arrows
$4.36\cos(\omega t - 0.639)$, with the phase constant $36.6^\circ$.
:::

::: solution exr:sho-arrows
The complex amplitudes are $2$ and $3e^{-i\pi/3} = 1.5 - 2.598i$. Their sum is $\tilde{x} = 3.5 - 2.598i$, with the size $A = \sqrt{3.5^2 + 2.598^2} = 4.36$ and the angle $-0.639$, so $\varphi = 0.639$. With @eq:sho-cs: $C = 2 + 3\cos(\pi/3) = 3.5$ and $S = 3\sin(\pi/3) = 2.598$, the same numbers. Drawn tip to tail, the arrows of size 2 and 3 make the angle $120^\circ$ at the joint, so the law of cosines gives $A^2 = 4 + 9 + 2 \cdot 2 \cdot 3\cos 60^\circ = 19$.
:::

::: answer exr:sho-lab-predict
(a) $T = \qty{0.924}{s}$. (b) $k = \qty{22.3}{N/m}$, 8 percent too small. (c) \qty{0.0245}{s^2}, within one standard error of the intercept of the fit.
:::

::: solution exr:sho-lab-predict
(a) $T = 2\pi\sqrt{(\qty{0.505}{kg} + \qty{0.0168}{kg})/(\qty{24.13}{N/m})} = 2\pi\sqrt{\qty{0.02163}{s^2}} = \qty{0.924}{s}$. The load is outside the range of the table, so the prediction also tests the straight line beyond its data. (b) $k = 4\pi^2(\qty{0.205}{kg})/(\qty{0.603}{s})^2 = \qty{22.3}{N/m}$. The true mass that moves is $m + m_\mathrm{eff}$, larger by the fraction $m_\mathrm{eff}/m = 0.082$, so the result is too small by about 8 percent. (c) By @eq:sho-lab-line the intercept is $(4\pi^2/k)(m_\mathrm{s}/3) = (\qty{1.636}{s^2/kg})(\qty{0.015}{kg}) = \qty{0.0245}{s^2}$. The fit gives \qty{0.0275}{s^2} with a standard error of \qty{0.0063}{s^2}, so the two differ by half a standard error.
:::

::: answer exr:sho-two-springs
(c) Between the walls $T = \qty{0.444}{s}$; end to end $k = \qty{18.8}{N/m}$ and $T = \qty{0.918}{s}$.
:::

::: solution exr:sho-two-springs
(a) At rest the two spring forces on the block cancel, whatever they are. Move the block by $x$ to the right. The left spring then pulls with $k_1 x$ more to the left, and the right spring pushes with $k_2 x$ more to the left. The net force is $-(k_1 + k_2)x$, so $\omega_0^2 = (k_1 + k_2)/m$. (b) The two springs carry the same force $F$, because the light joint between them has no mass. They stretch by $F/k_1$ and $F/k_2$, and the block moves by the sum: $F(1/k_1 + 1/k_2)$. So the pair acts as one spring with $1/k = 1/k_1 + 1/k_2$. Gravity moves only the position of equilibrium, as in @der:sho-hanging. (c) Between the walls, $T = 2\pi\sqrt{(\qty{0.40}{kg})/(\qty{80}{N/m})} = \qty{0.444}{s}$. End to end, $k = (30 \times 50/80)\ \mathrm{N/m} = \qty{18.75}{N/m}$, and $T = 2\pi\sqrt{(\qty{0.40}{kg})/(\qty{18.75}{N/m})} = \qty{0.918}{s}$.
:::

::: answer exr:sho-u-tube
(b) $T = \qty{0.90}{s}$. (c) It depends on neither.
:::

::: solution exr:sho-u-tube
(a) Let the whole column have the mass $m$. Every part of it moves by $x$ along the tube, so the whole mass moves with the speed $\dot{x}$. The surfaces differ in height by $2x$. The extra liquid on the high side is a column of length $2x$, with the weight $(2x/\ell)mg$. Nothing on the other side balances it, and it pushes the whole column back. So $m\ddot{x} = -(2mg/\ell)x$, and $\omega_0^2 = 2g/\ell$. (b) $T = 2\pi\sqrt{(\qty{0.40}{m})/(2\,\const{g})} = \qty{0.897}{s}$. (c) The density and the cross-section change only the mass $m$, which appears in the stiffness and in the inertia, and cancels. The motion is a pendulum of length $\ell/2$.
:::

::: answer exr:sho-tunnel
(b) \qty{42}{min}. (c) \qty{7.9}{km/s}. The satellite has the same period, \qty{84}{min}.
:::

::: solution exr:sho-tunnel
(a) Let $s$ be the distance along the tunnel from its middle, and $b$ the distance of the tunnel from the centre, so $r^2 = s^2 + b^2$. The part of gravity along the tunnel is $mg(r/R)(s/r) = mgs/R$, toward the middle. The part across the tunnel is balanced by the wall. So $m\ddot{s} = -(mg/R)s$, and $T = 2\pi\sqrt{R/g}$, the same for every $b$. (b) With $R = \const{R_E_mean}$, $T = 2\pi\sqrt{(\const{R_E_mean})/\const{g}} = \qty{5063}{s}$, \qty{84.4}{min}. The trip is half a period, \qty{42.2}{min}, for a short tunnel or a long one. (c) The largest speed is $A\omega_0 = R\sqrt{g/R} = \sqrt{gR} = \qty{7.90}{km/s}$. A satellite that skims the surface has the speed $\sqrt{gR}$ too, and the period $2\pi R/\sqrt{gR} = 2\pi\sqrt{R/g}$. The body in the tunnel moves as the shadow of the satellite, as in the circle of reference of @sec:sho-solution. The real Earth is denser near its centre, so gravity inside is not proportional to $r$, and the trip through the centre is shorter.
:::

::: answer exr:sho-hoop
The hoop: $T = \qty{1.10}{s}$, the same as a simple pendulum of length $2R = \qty{30}{cm}$. The disc: $T = \qty{0.95}{s}$.
:::

::: solution exr:sho-hoop
For the hoop all the mass is at the distance $R$ from the centre, so the moment of inertia about the centre is $mR^2$. About the nail, @eq:parallel-axis gives $I = mR^2 + mR^2 = 2mR^2$, and $d = R$. By @eq:sho-physical-pendulum, $T = 2\pi\sqrt{2mR^2/(mgR)} = 2\pi\sqrt{2R/g} = 2\pi\sqrt{(\qty{0.30}{m})/\const{g}} = \qty{1.10}{s}$. This is the period of a simple pendulum of length $2R$. For the disc, $I = \tfrac12 mR^2 + mR^2 = \tfrac32 mR^2$, so $T = 2\pi\sqrt{3R/(2g)} = 2\pi\sqrt{(\qty{0.225}{m})/\const{g}} = \qty{0.952}{s}$. The disc has more of its mass near the centre, so it has less inertia for the same torque and swings faster.
:::

::: answer exr:sho-phase-read
$A = \qty{3.0}{cm}$, the largest speed \qty{12}{cm/s}, $\omega_0 = \qty{4.0}{rad/s}$, $T = \qty{1.57}{s}$, $v_0 = \qty{-10.4}{cm/s}$ and $\varphi = 4\pi/3$, or $-2\pi/3$. The body moves away from the middle.
:::

::: solution exr:sho-phase-read
The ellipse meets the position axis at $\pm\qty{3.0}{cm}$ and the velocity axis at $\pm\qty{12}{cm/s}$. So $A = \qty{3.0}{cm}$ and $A\omega_0 = \qty{12}{cm/s}$, which give $\omega_0 = \qty{4.0}{rad/s}$ and $T = 2\pi/\omega_0 = \qty{1.57}{s}$. The dot is on the ellipse, so $(x_0/A)^2 + (v_0/(A\omega_0))^2 = 1$, and $v_0 = -\tfrac{\sqrt{3}}{2}(\qty{12}{cm/s}) = \qty{-10.4}{cm/s}$, with the minus sign because the dot is below the axis. Then $C = \qty{-1.5}{cm}$ and $S = v_0/\omega_0 = \qty{-2.6}{cm}$. Both are negative, so $\varphi$ is between $\pi$ and $3\pi/2$: $\cos\varphi = -\tfrac12$ gives $\varphi = 4\pi/3$. The body is on the negative side and moves toward $-x$, away from the middle, toward its turning point at $x = -A$.
:::

::: answer exr:sho-floating-block
$T = \qty{0.491}{s}$ in fresh water and \qty{0.485}{s} in sea water.
:::

::: solution exr:sho-floating-block
The block floats with the fraction $600/1000$ of its height under water, so $h = \qty{6.0}{cm}$. By @eq:sho-floating, $T = 2\pi\sqrt{(\qty{0.060}{m})/\const{g}} = \qty{0.491}{s}$. In sea water $h = (600/1025) \times \qty{10}{cm} = \qty{5.85}{cm}$ and $T = \qty{0.485}{s}$. The denser water holds the block higher, and the shorter depth gives the shorter period.
:::

::: answer exr:sho-space-scale
The chair has \qty{12.4}{kg} and the astronaut \qty{65.3}{kg}.
:::

::: solution exr:sho-space-scale
From $T = 2\pi\sqrt{m/k}$, $m = kT^2/(4\pi^2)$. The empty chair has $m = (\qty{606}{N/m})(\qty{0.90}{s})^2/(4\pi^2) = \qty{12.4}{kg}$. With the astronaut, $(\qty{606}{N/m})(\qty{2.25}{s})^2/(4\pi^2) = \qty{77.7}{kg}$, so she has \qty{65.3}{kg}. The method measures inertia, not weight, so it works with no gravity. If she moves relative to the chair, her body is a second mass on a second spring, the soft parts of her body. The motion is then not one oscillation with one period, and the mass that the formula gives is wrong.
:::

::: answer exr:sho-isotope
$f = \qty{6.43e13}{Hz}$ and $\lambda = \qty{4.66}{\mu m}$.
:::

::: solution exr:sho-isotope
The reduced mass is $\mu = (\qty{2.0141}{u})(\qty{34.969}{u})/(\qty{36.983}{u}) = \qty{1.9044}{u}$. With the same $k$, the frequency scales as $1/\sqrt{\mu}$: $f = (\qty{8.96e13}{Hz})\sqrt{0.97956/1.9044} = \qty{6.43e13}{Hz}$. The wavelength is $\lambda = \const{c}/f = \qty{4.66}{\mu m}$. The heavier atom slows the vibration by nearly the factor $\sqrt{2}$, because almost all the motion is the motion of the light atom.
:::

::: answer exr:sho-clock
About \qty{15}{s} a day. A pendulum of \qty{1}{m} that is \qty{0.34}{mm} too long gives the same error.
:::

::: solution exr:sho-clock
By @eq:sho-pendulum-correction, the relative change of the period is $(\theta_1^2 - \theta_0^2)/16$. With $\theta_0 = \qty{0.0698}{rad}$ and $\theta_1 = \qty{0.0873}{rad}$ it is $1.71 \times 10^{-4}$. The clock counts swings, so it loses this fraction of each day: $1.71 \times 10^{-4} \times \qty{86400}{s} = \qty{14.8}{s}$. Since $T \propto \sqrt{L}$, the same error comes from the relative change of length $2 \times 1.71 \times 10^{-4}$, which is \qty{0.34}{mm} for a pendulum of \qty{0.994}{m}.
:::

::: answer exr:sho-bottle-note
About \qty{240}{mL}, which leaves about \qty{510}{mL} of air.
:::

::: solution exr:sho-bottle-note
By @eq:sho-bottle, $f \propto 1/\sqrt{V}$ when the neck does not change. To go from \qty{108}{Hz} to \qty{131}{Hz}, the air volume must be $(\qty{750}{mL})(108/131)^2 = \qty{510}{mL}$, so pour in \qty{240}{mL}. The answer is rough for three reasons. The length $\ell$ of the plug is an estimate. The model needs the air in the body to be compressed evenly, which fails when the body is long. And the frequency of \qty{108}{Hz} is itself a result of the model. Pour less at first, blow, and add water until the note is right.
:::

::: answer exr:sho-cubic
(b) From $2A$ the period is half as long, and the largest speed is four times as large.
:::

::: solution exr:sho-cubic
(a) The units of $k_3$ are $\mathrm{N/m^3} = \mathrm{kg/(m^2\,s^2)}$. Let $T = m^a k_3^b A^c$. The kilograms give $a + b = 0$, the seconds give $-2b = 1$, and the metres give $-2b + c = 0$. So $b = -\tfrac12$, $a = \tfrac12$ and $c = -1$: $T = C\sqrt{m/k_3}/A$. (b) Twice the amplitude halves the period. The energy is $\tfrac14 k_3 A^4$, all kinetic in the middle, so the largest speed is $A^2\sqrt{k_3/(2m)}$, four times larger from $2A$. (c) The well $U = \tfrac14 k_3 x^4$ is flat near the bottom and steep at the sides. A larger swing reaches the steep walls, where the force is strong, and is turned back fast. The well of a pendulum, $mgL(1 - \cos\theta)$, is flatter than its parabola at large angles, so a large swing is turned back slowly and takes longer.
:::

::: answer exr:sho-lab-band
(a) First row: \qty{28.0}{N/m} and \qty{19.5}{N/m}. Last row: \qty{49.1}{N/m} and \qty{26.3}{N/m}. (b) $\mathrm{d}F/\mathrm{d}x = \qty{27.7}{N/m}$ and \qty{49.7}{N/m}, close to $4\pi^2 m/T^2$. (c) The load grows by 2.22 and the stiffness by 1.79, so $T$ grows by $\sqrt{2.22/1.79} = 1.11$.
:::

::: solution exr:sho-lab-band
(a) First row: $4\pi^2(\qty{0.205}{kg})/(\qty{0.538}{s})^2 = \qty{28.0}{N/m}$, and $(\qty{0.205}{kg})\const{g}/(\qty{0.103}{m}) = \qty{19.5}{N/m}$. Last row: $4\pi^2(\qty{0.455}{kg})/(\qty{0.605}{s})^2 = \qty{49.1}{N/m}$, and $(\qty{0.455}{kg})\const{g}/(\qty{0.170}{m}) = \qty{26.3}{N/m}$. (b) $\mathrm{d}F/\mathrm{d}x = \qty{15}{N/m} + 3(\qty{400}{N/m^3})x^2$. At $x = \qty{0.103}{m}$ it is \qty{27.7}{N/m}, and at $x = \qty{0.170}{m}$ it is \qty{49.7}{N/m}. These agree with $4\pi^2 m/T^2$ to about 1 percent, the size of the errors of the run, and not with $mg/x$. A small swing about the position of rest feels the slope of the force curve there. (c) For a small swing, $T = 2\pi\sqrt{m/(\mathrm{d}F/\mathrm{d}x)}$. From the first row to the last, $m$ grows by the factor $0.455/0.205 = 2.22$ and $\mathrm{d}F/\mathrm{d}x$ by the factor $49.7/27.7 = 1.79$. So $T$ grows by $\sqrt{2.22/1.79} = 1.11$, close to the ratio $0.605/0.538 = 1.12$ of the table. On a linear spring, $T$ would grow by $\sqrt{2.22} = 1.49$, less the small effect of $m_\mathrm{eff}$.
:::

::: answer exr:sho-virial
(c) For $n = 2$, $\langle K \rangle = \langle U \rangle$. For $n = 4$, $\langle K \rangle = \tfrac23 E$.
:::

::: hint exr:sho-virial
Take the mean of both sides of (a) over one period. For $U = c\lvert x\rvert^n$, write $xF_x$ in terms of $U$.
:::

::: solution exr:sho-virial
(a) By the product rule, $\frac{\mathrm{d}}{\mathrm{d}t}(mx\dot{x}) = m\dot{x}^2 + mx\ddot{x} = m\dot{x}^2 + xF_x$, since $m\ddot{x} = F_x$. (b) The mean over a period of the derivative of a function that repeats is zero, because the function has the same value at both ends. So $0 = \langle m\dot{x}^2 \rangle + \langle xF_x \rangle = 2\langle K \rangle + \langle xF_x \rangle$. With $U = c\lvert x\rvert^n$, the force is $F_x = -\mathrm{d}U/\mathrm{d}x$, so $xF_x = -nc\lvert x\rvert^n = -nU$. Then $2\langle K \rangle = n\langle U \rangle$. (c) For $n = 2$ this is $\langle K \rangle = \langle U \rangle$, as in @eq:sho-mean-energy. For $n = 4$, $\langle K \rangle = 2\langle U \rangle$, and $E = \langle K \rangle + \langle U \rangle$ gives $\langle K \rangle = \tfrac23 E$. The result is the virial theorem, and it holds for orbits too, with $n = -1$.
:::

::: answer exr:sho-damped-unique
The energy of the difference now cannot grow, in place of staying constant; it starts at zero and cannot be negative, so it stays zero.
:::

::: hint exr:sho-damped-unique
Write the equation for the difference of two solutions, and differentiate its energy $\tfrac12 m\dot{d}^2 + \tfrac12 kd^2$ as in @der:sho-uniqueness.
:::

::: solution exr:sho-damped-unique
The equation is still linear, so the difference $d = x_1 - x_2$ of two solutions with the same start solves $m\ddot{d} = -kd - b\dot{d}$, with $d = \dot{d} = 0$ at $t = 0$. With $E_d = \tfrac12 m\dot{d}^2 + \tfrac12 kd^2$ as before, $\dot{E}_d = \dot{d}(m\ddot{d} + kd) = -b\dot{d}^2 \le 0$. This step changes: the derivative is not zero, but it is never positive. So $E_d$ never grows, by the mean value theorem. It starts at zero and is never negative, so it stays at zero, and $d = 0$ for all $t \ge 0$. The proof needs only that the extra force takes energy away, never that it gives energy.
:::
