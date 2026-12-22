---
title: The Doppler effect
---

Wade into the sea against the waves, and they slap your legs more often than when you stand still. Walk back toward the beach, and they reach you less often. The sea has not changed. Your motion has. In the same way a car horn drops in pitch as the car goes by, because the car moves. When the source or the observer of a wave moves, the frequency that the observer measures is not the frequency of the source. This change is the **Doppler effect**. [Christian Doppler]{.idx key="Doppler, Christian"} proposed it in 1842, in a paper on the colours of double stars, for light and for sound [@doppler1842]. Three years later [Buys Ballot]{.idx key="Buys Ballot, C. H. D."} tested it with horn players on an open railway wagon, while musicians beside the track judged the pitch [@buysballot1845]. This section finds the shift for a moving source, for a moving observer and for both. It then follows the passing car and a source that is faster than sound.

## A moving source {#sec:wsp-moving-source}

A source at rest sends out one crest in each period $T = 1/f$. Each crest moves away at the speed $v$ relative to the air, so the crests are spheres round the source, $\lambda = vT$ apart. Now let the source move at the speed $v_\mathrm{src}$ toward an observer. During one period the last crest moves the distance $vT$ toward the observer, and the source follows it through $v_\mathrm{src}T$ before it sends the next crest. So in front of the source the crests are only

$$ \lambda' = (v - v_\mathrm{src})\,T $$

apart. Behind the source they are $(v + v_\mathrm{src})T$ apart. @fig:wsp-doppler-source shows the crests crowd in front of the source and spread out behind it. The crests still move at the speed $v$ through the air. So an observer at rest in front of the source meets them at the frequency $f' = v/\lambda' = f\,v/(v - v_\mathrm{src})$.

::: figure fig:wsp-doppler-source {fig=m2-11-doppler-source width=1.0 interactive=wsp-doppler}
The crests of a source at one instant. (a) A source at rest: concentric circles, $vT$ apart. (b) A source that moves at half the speed of sound: each circle is centred on the place where the source was when it sent that crest. Compare the spacing in front and behind.
:::

## A moving observer {#sec:wsp-moving-observer}

Now let the source be at rest and the observer move toward it at the speed $v_\mathrm{obs}$. The crests are $\lambda = v/f$ apart, as for any source at rest. The observer does not change them. But the crests come toward the observer at $v$, and the observer goes to meet them at $v_\mathrm{obs}$. So the observer meets them at the frequency $f' = (v + v_\mathrm{obs})/\lambda = f\,(v + v_\mathrm{obs})/v$. @fig:wsp-doppler-observer shows this as a graph of position against time.

::: figure fig:wsp-doppler-observer {fig=m2-11-doppler-observer width=1.0}
Each grey line is one crest that moves away from the source. The horizontal line is an observer at rest, who meets one crest in each period. The sloping line is an observer who moves toward the source at half the speed of sound. Count the dots: this observer meets the crests one and a half times as often.
:::

## Both moving {#sec:wsp-both-moving}

The two results join into one formula. Measure each speed relative to the air, along the line from the source to the observer. Count $v_\mathrm{src}$ as positive when the source moves toward the observer, and $v_\mathrm{obs}$ as positive when the observer moves toward the source. A speed away from the other one is negative. @fig:wsp-doppler-signs shows these signs. The rest of the chapter uses them.

::: figure fig:wsp-doppler-signs {fig=m2-11-doppler-signs width=0.8}
The signs of @eq:wsp-doppler. Each speed is measured relative to the air, and it is positive when it points toward the other one.
:::

