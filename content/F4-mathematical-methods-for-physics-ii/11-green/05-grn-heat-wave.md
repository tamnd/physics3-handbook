---
title: Spreading and travelling
---

So far a load sat at one place and stayed, as on the cord, or acted at one moment on one mass, as in the car. Now take a load that is both: a touch at one point at one moment. A soldering iron dabbed on a copper rod and a balloon popped in a room are such loads. The answer to each is a Green's function in space and time together. For heat it is the kernel of Chapter 6, switched on at the moment of the touch. For waves it is new, and it has a shape that the heat kernel lacks: an edge that moves at the speed $c$.

## A touch of heat

A rod of the cross-section $A$ has the density $\rho$, the specific heat $c_p$ and the conductivity $k$. A source puts in the heat $q(x, t)$, in watts per metre of rod. The heat equation @eq:pde-heat with this source reads
$$ \rho c_pA\,\frac{\partial T}{\partial t} - kA\,\frac{\partial^2 T}{\partial x^2} = q(x, t) . $$
Its Green's function is the rise of the temperature when one joule goes in at the point $x'$ at the moment $t'$. Until $t'$ nothing happens. After $t'$ the joule spreads as the point release of @eq:pde-kernel, with $D = k/(\rho c_p)$, and the rod holds it in $\rho c_pA$ joules per kelvin and metre:
$$ G(x, t; x', t') = \frac{\Theta(t - t')}{\rho c_pA\,\sqrt{4\pi D(t - t')}}\,\exp\!\left(-\frac{(x - x')^2}{4D(t - t')}\right) . $$ {#eq:grn-heat}
The temperature under any source is the sum of such answers, one for each place and each moment,
$$ T(x, t) = \int_{-\infty}^{t}\!\int_{-\infty}^{\infty} G(x, t; x', t')\,q(x', t')\,\mathrm{d}x'\,\mathrm{d}t' . $$ {#eq:grn-heat-response}
The time works as in the car: $G$ is zero before the touch, and so the integral over $t'$ stops at the moment $t$. The place works as on an endless cord, with no ends to fix. Like the oscillator, the rod is the same at every moment and, with no ends, at every place, so $G$ depends only on $x - x'$ and $t - t'$.

::: example ex:grn-iron (A soldering iron on a copper rod)
A soldering iron touches a copper rod \qty{4.0}{mm} across, for a moment, at its middle, and puts in $Q = \qty{10}{J}$. Two thin sensors sit on the rod at \qty{3}{cm} and \qty{6}{cm} from the touch. When does each get warmest, and by how much? Copper has $k = \qty{401}{W/(m.K)}$, $\rho = \qty{8960}{kg/m^3}$ and $c_p = \qty{385}{J/(kg.K)}$ [@haynes2016].

*Estimate.* The diffusivity is $D = k/(\rho c_p) = \qty{1.16e-4}{m^2/s}$. Heat reaches a distance $x$ in a time of about $x^2/D$, by @eq:pde-scaling: \qty{8}{s} for \qty{3}{cm}. By then the \qty{10}{J} are spread over a few centimetres each way. The rod holds $\rho c_pA = \qty{43.3}{J/(K.m)}$, so \qty{10}{J} on \qty{6}{cm} of rod would warm it by \qty{3.8}{K}. Expect a rise of a kelvin or two after some seconds.

*Solution.* The touch is $q = Q\,\delta(x)\,\delta(t)$, so @eq:grn-heat-response gives $T = Q\,G(x, t; 0, 0)$. At a fixed sensor $x$ the rise has a factor $t^{-1/2}$, which falls, and a factor $e^{-x^2/(4Dt)}$, which grows. Set the derivative of the logarithm to zero, $-1/(2t) + x^2/(4Dt^2) = 0$. The sensor is warmest at the time $t_\mathrm{p}$, where
$$ t_\mathrm{p} = \frac{x^2}{2D} , \qquad T_\mathrm{p} = \frac{Q}{\rho c_pA\;x\,\sqrt{2\pi e}} . $$ {#eq:grn-heat-peak}
At \qty{3}{cm} this is $t_\mathrm{p} = \qty{3.87}{s}$ and $T_\mathrm{p} = \qty{1.86}{K}$. At \qty{6}{cm} it is $t_\mathrm{p} = \qty{15.5}{s}$ and $T_\mathrm{p} = \qty{0.93}{K}$. Twice the distance means four times the wait and half the rise.

*Check.* The heat stays in the rod: the area under $\rho c_pA\,T$ along the rod is $Q$ at every moment, since the kernel has the area $1$. The units of $T_\mathrm{p}$ are \unit{J} over $\unit{J/(K.m)}\times\unit{m}$, a kelvin. The rod also loses heat from its surface, which the model leaves out. With $h = \qty{10}{W/(m^2 K)}$ for still air, the loss is $h\pi d/(\rho c_pA) = \qty{0.0029}{s^{-1}}$ of the rise, about \qty{3}{\%} in ten seconds. That lowers the second peak by a few per cent and the first by about one.
:::

::: figure fig:grn-iron {fig=f4-11-iron width=1}
The rod of @ex:grn-iron after a touch of \qty{10}{J} at $x = 0$ and $t = 0$. (a) The rise along the rod after \qty{1}{s}, \qty{4}{s} (accent) and \qty{16}{s}. The peak falls from \qty{6.04}{K} to \qty{3.02}{K} and \qty{1.51}{K}, halving each time the time grows fourfold. (b) The rise at the sensors at \qty{3}{cm} (accent) and \qty{6}{cm} against the time. They are warmest at \qty{3.87}{s} and \qty{15.5}{s}, by \qty{1.86}{K} and \qty{0.93}{K} (dots).
:::

When does the sensor at \qty{6}{cm} first feel the touch? The answer of the model is at once. After \qty{1}{s} it has risen by \qty{0.0026}{K}, a third of a per cent of its peak, and it reaches half its peak at \qty{4.2}{s}. So there is no moment of arrival, only a rise that is far too small to read at first and then grows (@sec:pde-spreading). The peak time $x^2/(2D)$ is not the time a front takes to get there. Heat has no front.

## A flick on the cord

Now flick the cord of @fig:grn-opening, sideways and sharply, at one point. Its motion obeys the wave equation @eq:pde-wave with a force $f(x, t)$ per metre:
$$ \mu\,\frac{\partial^2 u}{\partial t^2} - F_\mathrm{T}\,\frac{\partial^2 u}{\partial x^2} = f(x, t) , \qquad c = \sqrt{F_\mathrm{T}/\mu} . $$
The Green's function is the motion after an impulse of \qty{1}{N s} at $x'$ at the moment $t'$, on a cord too long for its ends to matter yet. The impulse leaves the cord straight and gives the point $x'$ the velocity $\delta(x - x')/\mu$. d'Alembert's solution @eq:pde-dalembert with this velocity is $1/(2\mu c)$ wherever $\lvert x - x'\rvert < c(t - t')$, and zero elsewhere:
$$ G(x, t; x', t') = \frac{1}{2\mu c}\,\Theta\bigl(c(t - t') - \lvert x - x'\rvert\bigr) . $$ {#eq:grn-wave-1d}
The flicked point jumps aside, and the cord follows it in a flat step whose two edges run away at the speed $c$. Outside the edges nothing has moved. The region where $G$ is not zero, $\lvert x - x'\rvert < c(t - t')$, is a wedge in the plane of $x$ and $t$ with its tip at the flick. It is the light cone of the flick, named after light, the fastest signal of all.

The cord of the opening is \qty{1.20}{m} long and weighs \qty{7.2}{g}, so $\mu = \qty{6.0}{g/m}$. At the tension \qty{6.0}{N} its waves run at $c = \sqrt{\qty{6.0}{N}/(\qty{0.0060}{kg/m})} = \qty{31.6}{m/s}$. A flick with the impulse $J = \qty{2.0}{mN s}$ at \qty{30}{cm} raises a step $J/(2\mu c) = \qty{5.27}{mm}$ high. Its left edge reaches the left post after $\qty{0.30}{m}/c = \qty{9.5}{ms}$, and its right edge the right post after \qty{28.5}{ms} (@fig:grn-flick). Up to \qty{9.5}{ms} the posts do not matter, and @eq:grn-wave-1d is the whole answer. After that each post sends the edge back. An image of the flick behind the post, with the opposite sign, gives the reflection, as the image charge did for the sheet (@exr:grn-flick).

::: figure fig:grn-flick {fig=f4-11-flick width=1}
A flick of \qty{2.0}{mN s} at \qty{30}{cm} on the cord of @fig:grn-opening, with $c = \qty{31.6}{m/s}$. (a) The cord at \qty{3}{ms}, \qty{6}{ms} and \qty{9}{ms}: a flat step \qty{5.27}{mm} high, whose edges run apart at the speed $c$. (b) The plane of $x$ and $t$. The cord has left its place only inside the wedge $\lvert x - x'\rvert < ct$ (shaded), the light cone of the flick. Its edges reach the left post at \qty{9.5}{ms} and the right post at \qty{28.5}{ms}.
:::

## A pop in a room

In space a sudden source sends out sound. The pressure obeys the wave equation in three dimensions, with $c = \qty{343}{m/s}$ in air at \qty{20}{°C}. Write it with a source as the Poisson equation was written, with a minus sign on $\nabla^2$. Its Green's function, the answer to a source at $\mathbf{r}'$ at the moment $t'$, is
$$ \frac{1}{c^2}\frac{\partial^2 G}{\partial t^2} - \nabla^2 G = \delta^3(\mathbf{r} - \mathbf{r}')\,\delta(t - t') , \qquad G = \frac{\delta\bigl(t - t' - R/c\bigr)}{4\pi R} , \quad R = \lvert\mathbf{r} - \mathbf{r}'\rvert . $$ {#eq:grn-retarded}
This is the retarded Green's function of the wave equation. It says three things. The sound at $\mathbf{r}$ is heard at the single moment $t' + R/c$, late by the time sound needs for the distance $R$. It is a sharp click, as sharp as the source, and behind the click the air is still again. And its size falls as $1/R$. A source that stays on adds up clicks from every moment: integrate $G$ over $t'$, and the delta leaves $1/(4\pi R)$, the Green's function @eq:grn-poisson-green of the Poisson equation. A steady source has had time to fill all space, and the delay no longer shows.

The click with silence behind it is a gift of three dimensions. On the cord the step stays after the edge has passed. In space a click stays a click, so that one word does not smear into the next, and two listeners at different distances hear the same sound at different times [@pierce2019].

::: example ex:grn-pop (Two phones hear a balloon)
A balloon pops in a hall. One phone lies \qty{2.0}{m} from it and another \qty{5.0}{m} from it. Both record the sound. When does the pop reach each phone, how far apart are the two arrivals, and how much weaker is the far one?

*Estimate.* Sound covers about \qty{1}{m} in \qty{3}{ms}. So the near phone hears the pop about \qty{6}{ms} after it, the far one about \qty{15}{ms} after it, and the gap is about \qty{9}{ms}. The far phone is two and a half times as far away, so the pop there is weaker by about that factor.

*Solution.* A pop is a source short beside the times here, at $\mathbf{r}' = 0$ and $t' = 0$, so the pressure is its strength times $G$ of @eq:grn-retarded. The delta fires at $t = R/c$:
$$ t_1 = \frac{\qty{2.0}{m}}{\qty{343}{m/s}} = \qty{5.83}{ms} , \qquad t_2 = \frac{\qty{5.0}{m}}{\qty{343}{m/s}} = \qty{14.58}{ms} . $$
The arrivals are \qty{8.75}{ms} apart. The far pulse has the same shape and $2.0/5.0 = 0.40$ of the height, so it is weaker by $20\log_{10}2.5 = 7.96$ decibels, or about $8$ decibels.

*Check.* The gap does not need the moment of the pop, which neither phone knows: $\qty{3.0}{m}/\qty{343}{m/s} = \qty{8.75}{ms}$. A phone records \num{48000} samples a second, so the gap is read to about \qty{0.02}{ms}, and $c$ to a fraction of a per cent if the distances are known to a centimetre. The walls and the floor send echoes, which come later, along longer paths. Each echo is the click of an image of the balloon behind the wall (@exr:grn-pop-wall).
:::

::: figure fig:grn-pop {fig=f4-11-pop width=1 interactive=grn-retard}
The pop of @ex:grn-pop. (a) The plane of the distance $r$ and the time $t$. The sound of the pop lies on the line $r = ct$, the edge of its light cone. It meets the phones at \qty{2.0}{m} and \qty{5.0}{m} at \qty{5.83}{ms} and \qty{14.58}{ms} (dots). (b) The pressure at the two phones against the time, in units of the near one. The same short pulse arrives \qty{8.75}{ms} later at the far phone, with $0.40$ of the height. In the moving figure, the slider sets the time from \qty{1}{ms} to \qty{20}{ms}, and the sound is a thin shell at $r = ct$ whose height falls as $1/r$.
:::

## Inside and outside the cone

Put the three Green's functions of this section side by side. Each is zero before its source, as the causal $G$ of the oscillator was. The heat kernel is not zero anywhere after the touch, so a little heat is everywhere at once. The two wave Green's functions are zero outside the light cone, $\lvert\mathbf{r} - \mathbf{r}'\rvert > c(t - t')$: no part of the answer gets ahead of the speed $c$. On the cord the answer fills the inside of the cone. In space it sits only on the edge of the cone. The cone is why a wave can carry a signal that arrives at a definite time, and heat cannot.

::: check chk:grn-heat-wave
1. In @ex:grn-iron a third sensor sits at \qty{12}{cm}. When is it warmest, and by how much?
2. Why is the step on the cord of @eq:grn-wave-1d flat, while the sound of a pop in @eq:grn-retarded is a short pulse?
3. Lightning strikes, and its thunder comes \qty{3.0}{s} after the flash. How far away was the strike?
:::
