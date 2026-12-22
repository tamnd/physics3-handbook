---
title: Resonance in use and in failure
---

When a washing machine starts to spin, it often shudders for a few seconds and then runs smoothly at full speed. On its way it has passed through a resonance. Many machines have a driven oscillator inside: some use its resonance, some must avoid it, and some must survive it. In this section we apply @eq:rsn-scaled and its relatives to a seismometer, a quartz watch, the mount of a washing machine and a tall building. Then we come back to the two bridges of @sec:rsn-bridges with the fourth question still open: what if the force depends on the motion itself?

## The seismometer

A [seismometer]{.idx} is a mass on a spring and a dashpot in a case that is fixed to the ground, as in @fig:rsn-seismometer (a). When the ground shakes, $x_\mathrm{g} = X_\mathrm{g}\cos\omega t$, the case moves with it, and the mass lags behind. Let $z$ be the position of the mass relative to the case. The spring and the dashpot act on $z$ only, and the mass has the acceleration $\ddot{x}_\mathrm{g} + \ddot{z}$ in space. So Newton's second law gives
$$ m\ddot{z} + b\dot{z} + kz = -m\ddot{x}_\mathrm{g} = m\omega^2X_\mathrm{g}\cos\omega t . $$
This is @eq:rsn-equation with the force amplitude $F_0 = m\omega^2X_\mathrm{g}$. The shaking ground acts on the mass as a drive. By @eq:rsn-scaled, with $F_0/k = u^2X_\mathrm{g}$, the motion in the case has the amplitude
$$ \frac{Z}{X_\mathrm{g}} = \frac{u^2}{\sqrt{(1 - u^2)^2 + u^2/Q^2}} . $$ {#eq:rsn-seismometer}

The same instrument measures two different things on the two sides of its resonance, as @fig:rsn-seismometer (b) shows. Far above resonance, $u \gg 1$, the ratio goes to 1. The mass stays still in space while the case moves around it, so $z$ records the displacement of the ground. Far below resonance, $u \ll 1$, the ratio is $u^2$, and $Z = \omega^2X_\mathrm{g}/\omega_0^2$. That is the acceleration of the ground divided by $\omega_0^2$, so the instrument is an [accelerometer]{.idx}. Near $u = 1$ the reading depends on $Q$, and a sharp peak would spoil both uses. So seismometers are often damped to $Q \approx 0.7$, close to critical damping. With $Q = 0.71$, @eq:rsn-seismometer gives $0.243$ at $u = 0.5$, against $u^2 = 0.25$. It gives 0.972 at $u = 2$ and 0.9995 at $u = 5$, so the response is flat on both sides to within 3 %.

::: figure fig:rsn-seismometer {fig=m2-03-seismometer width=1}
A seismometer. (a) The model: a mass $m$ on a spring $k$ and a dashpot $b$ in a case fixed to the ground. The ground moves by $x_\mathrm{g}$, and $z$ is the motion of the mass relative to the case. (b) $Z/X_\mathrm{g}$ from @eq:rsn-seismometer on logarithmic scales, for $Q = 0.71$, 2 and 10. Below resonance the curves follow $u^2$ (dashed), and $z$ measures the acceleration of the ground. Above resonance they go to 1, and $z$ measures its displacement.
:::

A long-period seismometer for distant earthquakes has a soft spring, so that $f_0$ lies below the frequencies of the waves it must record. The [accelerometer in a phone]{.idx key="accelerometer!in a phone"} works on the other side. Its moving mass is a tiny comb of silicon on silicon springs, with $f_0$ of some kilohertz. Below its resonance it bends by $a/\omega_0^2$. With $f_0 = \qty{2}{kHz}$, an acceleration of $\qty{1}{m/s^2}$ moves the comb by $\qty{1}{m/s^2}/(2\pi\times\qty{2}{kHz})^2 = \qty{6.3}{nm}$, and $\const{g}$ moves it by $\qty{62}{nm}$. The chip measures these small motions through the change of the capacitance between the comb and fixed plates.

## The quartz watch

The fork of @ex:rsn-quartz is part of a loop. A circuit amplifies the current from the fork and drives the fork with it again. The loop runs at the frequency where the lag of the fork has the value the circuit needs, near $\pi/2$. Near resonance, with $u = 1 + \epsilon$ and $\epsilon$ small, @eq:rsn-lag gives $\tan\delta \approx -1/(2Q\epsilon)$, and so
$$ \delta \approx \frac{\pi}{2} + 2Q(u - 1) . $$ {#eq:rsn-quartz-phase}
The lag turns by $\pi/2$, from 45° to 135°, across the band of width $1/Q$ around $u = 1$. A small error in the phase of the circuit therefore moves the frequency only a little. For the fork in its can, with $Q = 2.7\times10^4$, a phase error of $\qty{0.01}{rad}$ shifts the frequency by the fraction $0.01/(2\times2.7\times10^4) = 1.85\times10^{-7}$. That is $\qty{0.0061}{Hz}$ of $\qty{32768}{Hz}$. In a month of $\qty{2.59e6}{s}$ the watch gains or loses $1.85\times10^{-7}\times\qty{2.59e6}{s} = \qty{0.48}{s}$. In room air, with $Q = 7600$, the same error would cost $\qty{1.7}{s}$ a month. The high $Q$ makes the watch good, because the faults of the circuit then hardly change the frequency.

## Keeping a vibration out

A machine that shakes, such as a washing machine, a fan or a pump, stands on [soft mounts]{.idx key="vibration isolation"} so that its shaking does not reach the floor. Model the machine as a mass $m$ on a spring $k$ and a dashpot $b$, driven by its own force $F_0\cos\omega t$. The floor feels the force of the spring and the dashpot, $kx + b\dot{x}$. Its amplitude is $\sqrt{k^2 + b^2\omega^2}$ times the amplitude $A$ of the machine, that is $kA\sqrt{1 + u^2/Q^2}$. With @eq:rsn-scaled for $A$, the fraction of the force that reaches the floor, the [transmissibility]{.idx}, is
$$ T = \frac{\sqrt{1 + u^2/Q^2}}{\sqrt{(1 - u^2)^2 + u^2/Q^2}} . $$ {#eq:rsn-transmissibility}
The same ratio gives the motion of an instrument on soft mounts over the motion of a shaking floor.

@fig:rsn-transmissibility shows $T$ for four values of $Q$. Every curve passes through $T = 1$ at $u = \sqrt2$, because there $(1 - u^2)^2 = 1$ and the top and the bottom of @eq:rsn-transmissibility are equal. Below $\sqrt2$ the mount passes on more than the machine makes, up to $T \approx Q$ at resonance. Above $\sqrt2$ the mount isolates, and $T$ falls as $1/u^2$ for weak damping. There the damping does harm. For $u \gg 1$ the dashpot by itself passes on the force $b\omega A$, which falls only as $1/u$. At $u = 3$, @eq:rsn-transmissibility gives $T = 0.370$ for $Q = 1$ and 0.130 for $Q = 10$. So the designer puts $f_0$ well below the running frequency, with a soft spring, and uses only as much damping as the machine needs to pass through the resonance when it starts.

::: figure fig:rsn-transmissibility {fig=m2-03-transmissibility width=1}
The transmissibility $T$ of a mount, @eq:rsn-transmissibility, on a logarithmic scale, against $u = \omega/\omega_0$ for $Q = 1$, 2, 5 and 10. All curves pass through $T = 1$ at $u = \sqrt2$. Above it (shaded) the mount isolates, and the curves with more damping lie higher.
:::

::: example ex:rsn-washing-machine (The mount of a washing machine)
The drum, the tub and the wet clothes of a washing machine have the mass $m = \qty{80}{kg}$ on springs and dampers. The drum spins at 1200 turns a minute, $\qty{20}{Hz}$. The designer wants $f_0 = \qty{4}{Hz}$, so $u = 5$. Find the stiffness, the sag of the springs under the weight, and the fraction of the shaking that reaches the floor for $Q = 5$. A lump of wet cloth, of mass $m_\mathrm{l} = \qty{0.5}{kg}$, sits $\qty{0.25}{m}$ from the axis. What force does the floor feel?

The stiffness is $k = m(2\pi f_0)^2 = \qty{80}{kg}\times(2\pi\times\qty{4}{Hz})^2 = \qty{5.05e4}{N/m}$. The weight $m\const{g}$ makes the springs sag by $m\const{g}/k = \qty{1.55}{cm}$. By @eq:rsn-transmissibility with $u = 5$ and $Q = 5$,
$$ T = \frac{\sqrt{1 + 1}}{\sqrt{24^2 + 1}} = 0.0589 . $$
With no damping $T$ would be $1/(u^2 - 1) = 0.0417$, and with $Q = 1$ it would be 0.208. The lump turns on a circle of radius $d = \qty{0.25}{m}$ and pulls on the drum with the force $m_\mathrm{l}d\omega^2 = \qty{0.5}{kg}\times\qty{0.25}{m}\times(2\pi\times\qty{20}{Hz})^2 = \qty{1970}{N}$. That is two and a half times the weight of the drum, $m\const{g} = \qty{785}{N}$. The floor feels only $0.0589\times\qty{1970}{N} = \qty{116}{N}$. The drum itself moves by $\qty{1970}{N}/(\qty{5.05e4}{N/m}\times\sqrt{24^2 + 1}) = \qty{1.6}{mm}$. On the way up to full speed the drum passes through $\qty{4}{Hz}$. There the force of the lump is $m_\mathrm{l}d\omega_0^2$, and the steady amplitude would be $Q\,m_\mathrm{l}d\omega_0^2/k = Q\,m_\mathrm{l}d/m = 5\times\qty{0.5}{kg}\times\qty{0.25}{m}/\qty{80}{kg} = \qty{7.8}{mm}$. The damping is there to keep this swing small.
:::

## The tuned mass damper

A tall building or a long footbridge has a mode with a high $Q$, and wind or walkers may drive it near resonance. Stiffening the structure is costly. A cheaper cure is a **tuned mass damper**: a small mass $m_\mathrm{d}$ on a spring $k_\mathrm{d}$ and a dashpot $b_\mathrm{d}$, fixed to the structure where its mode moves most. Model the structure as a mass $M$ on a spring $K$ with a weak damping $b$, driven by $F_0\cos\omega t$, as in @fig:rsn-tmd (a). Let $x$ be the position of the structure and $y$ that of the damper. Then
$$ M\ddot{x} + b\dot{x} + Kx = F_0\cos\omega t + k_\mathrm{d}(y - x) + b_\mathrm{d}(\dot{y} - \dot{x}) , \qquad m_\mathrm{d}\ddot{y} = -k_\mathrm{d}(y - x) - b_\mathrm{d}(\dot{y} - \dot{x}) . $$ {#eq:rsn-tmd}
These are two coupled oscillators, the subject of Chapter 4. Here we need only their steady state at the drive frequency.

Take first a damper with no dashpot, tuned to the structure, $k_\mathrm{d}/m_\mathrm{d} = K/M = \omega_0^2$. Put $x = \mathrm{Re}(\tilde{x}e^{i\omega t})$ and $y = \mathrm{Re}(\tilde{y}e^{i\omega t})$. The second equation gives $\tilde{y} = \tilde{x}/(1 - u^2)$. At $u = 1$ this can hold only if $\tilde{x} = 0$. The structure stands still, and the damper swings with $\tilde{y} = -F_0/k_\mathrm{d}$, so its spring pushes on the structure with $-F_0\cos\omega t$ and cancels the drive. Away from $u = 1$, put $\tilde{y}$ into the first equation, with the mass ratio $r = m_\mathrm{d}/M$, so that $k_\mathrm{d} = rK$. With $b = 0$ the amplitude of the structure has no limit where $(1 - u^2)^2 = ru^2$, that is at
$$ u^2 = 1 + \frac{r}{2} \pm \sqrt{r + \frac{r^2}{4}} . $$ {#eq:rsn-tmd-split}
The one resonance has split into two, on either side of $\omega_0$. Their product is $u_+^2u_-^2 = 1$.

@fig:rsn-tmd (b) shows a structure with $Q = 50$ and a damper of $r = 0.02$. With no damper the peak at $u = 1$ is 50 times $F_0/K$ (dotted). The damper with no dashpot (dashed) makes the structure stand still at $u = 1$. But by @eq:rsn-tmd-split it puts new peaks at $u = 0.932$ and 1.073, of heights 53.7 and 46.6, as tall as before. A drive that drifts by 7 % from $\omega_0$ finds one of them. So the damper needs its dashpot, which takes energy out of the motion near both peaks. [Den Hartog]{.idx key="Den Hartog, J. P."} found the best choice [@denhartog1956]. Tune the damper a little low, to $f_0/(1 + r)$, and give it the damping ratio $\sqrt{3r/8(1 + r)^3}$, in the sense of Chapter 2. For $r = 0.02$ these are $0.980\,f_0$ and 0.084. The two peaks are then low and nearly equal, 8.7 and 8.4 times $F_0/K$ (solid). A damper of 2 % of the mass of the structure has cut the largest motion by a factor of nearly 6. The price is the motion of the damper itself, about 45 times $F_0/K$ relative to the structure, so it needs room to swing.

::: figure fig:rsn-tmd {fig=m2-03-tmd width=1}
A tuned mass damper. (a) The model: the structure, a mass $M$ on a spring $K$ and a dashpot $b$, driven by $F_0\cos\omega t$, carries the damper, a mass $m_\mathrm{d}$ on a spring $k_\mathrm{d}$ and a dashpot $b_\mathrm{d}$. (b) The amplitude of the structure in units of $F_0/K$, for $Q = 50$ and $r = 0.02$. The curves show no damper (dotted), a damper tuned to $\omega_0$ with no dashpot (dashed), and the damper of Den Hartog [@denhartog1956] (solid). Its peaks are 8.7 and 8.4.
:::

The tower [Taipei 101]{.idx} in Taiwan, $\qty{508}{m}$ tall, carries a tuned mass damper of $\qty{660}{t}$, the largest of its kind [@chen2016]. The tower sways in its first mode at about $\qty{0.15}{Hz}$. The damper of a tall building is often a mass hung as a pendulum, and a pendulum of that frequency has the length $L = \const{g}/(2\pi f)^2 = \qty{11.0}{m}$, the height of three or four floors. In Typhoon Soudelor on 8 August 2015 the tower and its damper both swayed, and the 90th floor moved by up to $\qty{32.2}{cm}$ east and west and $\qty{44.5}{cm}$ north and south [@chen2016].

## The Millennium Bridge again

The engineers of @sec:rsn-bridges found that a walker on a swaying deck does not push at random. A walker who feels the deck move to the side widens the step to keep balance. The sideways push then follows the motion of the deck, and on the average it is in step with the velocity of the deck. [Dallard]{.idx key="Dallard, Pat"} and coworkers measured this in tests with crowds on the bridge [@dallard2001]. Each walker pushes on the average with the force $b_\mathrm{w}v$, where $v$ is the sideways velocity of the deck under the walker. They found $b_\mathrm{w} \approx \qty{300}{N\,s/m}$ for sway between 0.5 and $\qty{1.0}{Hz}$.

A force in step with the velocity is a drag with the wrong sign. It puts energy into the motion, where a dashpot takes energy out. The deck has a mode with the modal mass $M$ and the damping rate $\gamma$. Spread $N$ walkers along a span whose mode has the shape of half a sine. A walker at a place where the mode moves with the fraction $\phi$ of its largest motion feels the velocity $\phi v$, and drives the mode with the weight $\phi$ again. Over the span the mean of $\phi^2$ is $\tfrac12$. So the walkers add the force $\tfrac12Nb_\mathrm{w}v$ to the mode, and its damping rate becomes
$$ \gamma_\mathrm{eff} = \gamma - \frac{Nb_\mathrm{w}}{2M} . $$ {#eq:rsn-walkers-damping}
When $\gamma_\mathrm{eff}$ is negative, any small sway grows by itself, without any push at the frequency of the mode. That happens above the number
$$ N_\mathrm{L} = \frac{2M\gamma}{b_\mathrm{w}} = \frac{8\pi f M}{b_\mathrm{w}}\,\frac{b}{b_\mathrm{c}} , $$ {#eq:rsn-walkers-limit}
where $\gamma = 2\omega_0(b/b_\mathrm{c}) = 4\pi f(b/b_\mathrm{c})$. This is the formula of Dallard and coworkers for the limiting number of walkers [@dallard2001].

::: example ex:rsn-walkers (How many walkers make the north span sway?)
The first sideways mode of the north span, NL1, has $f = \qty{1.03}{Hz}$ and the modal mass $M = \qty{113}{t}$ from the analysis of the engineers. Its damping ratio is $b/b_\mathrm{c} = 0.007$ [@dallard2001]. With $b_\mathrm{w} = \qty{300}{N\,s/m}$, how many walkers start a sway?

The damping rate is $\gamma = 4\pi f(b/b_\mathrm{c}) = 4\pi\times\qty{1.03}{Hz}\times0.007 = \qty{0.0906}{1/s}$, that is $Q = 71$. By @eq:rsn-walkers-limit,
$$ N_\mathrm{L} = \frac{2\times\qty{1.13e5}{kg}\times\qty{0.0906}{1/s}}{\qty{300}{N\,s/m}} = 68 . $$
In a test on this span in December 2000, the sway grew suddenly when about 165 people walked on it [@strogatz2005; @belykh2017]. The formula gives fewer walkers than the test, so it errs on the safe side, as the engineers wanted. With 1.7 people per square metre, walking is already hard, and on the 81 m by 4 m of the north span that is 550 people, eight times $N_\mathrm{L}$.
:::

@fig:rsn-millennium applies @eq:rsn-walkers-damping to three sideways modes. It uses the frequencies and the modal masses that the engineers measured, from the data set `millennium-bridge`, with $b/b_\mathrm{c} = 0.007$. The first mode of the central span, CL1 at $\qty{0.48}{Hz}$ with $M = \qty{128}{t}$, has the lowest limit, $N_\mathrm{L} = 36$. The south span, SL1 at $\qty{0.80}{Hz}$ with $M = \qty{160}{t}$, has $N_\mathrm{L} = 75$. On the opening day there were hundreds of people on each span, so every one of these modes was unstable. The engineers did not stop the walkers. They raised $\gamma$ with viscous dampers and tuned mass dampers, to more than 20 % of critical damping [@dallard2001]. They designed for 2 people per square metre. On the central span of 144 m by 4 m that is 1152 people, and by @eq:rsn-walkers-limit CL1 then needs $b/b_\mathrm{c} = 1152\times\qty{300}{N\,s/m}/(8\pi\times\qty{0.48}{Hz}\times\qty{1.28e5}{kg}) = 0.22$. The dampers were fitted in the second half of 2001 [@dallard2001].

::: figure fig:rsn-millennium {fig=m2-03-millennium width=1}
A model, not a record of sway. The damping ratio $\gamma_\mathrm{eff}/2\omega_0$ of three sideways modes of the Millennium Bridge, by @eq:rsn-walkers-damping, against the number $N$ of walkers on the span. It starts at 0.7 % and falls in a straight line. CL1, SL1 and NL1 cross zero at $N_\mathrm{L} = 36$, 75 and 68. Below zero (shaded) a sway grows by itself. The dashed line marks the onset of sway on the north span in a test with a crowd, at about 165 walkers [@strogatz2005; @belykh2017].
:::

Why should the push follow the velocity of the deck? [Strogatz]{.idx key="Strogatz, Steven H."} and coworkers gave one answer [@strogatz2005]. Each walker has a gait of its own, a little faster or slower than the deck. A swaying deck pulls each walker's step toward the phase of the deck, more strongly the larger the sway. A small crowd on a still deck walks out of step, and its pushes cancel, as in @fig:rsn-walkers (a). Above a critical crowd, the small sway that the crowd makes pulls some walkers into step. Their pushes make the sway larger, which pulls in more walkers. The sway and the locking in step then start suddenly and together, as in @fig:rsn-walkers (b). [Belykh]{.idx key="Belykh, Igor"} and coworkers argued that the sway may start before the walkers lock in step [@belykh2017]. A walker who only widens the step to keep balance already pushes in step with the velocity, out of step with the other walkers. The question is still argued. Both models give the same lesson: a force that depends on the motion can change the damping, and it can make the damping negative.

::: figure fig:rsn-walkers {fig=m2-03-walkers width=1 interactive=rsn-walkers}
The phases of the sideways pushes of 40 walkers as dots on a circle, after the model of Strogatz and coworkers [@strogatz2005]. The arrow is the mean of the unit vectors to the dots. Its length $R$ is 1 when all push in step. (a) A small crowd on a still deck walks out of step: $R = 0.21$. (b) A large crowd on a swaying deck: most walkers are pulled near the phase of the deck, and $R = 0.79$. The numbers only show the idea.
:::

## The Tacoma Narrows bridge again

The wind on the Tacoma Narrows bridge did not swing at the frequency of the twist. As @sec:rsn-bridges found, the vortices came off the deck at about $\qty{1}{Hz}$, five times the twist at $\qty{0.20}{Hz}$ [@billah1991]. The cause was again a force that depends on the motion. When the deck twists, it meets the wind at a changing angle. The force of the wind on the twisted deck lags behind the twist, and a part of it is in step with the velocity of the twist. Like the walkers, the wind adds a [negative damping]{.idx}, and the faster the wind, the more it adds. Engineers call this [flutter]{.idx}. In the wind of about $\qty{70}{km/h}$ on 7 November 1940 the net damping of the twisting mode became negative. From then on, each cycle of the twist took more energy from the steady wind than the deck could lose, and the twist grew until the deck broke [@billah1991]. @fig:rsn-tacoma-modes shows the two motions of that morning.

::: figure fig:rsn-tacoma-modes {fig=m2-03-tacoma-modes width=1}
The two motions of the main span of the Tacoma Narrows bridge on 7 November 1940, side views between the towers, not to scale [@fuller2000]. Top: up and down in nine segments at $\qty{0.60}{Hz}$, in the morning. Bottom: the twist after 10 o'clock, in two segments with a node at mid-span, at $\qty{0.20}{Hz}$. The near edge (solid) rises where the far edge (dashed) falls.
:::

Tacoma was not resonance in the sense of @sec:rsn-response, where a force swings at a frequency of its own. In flutter the steady wind supplies the energy, and the bridge sets the frequency. A bow on a violin string and a wet finger on the rim of a glass work in the same way. Since then, engineers test a model of the deck of a long bridge in a [wind tunnel]{.idx}, so that the wind speed of its flutter lies far above any wind at the site.

## The radio tuner

E1, Chapter 11, drives a coil, a capacitor and a resistor in series with an alternating voltage. Its equation is @eq:rsn-equation, with charge in place of position. A [radio tuner]{.idx} is such a circuit, set to the frequency of one station. A station at $\qty{1}{MHz}$ with a tuner of $Q = 100$ gives the width $\Delta f = f_0/Q = \qty{10}{kHz}$ by @eq:rsn-q-width. That passes one station and rejects the stations $\qty{10}{kHz}$ or more away. By @eq:rsn-width-time the tuner then needs about $1/\Delta f = \qty{0.1}{ms}$ to answer, fast enough for speech and music.

::: check chk:rsn-applications
1. A seismometer has $f_0 = \qty{1.0}{Hz}$ and $Q = 0.71$. Does it record the displacement or the acceleration of a ground motion at $\qty{5}{Hz}$?
2. A pump runs at $\qty{25}{Hz}$ on mounts with $f_0 = \qty{20}{Hz}$. Do the mounts help?
3. A tuned mass damper with no dashpot holds a structure still at $\omega_0$. Why is that not enough?
:::