::: derivation der:wsp-doppler (The Doppler formula from counting crests)
Work in the frame of the air, on the axis $x$ from the source to the observer. Let $|v_\mathrm{src}| < v$ and $v_\mathrm{obs} > -v$, so that each crest leaves the source and reaches the observer. At $t = 0$ the source is at $x = 0$ and the observer at $x = D$. The source is at $v_\mathrm{src}t$ and the observer at $D - v_\mathrm{obs}t$. The source sends the crest number $n$ at the time $nT$, from the point $v_\mathrm{src}nT$. The crest moves at the speed $v$, so at the time $t$ it is at $v_\mathrm{src}nT + v(t - nT)$. It meets the observer at the time $t_n$ when
$$ v_\mathrm{src}nT + v(t_n - nT) = D - v_\mathrm{obs}t_n, $$
so
$$ t_n = \frac{D + nT(v - v_\mathrm{src})}{v + v_\mathrm{obs}}. $$
The time between two crests at the observer is $t_{n+1} - t_n = T(v - v_\mathrm{src})/(v + v_\mathrm{obs})$, the same for each $n$. Its inverse is the frequency that the observer measures:
$$ f' = f\,\frac{v + v_\mathrm{obs}}{v - v_\mathrm{src}}. $$ {#eq:wsp-doppler}
:::

::: lean der:wsp-doppler
Lean checks this derivation for $T > 0$, $\lvert v_\mathrm{src}\rvert < v$ and $v_\mathrm{obs} > -v$. For each crest $n$, it shows that the crest meets the observer at the time $t$ exactly when $t = t_n$. It shows that $t_{n+1} - t_n = T(v - v_\mathrm{src})/(v + v_\mathrm{obs})$ for each $n$, that this time is positive, and that its inverse is @eq:wsp-doppler with $f = 1/T$.
:::

For $v_\mathrm{obs} = 0$ this is the moving source, and for $v_\mathrm{src} = 0$ the moving observer. Motion toward each other raises the frequency, and motion apart lowers it. The distance $D$ drops out: the shift depends on the speeds, not on how far away the source is. @fig:wsp-doppler-ratio compares the two cases. For speeds much smaller than $v$ they agree: both give $f' \approx f(1 + u/v)$ for a speed $u$ toward the other. At larger speeds they differ. A source that comes at $v/2$ doubles the frequency, but an observer who comes at $v/2$ raises it only by half. As a source that comes nears the speed $v$, the frequency grows without limit. An observer who goes away at $v$ hears nothing, because no crest catches up.

::: figure fig:wsp-doppler-ratio {fig=m2-11-doppler-ratio width=0.9}
The ratio $f'/f$ against the speed $u$ of the source or of the observer, as a fraction of $v$. Near $u = 0$ the two cases agree. Far from it they do not: the moving source goes to infinity at $u = v$, while the moving observer is a straight line.
:::

## The medium is a frame {#sec:wsp-medium-frame}

Why does it matter which one moves? In mechanics only the relative velocity of two bodies matters. Here a third body takes part: the air. The crests move at $v$ relative to the air, not relative to the source or to the observer. A moving source changes the wavelength in the air. A moving observer does not change the wavelength. The observer only meets the crests more often. The air is a frame of its own, and @eq:wsp-doppler uses the speeds relative to it.

A wind shows this. Let the source and the observer stand still on the ground while the wind blows from the source to the observer at the speed $w$. In the frame of the air, the source moves away from the observer at $w$, so $v_\mathrm{src} = -w$. The observer moves toward the source at $w$, so $v_\mathrm{obs} = w$. Then @eq:wsp-doppler gives $f' = f(v + w)/(v + w) = f$: no shift. The same follows without a formula. The distance between the source and the observer does not change, so crests cannot pile up between them: they arrive as often as they leave.

Light is different, because it needs no medium. For light, only the velocity of the source relative to the observer matters. Volume R1 derives its Doppler formula from [special relativity]{.idx key="Doppler effect!in relativity"}. For speeds much smaller than the speed of light it gives the same first-order shift, $f'/f \approx 1 + u/c$.

## A passing car {#sec:wsp-passing-car}

::: example ex:wsp-car-horn (The pitch drop of a car)
A car with a horn of $f = \qty{400}{Hz}$ drives at $v_\mathrm{src} = \qty{30}{m/s}$ straight toward you and then, after it passes, straight away from you. Take $v = \qty{343}{m/s}$. Find the frequency that you hear before and after, and the drop.

