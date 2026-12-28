---
title: The least spread, and a beam of molecules
---

Which states are as sharp as the relation allows? The proof has the answer in it, for you know where it loses something. After that we go back to the beam of the opening. Why could it not get thinner? One part of the answer is nature, and the other part is the apparatus.

## Two losses to avoid

In @fig:cmt-proof a state can lose something at two steps. At step 2 it loses nothing if $\lvert f\rangle$ and $\lvert g\rangle$ lie on one line. Then $\lvert g\rangle$ is a number times $\lvert f\rangle$. At step 3 it loses nothing if $z$ has no real part. Now $z = \langle f\vert g\rangle$ is this number times $\langle f\vert f\rangle$, so the number itself must be imaginary. Write it as $i\gamma$, with a real $\gamma$. A state reaches the limit if and only if
$$ \bigl(\hat{B} - \langle B\rangle\bigr)\,\lvert\psi\rangle = i\gamma\,\bigl(\hat{A} - \langle A\rangle\bigr)\,\lvert\psi\rangle . $$ {#eq:cmt-equality}
Compare the lengths of the two sides. They say $\Delta B = |\gamma|\,\Delta A$. So $\gamma$ tells how the state shares the spread between the two quantities.

::: derivation der:cmt-gaussian (The least states of place and momentum)
Take $x$ for $A$ and $p$ for $B$, and let both mean values be zero. Then @eq:cmt-equality is
$$ -i\hbar\,\frac{\mathrm{d}\psi}{\mathrm{d}x} = i\gamma\,x\,\psi , \qquad \text{or} \qquad \psi' = -\frac{\gamma}{\hbar}\,x\,\psi . $$
The slope is $-x$ times the function, up to a factor. You know the solution from the lowest state of the oscillator: $\psi$ is proportional to $e^{-\gamma x^2/2\hbar}$. For a negative $\gamma$ it would grow without end, so $\gamma$ is positive.

The square of $\psi$ is $e^{-\gamma x^2/\hbar}$. Compare it with $e^{-x^2/2s^2}$, the Gaussian with the spread $s$. So $s^2 = \hbar/2\gamma$.

If the means are not zero, the hill stands at $\langle x\rangle$, and it gets the factor $e^{i\langle p\rangle x/\hbar}$, the wave of the mean momentum.
:::

So equality belongs to the Gaussian and to no other shape. Q1 said this in @thm:wpk-heisenberg, and here is the reason. @fig:cmt-least compares it with two states that lose something. The second one has the same hill, but its waves get shorter towards the outside. The hill by itself does not show you this loss. The third one has two hills.

::: figure fig:cmt-least {fig=q2-06-least width=1 interactive=cmt-states}
Three states in units of a length $\ell$. Above is the density of the place with the real part of $\psi$ (thin), below is the density of the momentum in units of $\hbar/\ell$. The bars show twice the spread. (a) A Gaussian. (b) The same hill, but the waves get shorter towards the outside. (c) Two hills. In the moving figure, shape the state yourself and watch the product.
:::

::: example ex:cmt-spin (Two components of a spin)
In Chapter 9 the spin of an electron has three components with the operators $\hat{S}_x = \frac12\hbar\,\hat{B}$, $\hat{S}_y = \frac12\hbar\,\hat{C}$ and $\hat{S}_z = \frac12\hbar\,\hat{A}$. These are the tables of @ex:cmt-crystals. An electron is in the state $(1, 0)$, where $S_z = +\frac12\hbar$ for sure. How sharp are $S_x$ and $S_y$?

*Limit.* As in @eq:cmt-circle you find $[\hat{B}, \hat{C}] = 2i\hat{A}$. So $[\hat{S}_x, \hat{S}_y] = i\hbar\,\hat{S}_z$, and in this state
$$ \Delta S_x\,\Delta S_y \ge \tfrac12\hbar\,|\langle S_z\rangle| = \tfrac14\hbar^2 . $$ {#eq:cmt-spin}

*Spreads.* $\hat{B}$ makes $(0, 1)$ of the state, and $\hat{C}$ makes $(0, i)$. Both arrows lie across the state. So both means are zero, and both spreads are $\frac12\hbar$. The product is $\frac14\hbar^2$, right at the limit.

*Why.* The second arrow is $i$ times the first. This is @eq:cmt-equality with $\gamma = 1$. A spin that points up for sure gives plus or minus with equal chances for every direction at a right angle.
:::

## Squeezed states

Nothing fixes the number $\gamma$. Look at a particle on a spring, with the length $x_0$ of @eq:qho-length. In its lowest state both spreads are equal, if you measure $x$ in units of $x_0$ and $p$ in units of $\hbar/x_0$. Both are 0.71. You can make one of them smaller, and the other one grows. A state in which one of the two spreads is smaller than in the lowest state is called a **squeezed state**. The best ones still have the product $\hbar/2$.

@fig:cmt-squeezed draws a state as a patch in the plane of place and momentum. Its shadow on each axis is twice the spread. For the lowest state the patch is a disc. For a squeezed state it is a flat ellipse with the same area. Time turns it, one full turn in each period. So a state that is narrow now is wide a quarter of a period later, and narrow again after a half. This is the breathing of @eq:qho-breathing. In between the ellipse is tilted, and both shadows are large. The area has stayed the same, but the product of the spreads is above the limit.

::: figure fig:cmt-squeezed {fig=q2-06-squeezed width=1}
Two states on a spring as patches in the plane of place and momentum, in units of $x_0$ and $\hbar/x_0$. (a) The lowest state. (b) A squeezed state with half the spread of the place. (c) The same state after an eighth of a period. (d) After a quarter of a period. The bars are the shadows.
:::

::: example ex:cmt-squeezed-ion (A squeezed ion)
The group in Boulder that made the coherent state of @sec:qho-coherent also squeezed their ion of beryllium. They found that the *square* of one spread was smaller than in the lowest state by a factor of $40 \pm 10$ [@meekhof1996]. In the lowest state the place has the spread $\qty{7.1}{nm}$. The ion swings with $\qty{11.2}{MHz}$. How narrow does the wave get, and how wide?

*Narrow.* The spread is smaller by $\sqrt{40} = 6.3$. So it is $\qty{1.1}{nm}$.

*Wide.* The momentum pays for it with the factor 6.3. A quarter of a period later the momentum has become a place, and $\Delta x$ is $6.3 \times \qty{7.1}{nm} = \qty{45}{nm}$. This takes a quarter of $\qty{89}{ns}$, that is $\qty{22}{ns}$.

The wave of one single ion breathes between 1 and $\qty{45}{nm}$, 22 million times in each second.
:::

## How thin can a beam be?

Now back to the molecules. A beam should be thin at the slit, and it should still be thin at the detector. A molecule that starts at $x$ with the momentum $p$ is at $x + pt/m$ after the time $t$. For free particles this holds for the operators too, as Section 6 shows. So the place at the detector has the operator $\hat{x}_t = \hat{x} + \hat{p}\,t/m$. Its commutator with the place at the slit takes one line, because $\hat{x}$ commutes with itself:
$$ [\hat{x}, \hat{x}_t] = \frac{t}{m}\,[\hat{x}, \hat{p}] = \frac{i\hbar\,t}{m} , \qquad \text{so} \qquad \Delta x\;\Delta x_t \ge \frac{\hbar\,t}{2m} . $$ {#eq:cmt-two-places}
The place now and the place later are not compatible. The thinner the beam is at the slit, the wider it must be at the detector. No lens can get around this. A lens can bring a beam together, but the beam has to be wide at the lens. @fig:cmt-two-places shows three beams that all reach the limit.

::: figure fig:cmt-two-places {fig=q2-06-two-places width=1}
Three beams of C70 between a slit and a detector $\qty{1.33}{m}$ behind it. Each one is a Gaussian packet that moves to the right with $\qty{200}{m/s}$. The band is one spread up and one spread down. (a) Equally thin at both ends. (b) Thinner at the slit. (c) Thinner at the detector, as behind a lens.
:::

::: example ex:cmt-thin-beam (The thinnest beam of C70)
A molecule of C70 has the mass $\qty{1.39e-24}{kg}$. At $\qty{200}{m/s}$ its wavelength is $h/mv = \qty{2.4}{pm}$. How thin can a beam be that is equally thin at the slit and $\qty{1.33}{m}$ behind it?

*Time.* The flight takes $t = \qty{1.33}{m}/\qty{200}{m/s} = \qty{6.65}{ms}$.

*Limit.* $\hbar t/2m = \qty{1.055e-34}{J.s} \times \qty{6.65e-3}{s}/\qty{2.79e-24}{kg} = \qty{2.5e-13}{m^2}$. If both spreads are equal, each one is the root of this, $\qty{0.50}{\micro m}$.

*Compare.* The measured beam is never thinner than $\qty{16.6}{\micro m}$ at half its height. For a Gaussian the full width at half height is 2.35 spreads, so $\qty{0.50}{\micro m}$ corresponds to $\qty{1.2}{\micro m}$. The real beam is 14 times wider than this.
:::

## What the slit does

The rest is due to the slits and the detector. First the slit itself. Behind it the wave has sharp edges, and it is not a Gaussian. Its pattern $(\sin u/u)^2$ has side peaks that fall only as $1/p^2$ (@eq:wpk-slit-pattern). Multiply by $p^2$ and add up, and the sum grows without end. So the standard deviation of the momentum is infinite. The relation of @thm:cmt-robertson is satisfied, but it does not tell you anything.

Therefore the group in Vienna measured the widths in another way. For $\Delta x$ they took the whole width $a$ of the slit. For $\Delta p$ they took the step from the middle of the pattern to its first dark place, which is $h/a$ (@eq:wpk-slit). With these two widths a wave has
$$ a \cdot \frac{h}{a} = h . $$
This is not a lower limit. It is what waves do behind a slit with sharp edges, and the measurement tests it. Whoever takes the full width at half height gets $0.89\,h$ from the same pattern. So always ask which width is meant before you compare a number with $\hbar/2$.

What do you see on the screen? First take a parallel beam, @fig:cmt-slit. Behind a wide slit the spot is about as wide as its shadow. Behind a narrow slit the waves spread, and at half height the spot has the width
$$ w \approx \frac{0.89\,\lambda L}{a} , $$ {#eq:cmt-beam}
where $L$ is the distance to the screen. The shadow gets smaller with the slit, and the spread of the waves gets larger. The two are equal at $a = \sqrt{0.89\,\lambda L}$. For the molecules $0.89\,\lambda L$ is $\qty{2.8}{\micro m^2}$, so this happens at $\qty{1.7}{\micro m}$. The thinnest spot is to be found near this slit. If you add up the waves in full, you find $\qty{1.1}{\micro m}$ behind a slit of $\qty{3}{\micro m}$.

This spot is thinner than the slit. In its middle the waves from all parts of the slit still arrive almost in step. A little to the side they already cancel. Every pinhole camera uses this best size of the hole.

::: figure fig:cmt-slit {fig=q2-06-slit width=1 interactive=cmt-slit}
A slit and its spot, for a parallel beam of C70 at $\qty{200}{m/s}$ and a screen at $\qty{1.33}{m}$. The grey bars are the shadow of the slit. (a) A slit of $\qty{10}{\micro m}$. (b) A slit of $\qty{3}{\micro m}$. (c) A slit of $\qty{0.5}{\micro m}$. In the moving figure you close the slit of the real apparatus.
:::

The real beam is not parallel. Its molecules come from a first slit of $\qty{10}{\micro m}$, and this slit throws its own image through the second one, $10 \times 1.33/1.13 = \qty{11.8}{\micro m}$ wide. The laser that detects the molecules adds another $\qty{13.5}{\micro m}$. Together they make a floor of $\qty{16}{\micro m}$. You see it as the level part of the dotted curve in @fig:cmt-opening. So the flat bottom of the valley belongs to the apparatus. A finer first slit and a finer laser would lower it.

The rise on the left does not belong to the apparatus. For a slit of $\qty{0.067}{\micro m}$ the waves give $2.8/0.067 = \qty{42}{\micro m}$. This is the measured width. No better apparatus would make this beam thinner.

::: check chk:cmt-least
1. A Gaussian packet has $\gamma = \Delta p/\Delta x$. What happens to $\gamma$ if you make the packet twice as narrow?
2. A squeezed state has $\Delta x = 0.35\,x_0$ and the product $\hbar/2$. How large are the two spreads after a quarter of a period?
3. You double the speed of the molecules. How does the best slit for a parallel beam change?
:::
