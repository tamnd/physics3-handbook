---
title: Impulse response
---

What does the glass do in the second after the tap? The tap is over before the glass has moved, so the glass rings on its own. This section finds that ring for one mode of the glass, the answer to a single kick. It then builds the answer to any force from rows of kicks, and shows why the ring holds the whole behaviour of the glass.

## The kicked oscillator

Model one mode of the glass as a damped oscillator (M2, Chapter 2). It has the mass $m$, the angular frequency $\omega_0$ and the quality factor $Q$:
$$ m\ddot{x} + 2m\gamma\dot{x} + m\omega_0^2 x = F(t) , \qquad \gamma = \frac{\omega_0}{2Q} . $$ {#eq:dlt-oscillator}
Let the force be a kick $J\,\delta(t)$, with the oscillator at rest before it. Integrate the equation over a short interval round $t = 0$. The position and the velocity stay finite, so the last two terms on the left give integrals that shrink with the interval. The first term gives the jump of $m\dot{x}$, and the right side gives $J$:
$$ x(0^+) = 0 , \qquad \dot{x}(0^+) = \frac{J}{m} . $$ {#eq:dlt-jump}
The kick does not move the mass, but it sets it going, as the impulse of M1 says. After the kick the force is zero, and the oscillator rings freely from these two starting values (@fig:dlt-kicked).

The free motion that starts at $x = 0$ with the velocity $J/m$ is a damped sine. The answer to the unit kick $\delta(t)$ is the **impulse response**
$$ h(t) = \Theta(t)\,\frac{e^{-\gamma t}\sin\omega_\mathrm{d}t}{m\,\omega_\mathrm{d}} , \qquad \omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} , $$ {#eq:dlt-impulse-response}
where the step $\Theta(t)$ says that nothing happens before the kick. A kick of the impulse $J$ gives $J\,h(t)$. The units of $h$ are metres per newton second, a displacement for each unit of impulse.

::: example ex:dlt-kick-ring (The ring after a kick)
A model mode has $f_0 = \qty{880}{Hz}$, $Q = 50$ and the mass $m = \qty{0.10}{kg}$. The kick of @ex:dlt-tap, $J = \qty{0.010}{N s}$, starts it from rest. Find the speed after the kick and the first amplitude. In what time does the amplitude fall by $e$, and how many cycles fit in it?

*Estimate.* The speed is $J/m = \qty{0.1}{m/s}$. The mass then swings out to about $v/\omega_0 = 0.1/5500$ metres, near \qty{20}{\mu m}. A mode with $Q = 50$ rings for some tens of cycles.

*Solution.* The angular frequency is $\omega_0 = 2\pi\times\qty{880}{Hz} = \qty{5529.2}{rad/s}$, and $\gamma = \omega_0/2Q = \qty{55.292}{s^{-1}}$. Since $\omega_\mathrm{d} = \omega_0\sqrt{1 - 1/4Q^2}$, the ring is slower than $\omega_0$ by one part in $20\,000$, at \qty{879.956}{Hz}. By @eq:dlt-jump the speed after the kick is $J/m = \qty{0.100}{m/s}$. The first amplitude is $J/m\omega_\mathrm{d} = \qty{18.087}{\mu m}$. The amplitude falls by $e$ in $1/\gamma = 2Q/\omega_0 = \qty{18.086}{ms}$, which holds $f_0/\gamma = Q/\pi = 15.9$ cycles. It falls to $1\,\%$ in $(\ln 100)/\gamma = \qty{83.29}{ms}$.

*Check.* The units of $J/m\omega_\mathrm{d}$ are \unit{N s} over \unit{kg/s}, which is metres. The glass of the opening rings for \qty{0.40}{s}, 22 times longer, so its mode has $Q = \omega_0\times\qty{0.40}{s}/2 = 1106$.
:::

::: figure fig:dlt-kicked {fig=f4-04-kicked width=1}
The kicked oscillator of @ex:dlt-kick-ring. (a) The velocity in the first \qty{0.6}{ms}, for half-sine pushes of the impulse \qty{0.010}{N s} that last \qty{0.30}{ms} (dashed) and \qty{0.10}{ms} (dotted). The kick (accent) makes it jump to \qty{0.100}{m/s} at once. (b) The ring $J\,h(t)$ in micrometres over \qty{50}{ms}, with the first amplitude \qty{18.087}{\mu m} and the envelope $\pm\qty{18.087}{\mu m}\,e^{-\gamma t}$ (dashed).
:::

The kick is a model of a push that is short next to the period. For the lead tap of @ex:dlt-click, the two rings differ by less than $1\,\%$ (@exr:dlt-half-sine-ring).

## Any force as a row of kicks

Why does one ring tell the whole story? The sifting rule writes any force as a sum of kicks:
$$ F(t) = \int_{-\infty}^{\infty} F(t')\,\delta(t - t')\,\mathrm{d}t' . $$
The slice of the force between $t'$ and $t' + \mathrm{d}t'$ is a kick of the impulse $F(t')\,\mathrm{d}t'$ at the time $t'$. The oscillator is linear, so its answers add, and each kick starts its own ring $h(t - t')$. The sum of the rings is
$$ x(t) = \int_{-\infty}^{\infty} h(t - t')\,F(t')\,\mathrm{d}t' = \int_{-\infty}^{t} h(t - t')\,F(t')\,\mathrm{d}t' , $$ {#eq:dlt-convolution}
the convolution $h * F$ of Chapter 3. This is the **response by convolution**: once the impulse response is known, it gives the answer to every force. The upper limit $t$ comes from the step in $h$. A kick after the time $t$ has not acted yet, so the answer depends on the past and on nothing later.

@fig:dlt-kicks adds three equal kicks. The second comes one period after the first, in step with the ring, and the swing grows to $1.60$ times the first. The third comes a period and a half later, against the motion, and leaves only $0.082$ of one ring. A continuous force is a dense row of such kicks, and @eq:dlt-convolution is their sum.

::: figure fig:dlt-kicks {fig=f4-04-kicks width=1 interactive=kicks}
Kicks add. An oscillator with $Q = 10$ gets three equal kicks, at $t = 0$, $T_0$ and $2.5\,T_0$, with $T_0 = 2\pi/\omega_0$. (a) The kicks (arrows) and the ring that each starts, in units of $J/m\omega_\mathrm{d}$, in the colours of their kicks. (b) Their sum. It reaches $0.926$ before the second kick and $1.601$ after it, and the third kick leaves a ring whose amplitude is $0.082$ at that moment. In the moving figure, the sliders set the times of the second and the third kick, and the sum follows.
:::

::: example ex:dlt-square-push (A steady push of fixed length)
The model mode of @ex:dlt-kick-ring feels a steady force $F_0 = \qty{1.0}{N}$ from $t = 0$ to $t = T$, and none after. How large is the ring after the push, when $T$ is half a period and when it is a whole period?

*Estimate.* A steady force moves the centre of the swing to $F_0/k$, with $k = m\omega_0^2$. Starting at rest from $0$, the mass swings about that centre between $0$ and $2F_0/k$. After half a period it is at $2F_0/k$ and at rest, and when the force stops it swings about $0$ with the amplitude $2F_0/k$. After a whole period it is back at $0$ and at rest, and there is almost no ring.

*Solution.* By @eq:dlt-convolution the push gives $x(t) = F_0[s(t) - s(t - T)]$, where $s$ is the running integral of $h$, the answer to a unit step of force:
$$ s(t) = \frac{1}{m\omega_0^2}\left[1 - e^{-\gamma t}\left(\cos\omega_\mathrm{d}t + \frac{\gamma}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\right)\right] \qquad (t > 0) . $$
After the push the two damped waves join into one ring. Its amplitude at the end of the push is $(F_0/k)\sqrt{1 + \gamma^2/\omega_\mathrm{d}^2}\,\lvert e^{(-\gamma + i\omega_\mathrm{d})T} - 1\rvert$. With $F_0/k = \qty{0.32710}{\mu m}$ and the half period $T = \pi/\omega_\mathrm{d}$, this is $(1 + e^{-\gamma T})\,F_0/k$ to five figures, $1.969\,F_0/k = \qty{0.6441}{\mu m}$. For the whole period it is $(1 - e^{-\gamma T})\,F_0/k = 0.0609\,F_0/k = \qty{0.01992}{\mu m}$, 32 times smaller.

*Check.* The estimate gives $2F_0/k$ and $0$, and the damping makes the small differences. The transform agrees too. For light damping the ring after a push has about the amplitude $\lvert\tilde{F}(\omega_0)\rvert/m\omega_0$. The rectangle has $\lvert\tilde{F}(\omega_0)\rvert = 2F_0\lvert\sin(\omega_0 T/2)\rvert/\omega_0$, which is $2F_0/\omega_0$ for half a period and $0$ for a whole one (@fig:dlt-square-push).
:::

::: figure fig:dlt-square-push {fig=f4-04-square-push width=1}
The answer to a steady push of \qty{1.0}{N} on the mode of @ex:dlt-kick-ring, in micrometres against the time in milliseconds. (a) The push lasts half a period, \qty{0.568}{ms} (shaded): the mass swings out to \qty{0.644}{\mu m} and keeps ringing with that amplitude. (b) The push lasts a whole period, \qty{1.136}{ms}: the mass comes back to rest, and the ring that is left is \qty{0.020}{\mu m}. The dashed line is the centre $F_0/k = \qty{0.327}{\mu m}$ while the force acts.
:::

## The ring and its spectrum

What decides which notes a tap brings out? The convolution rule @eq:ftr-convolution-rule turns @eq:dlt-convolution into a product of transforms:
$$ \tilde{x}(\omega) = \tilde{h}(\omega)\,\tilde{F}(\omega) , \qquad \tilde{h}(\omega) = \frac{1}{m\,(\omega_0^2 - \omega^2 + 2i\gamma\omega)} . $$ {#eq:dlt-transfer}
The factor $\tilde{h}$, the transform of the impulse response, is the transfer function of the oscillator. It peaks near $\omega_0$ at the height $Q/m\omega_0^2$, and its square falls to half within $\pm\gamma$ of the peak. For the mode of @ex:dlt-kick-ring the peak is \qty{16.35}{\mu m/N} high and \qty{17.6}{Hz} wide.

A kick has the flat spectrum $J$, so the ring after a kick has the spectrum $J\,\tilde{h}$, the resonance curve of the mode. A glass has many modes, and the ring after a click holds a peak for each, at its own frequency and with its own width. The tap does not choose those frequencies. It sets only their weights, through $\tilde{F}$ at each frequency and through the place where it strikes. A tap with the rubber end, \qty{1.0}{ms} long, gives $0.443$ of $J$ at \qty{880}{Hz} but $0.0275$ at \qty{2311}{Hz}. The lead tip gives $0.993$ and $0.951$. So the soft tap leaves the higher mode almost silent, and the glass sounds dull. The lab of @sec:dlt-tap-lab reads the frequencies and the decay times of a real glass from its ring.

::: check chk:dlt-response
1. An oscillator of \qty{0.20}{kg} at rest gets the kick \qty{0.050}{N s}. What are its position and its velocity right after the kick?
2. Why is the upper limit of @eq:dlt-convolution the time $t$ and not $+\infty$?
3. Two equal kicks reach a lightly damped mode half a period apart. What ring is left?
:::