*Solution.* Before, the car comes toward you, and @eq:wsp-doppler with $v_\mathrm{obs} = 0$ gives

$$ f'_1 = \frac{f v}{v - v_\mathrm{src}} = \qty{438.3}{Hz}. $$

After, the car goes away, so $v_\mathrm{src}$ changes sign:

$$ f'_2 = \frac{f v}{v + v_\mathrm{src}} = \qty{367.8}{Hz}. $$

The drop is $\Delta f' = f'_1 - f'_2 = \qty{70.5}{Hz}$.

*Check.* The ratio $f'_1/f'_2 = 1.192$ is about three semitones, a minor third: the drop is easy to hear. If you drive at $v_\mathrm{obs} = \qty{30}{m/s}$ toward a parked car, you hear $f'_3 = f(v + v_\mathrm{obs})/v = \qty{435.0}{Hz}$, not $\qty{438.3}{Hz}$. The difference is small at this speed, but it is real.
:::

A real road does not pass through the listener. The car passes at the closest distance $d$, as in @fig:wsp-car-pass. Only the part of the velocity along the line from the car to the listener changes the distance between them. If $\theta$ is the angle between the velocity of the car and this line, that part is $v_\mathrm{src}\cos\theta$, and

$$ f' = \frac{f v}{v - v_\mathrm{src}\cos\theta}. $$ {#eq:wsp-doppler-angle}

Far before the car arrives, $\theta \approx 0$ and $f' = \qty{438.3}{Hz}$. Far after it, $\theta \approx 180^\circ$ and $f' = \qty{367.8}{Hz}$. Between them the pitch falls smoothly. The angle $\theta$ is the angle at the time when the sound left the car, not when it arrives. The figure uses this delay.

::: figure fig:wsp-car-pass {fig=m2-11-car-pass width=1.0}
(a) Only the part $v_\mathrm{src}\cos\theta$ of the velocity, along the line of sight, shifts the frequency. (b) The frequency heard from a horn of $\qty{400}{Hz}$ on a car at $\qty{30}{m/s}$, for three closest distances. The car is nearest at $t = 0$. Each curve starts near the same high value and ends near the same low one. Look at how the width of the fall grows with $d$.
:::

Two common errors disappear here. First, the pitch of a car that comes nearer does not rise. It stays near $\qty{438}{Hz}$ while the car is far away, and it falls only during the pass. What rises is the loudness. Second, the shift does not depend on the distance. It depends on the angle. The closest distance $d$ only sets how long the fall takes: about $2d/v_\mathrm{src}$, so $\qty{0.2}{s}$ at $\qty{3}{m}$ and $\qty{2}{s}$ at $\qty{30}{m}$.

::: simulation sim:wsp-doppler (Counting crests) {sim=doppler}
The program `sims/M2/doppler` does not use @eq:wsp-doppler. It sends one crest in each period, lets each crest grow at the speed of sound round the point where the source was, and finds when each crest meets the listener. The frequency heard is one over the time between two crests. For the car of @ex:wsp-car-horn it gives \qty{438.3387}{Hz} and \qty{367.8284}{Hz}, and on a line it agrees with @eq:wsp-doppler to $6 \times 10^{-14}$. For a car that passes at a distance it agrees with @eq:wsp-doppler-angle to $2 \times 10^{-6}$, and the fall from $\theta = 45^\circ$ to $135^\circ$ takes \qty{0.2000}{s} at \qty{3}{m} and \qty{2.0000}{s} at \qty{30}{m}. A wind of $\qty{15}{m/s}$ gives no shift. At Mach 2 the region that the crests have reached ends on a cone of half angle $30.0000^\circ$, as @eq:wsp-mach-angle says. The program also does the analysis of @lab:wsp-doppler-swing and gives each number of its table.
:::

## The shock cone {#sec:wsp-shock-cone}

