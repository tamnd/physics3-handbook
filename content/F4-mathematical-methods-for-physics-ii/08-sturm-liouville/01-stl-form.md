---
title: One form for many problems
---

Chapter 7 separated a uniform rod and a uniform string, and each time the shape obeyed $X'' = -k^2 X$. Few real systems are that uniform. A string may be made of two cords. A chain carries its own weight, so its tension grows toward the top. A rod may be thicker at one end. This section separates all three and finds that they share one form.

## A string of two densities

Tie a light cord to a heavier one and stretch the pair between two fixed points. In the school lab one end is tied to a vibrator. The other runs over a pulley to a hanging mass that sets the tension. The argument of @sec:pde-wave holds piece by piece. A piece between $x$ and $x + \Delta x$ has the mass $\mu(x)\,\Delta x$, so the mass per length now depends on the place:
$$ \mu(x)\,\frac{\partial^2 u}{\partial t^2} = F_\mathrm{T}\,\frac{\partial^2 u}{\partial x^2} . $$ {#eq:stl-string}
The tension $F_\mathrm{T}$ is the same along the string, because nothing pulls the string along its length except at the ends. A mode swings as $u = X(x)\cos\omega t$ with one frequency at every point. Put it into @eq:stl-string:
$$ F_\mathrm{T}\,X'' + \omega^2\,\mu(x)\,X = 0 . $$ {#eq:stl-string-modes}
On each cord $\mu$ is a constant, so $X$ is a sine with the wave number $k = \omega\sqrt{\mu/F_\mathrm{T}}$ of that cord. The heavier cord has the slower waves, and so the shorter wavelength at the same frequency. At the knot the two sines must join. The string cannot break there, so $X$ is continuous. The knot has no mass, so the two pulls on it must balance, and the slope $X'$ is continuous too.

::: example ex:stl-two-densities (The modes of a string of two densities)
A string \qty{1.0}{m} long is held at both ends, with the tension \qty{4.0}{N}. Its left half is a cord of \qty{1.0}{g/m} and its right half a cord of \qty{4.0}{g/m}. Find the frequencies of its first three modes.

*Estimate.* All of light cord, the string would have $f_1 = c/(2L) = \qty{31.6}{Hz}$ with $c = \sqrt{F_\mathrm{T}/\mu} = \qty{63.2}{m/s}$. All of heavy cord, it would have half of that, \qty{15.8}{Hz}. The answer lies between.

*Solution.* Let $a = \qty{0.50}{m}$ be the length of each half. The waves run at $c_1 = \qty{63.246}{m/s}$ on the light half and at $c_2 = \qty{31.623}{m/s}$ on the heavy half, so $k_2 = 2k_1$. The shape that is zero at $x = 0$ is $\sin k_1 x$ on the light half. The shape that is zero at $x = L$ is $C\sin k_2(L - x)$ on the heavy half. Write $\theta = k_1 a$, so that $k_2 a = 2\theta$. At the knot the values and the slopes agree:
$$ \sin\theta = C\sin 2\theta , \qquad k_1\cos\theta = -2k_1 C\cos 2\theta . $$
If $\sin\theta \ne 0$, divide the first equation by the second. This gives $\tan\theta = -\tfrac{1}{2}\tan 2\theta = -\tan\theta/(1 - \tan^2\theta)$, so $1 - \tan^2\theta = -1$ and $\tan^2\theta = 2$. The roots are $\theta = 0.95532$ and $\theta = \pi - 0.95532 = 2.18628$. If $\sin\theta = 0$, then $\theta = \pi$, and the knot is a node. With $f = \theta c_1/(2\pi a)$ the first three frequencies are
$$ f_1 = \qty{19.232}{Hz} , \qquad f_2 = \qty{44.013}{Hz} , \qquad f_3 = \qty{63.246}{Hz} . $$

*Check.* The first frequency lies between \qty{15.8}{Hz} and \qty{31.6}{Hz}, and nearer the heavy one, since the heavy half holds four fifths of the mass. The ratios are $1 : 2.289 : 3.289$, not $1 : 2 : 3$. In the third mode the knot stands still, so each half swings on its own. The light cord holds one half-wave and the heavy cord two, both at \qty{63.246}{Hz}.
:::

@fig:stl-two-density draws the three modes. The heavy half has the shorter waves, so the hump of the first mode leans into it. Its largest swing is \qty{0.59}{m} from the light end.

::: figure fig:stl-two-density {fig=f4-08-two-density width=1 interactive=stl-string}
The first three modes of the string of @ex:stl-two-densities, with the light cord of \qty{1.0}{g/m} on the left half and the cord of \qty{4.0}{g/m} on the right half (shaded). (a) Mode 1 at \qty{19.232}{Hz} (accent), (b) mode 2 at \qty{44.013}{Hz}, (c) mode 3 at \qty{63.246}{Hz}, with a node at the knot. On the heavy half each wave is half as long. In the moving figure, two sliders set the two densities from \qty{0.5}{g/m} to \qty{8}{g/m}.
:::

## The hanging chain

A chain hangs under its own weight, so its tension is not the same everywhere. Measure the height $x$ up from the lower end, and let the chain have the mass $\mu$ per length and the length $L$. The tension at the height $x$ holds up the chain below it, so $F_\mathrm{T}(x) = \mu g x$. It is zero at the lower end and largest at the hook. The piece between $x$ and $x + \Delta x$ feels the sideways part $F_\mathrm{T}\,\partial u/\partial x$ of the tension at each end (@fig:stl-chain-forces). The two pulls now differ in size as well as in slope:
$$ \mu\,\Delta x\,\frac{\partial^2 u}{\partial t^2} = \Bigl[F_\mathrm{T}\frac{\partial u}{\partial x}\Bigr]_{x + \Delta x} - \Bigl[F_\mathrm{T}\frac{\partial u}{\partial x}\Bigr]_x . $$
Divide by $\mu\,\Delta x$ and let the piece shrink. The mass per length cancels, and
$$ \frac{\partial^2 u}{\partial t^2} = g\,\frac{\partial}{\partial x}\Bigl(x\,\frac{\partial u}{\partial x}\Bigr) . $$ {#eq:stl-chain}

::: figure fig:stl-chain-forces {fig=f4-08-chain-forces width=0.8}
The forces on a piece of a hanging chain between the heights $x$ and $x + \Delta x$ above its lower end (accent). The tension pulls along the chain at each end, $\mu g x$ at the lower end of the piece and $\mu g (x + \Delta x)$ at its upper end. The sideways parts of the two pulls do not cancel, because they differ both in slope and in size.
:::

Separate as before, with $u = X(x)\cos\omega t$, and write $\lambda = \omega^2/g$:
$$ \bigl(x\,X'\bigr)' + \lambda X = 0 , \qquad X(L) = 0 . $$ {#eq:stl-chain-modes}
The top is held at the hook, so $X(L) = 0$. At the lower end the tension is zero, and the equation itself asks only that $X$ stays finite there. The mass of the chain has gone, so a heavy chain and a light one of the same length have the same modes.

The equation has no sines. Try a power series instead, $X = \sum_k a_k x^k$. Then $(xX')' = \sum_k k^2 a_k x^{k-1}$, and the powers $x^{k-1}$ cancel only if $k^2 a_k = -\lambda a_{k-1}$. Start with $a_0 = 1$, the lower end at the height $1$:
$$ X(x) = S(\lambda x) , \qquad S(z) = \sum_{k=0}^{\infty} \frac{(-z)^k}{(k!)^2} = 1 - z + \frac{z^2}{4} - \frac{z^3}{36} + \dots $$ {#eq:stl-chain-series}
The series converges for every $z$, because each term is $z/k^2$ times the one before. Chapter 10 meets $S$ again as the Bessel function $J_0(2\sqrt{z})$ (math3:N23). The top condition $S(\lambda L) = 0$ picks the modes. Sum the terms, and $S$ changes sign between $z = 1.4$ and $z = 1.5$, at $z = 1.4458$ (@fig:stl-chain-series). The next zeros are at $7.6178$ and $18.7218$.

::: figure fig:stl-chain-series {fig=f4-08-chain-series width=1}
The series of @eq:stl-chain-series for the modes of the hanging chain. (a) $S(z)$ from $z = 0$ to $z = 22$ (accent), with its first three zeros at $1.4458$, $7.6178$ and $18.7218$, and the sums of its first two, four and eight terms (dashed). Each partial sum follows $S$ for a while and then runs off. (b) The terms $z^k/(k!)^2$ at $z = 1.5$, which fall fast after the first two.
:::

::: example ex:stl-chain (The modes of a hanging chain)
A chain \qty{80}{cm} long hangs from a hook, with $g = \qty{9.81}{m/s^2}$. Find the frequencies of its first three modes, and the height of the still point of the second.

*Estimate.* A simple pendulum \qty{80}{cm} long has $f = \sqrt{g/L}/(2\pi) = \qty{0.56}{Hz}$. The chain has its mass spread along it, closer to the hook, so it should swing faster.

*Solution.* Mode $n$ has $\lambda_n L = z_n$, the $n$th zero of $S$, and $\omega_n = \sqrt{g\lambda_n} = \sqrt{g z_n/L}$. With $\sqrt{g/L} = \qty{3.5018}{s^{-1}}$,
$$ f_1 = \frac{\sqrt{1.4458}\times\qty{3.5018}{s^{-1}}}{2\pi} = \qty{0.6701}{Hz} , \qquad f_2 = \qty{1.5382}{Hz} , \qquad f_3 = \qty{2.4115}{Hz} . $$
The period of the first mode is \qty{1.4922}{s}. Mode 2 is zero where $\lambda_2 x = 1.4458$, at $x = L \times 1.4458/7.6178 = \qty{15.18}{cm}$ above the lower end.

*Check.* The ratios are $f_2/f_1 = \sqrt{7.6178/1.4458} = 2.295$ and $f_3/f_1 = 3.598$. They do not depend on the length or the mass of the chain. A chain four times as long has frequencies half as high, as a pendulum does.
:::

## A rod of varying section

Heat in a rod gives the same kind of equation when the section changes along the rod. Let the rod have the area $A(x)$ and be wrapped in foam, so that heat flows only along it. The heat current through a section is $-kA\,\partial T/\partial x$. A slice between $x$ and $x + \Delta x$ gains the difference of the currents through its two faces, and its heat capacity is $\rho c_p A\,\Delta x$. So
$$ \frac{\partial T}{\partial t} = \frac{D}{A}\,\frac{\partial}{\partial x}\Bigl(A\,\frac{\partial T}{\partial x}\Bigr) , \qquad D = \frac{k}{\rho c_p} . $$
For a constant $A$ this is the heat equation of Chapter 7. A mode fades as $T = X(x)\,e^{-\lambda t}$, and then $(AX')' + (\lambda/D)\,A X = 0$. The area enters twice: as the conductance of the rod in the first term and as its heat capacity in the second. The model is good while the section changes slowly along the rod, so that the temperature is nearly the same across each section.

## The Sturm-Liouville form

All three equations, and the uniform rod of Chapter 7, are cases of one equation:
$$ \bigl(p(x)\,X'\bigr)' - q(x)\,X + \lambda\,w(x)\,X = 0 , \qquad a < x < b , $$ {#eq:stl-form}
with $p > 0$ and $w > 0$ inside the interval. Each end has one condition. A held end has $X = 0$, and a free or insulated end has $X' = 0$. At an end where $p = 0$, as at the foot of the chain, $X$ must only stay finite. The equation with its two end conditions is a Sturm-Liouville problem (math3:N12). The numbers $\lambda$ for which it has a solution other than zero are its eigenvalues, and the solutions are its eigenfunctions, the modes. The function $w$ is the weight. It holds the inertia of the problem, such as the mass per length of a string or the heat capacity of a slice.

| Problem | $p(x)$ | $q(x)$ | $w(x)$ | $\lambda$ |
| --- | --- | --- | --- | --- |
| Uniform rod or string (Chapter 7) | $1$ | $0$ | $1$ | $k^2$ |
| String of varying density | $F_\mathrm{T}$ | $0$ | $\mu(x)$ | $\omega^2$ |
| Hanging chain | $x$ | $0$ | $1$ | $\omega^2/g$ |
| Rod of varying section | $A(x)$ | $0$ | $A(x)$ | rate$/D$ |
| String tied to a bed of springs | $F_\mathrm{T}$ | $s$ | $\mu$ | $\omega^2$ |

The last row is a string held to a base by soft springs of the stiffness $s$ per length. The springs pull each piece back in proportion to its own swing, and that is the job of the term $-qX$. In the other rows only the term with $p$ pulls the shape back, through its curve. @fig:stl-systems sketches the systems.

::: figure fig:stl-systems {fig=f4-08-systems width=1}
Four systems whose modes solve a Sturm-Liouville problem @eq:stl-form. (a) A string of two densities, held at both ends; the weight $w = \mu$ steps up at the knot. (b) A hanging chain; $p = x$ grows from zero at the lower end. (c) A rod whose section grows along it, wrapped in foam; $p = w = A$. (d) A string held to a base by springs; $q = s$.
:::

::: check chk:stl-form
1. Write @eq:stl-string-modes in the form @eq:stl-form, and name $p$, $q$, $w$ and $\lambda$.
2. A chain \qty{20}{cm} long hangs from a hook. Use @ex:stl-chain to find its lowest frequency.
3. In @ex:stl-two-densities, why must the slope $X'$ be the same on both sides of the knot?
:::