@eq:wsp-doppler fails when the source moves faster than its own waves, $v_\mathrm{src} > v$. Then no crest gets ahead of the source. @fig:wsp-mach-cone shows the crests at one instant. The crest sent a time $t$ ago is a sphere of radius $vt$ round the point where the source was then, a distance $v_\mathrm{src}t$ behind the source. All these spheres touch one cone with its tip at the source. This cone is the **Mach cone**. The crests pile up on it into a thin [shock wave]{.idx}. The radius $vt$ meets the cone at a right angle, so the half angle $\theta_\mathrm{M}$ of the cone obeys

$$ \sin\theta_\mathrm{M} = \frac{v}{v_\mathrm{src}}. $$ {#eq:wsp-mach-angle}

The ratio $v_\mathrm{src}/v$ is the [Mach number]{.idx} of the source: a jet at Mach 2 flies at twice the speed of sound. The faster the source, the narrower the cone.

::: figure fig:wsp-mach-cone {fig=m2-11-mach-cone width=0.9}
The crests of a source at Mach 2 at one instant. Each circle is centred where the source was when it sent that crest. Look at the right triangle of the largest circle: the side $vt$, the side $v_\mathrm{src}t$, and the angle $\theta_\mathrm{M}$ at the source.
:::

::: example ex:wsp-mach-two (A jet at Mach 2)
A jet flies at Mach 2 in air with $v = \qty{343}{m/s}$, so $v_\mathrm{src} = \qty{686}{m/s}$. Find the half angle of its Mach cone.

*Solution.* By @eq:wsp-mach-angle,

$$ \theta_\mathrm{M} = \arcsin\frac{v}{v_\mathrm{src}} = \qty{30.0}{\degree}. $$

*Check.* At Mach 1 the formula gives $90^\circ$: the cone opens into a plane at right angles to the motion, and the crests pile up directly in front of the source. At higher Mach numbers the angle shrinks toward zero.
:::

On the ground, the cone of a jet sweeps over the land behind the jet. A listener hears a [sonic boom]{.idx} when the cone passes over, at any time while the jet flies faster than sound, and not only at the moment it passes the speed of sound. The crack of a [whip]{.idx key="whip, crack of"} and the snap of a bullet are small shock cones. The V of the wake behind a boat looks like a Mach cone, but it is not one. Water waves are dispersive, as @sec:dsp-kelvin shows, and the wake of a ship keeps the same angle at each speed. A charged particle that moves through water faster than light moves in water makes a cone of blue light, the [Cherenkov light]{.idx key="Cherenkov radiation"}, as Volume E3 tells.

## The Doppler effect of light {#sec:wsp-light-doppler}

Light also shows a Doppler effect. Its formula is not @eq:wsp-doppler, because light has no medium (@sec:wsp-medium-frame), but for small speeds the shift is the same to first order. Volume E3 uses it, and Volume R1 derives it. A [radar gun]{.idx} measures the speed of a car from the shift of the radio waves that the car reflects. Astronomers measure the speed of a star along the line of sight from the shift of the lines in its spectrum. The light of far galaxies is shifted to lower frequencies, the first sign that the universe expands.

Doppler's own example was wrong. He thought that the colours of double stars came from their motion. But the stars move at tens of kilometres per second, so $u/c$ is about $10^{-4}$, far too small to change a colour that the eye sees. And the shift moves the whole spectrum, the infrared and the ultraviolet included, so a white star stays white. The idea was right for sound and, as the spectroscope showed a few decades later, for light.

::: check chk:wsp-doppler
1. A source of $\qty{500}{Hz}$ moves toward you at $v/10$. What do you hear? What do you hear if you move toward the source at $v/10$ instead?
2. The wind blows from a siren to you at $\qty{15}{m/s}$. Both of you stand still. Is there a Doppler shift?
3. A car comes toward you at a steady speed from far away. Does the pitch of its horn rise as it comes nearer?
4. Find the half angle of the Mach cone of a jet at Mach 1.2.
:::
