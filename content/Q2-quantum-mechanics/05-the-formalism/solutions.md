---
title: Solutions
---

## Check yourself

::: answer chk:brk-three-films
1. The amplitude is $\cos 60° = 0.5$, and the probability is $0.25$. Behind the film the direction is $60°$, the axis of the film.
2. Four times in one turn. It is dark at $0°$, $90°$, $180°$ and $270°$, and brightest in the middle between them.
3. Those that the middle film stops, one half of them at $45°$. If the film only turned photons, all of them would come through at the end. Those that pass have a new state, and this is true. But chance decides which ones they are.
:::

::: answer chk:brk-kets
1. By @eq:brk-turn they are $a' = \cos 30° = 0.866$ and $b' = -\sin 30° = -0.5$.
2. The first, the second and the fourth. Each of them is the first list times one number of size 1. In the third list only one component has changed its sign, and this is another direction.
3. The four squares add up to 1, so each one is $\frac14$ and each amplitude is $\frac12$.
:::

::: answer chk:brk-inner-product
1. The row $(1, -2i)/\sqrt5$. The star turns $2i$ into $-2i$.
2. It passes the film with the probability $\frac12$. Then it has the direction $20°$, and the second apparatus also passes a half. Together this is $\frac14$. Without the film it would be zero, because the two circular states are orthogonal.
3. $-0.6i$, and the probability is $|0.6i|^2 = 0.36$. The order does not matter for the probability.
:::

::: answer chk:brk-observables
1. $(3 - \lambda)^2 - 1 = 0$, so $\lambda = 4$ or $\lambda = 2$. The first one belongs to the direction $45°$, the second one to $135°$.
2. $5\,P = 2$, so the value 5 has the probability 0.4 and the value 0 has 0.6.
3. Only the second one. Mirror the first table at its diagonal and put the stars: its $i$ becomes $-i$. In the third one, 2 and 3 stand at places that must be equal.
:::

## Films in a row

::: answer exr:brk-stack
(a) Three quarters at each film. (b) 0.422. (c) 0.25, so the row is better. (d) 0.211. (e) 0.1875.
:::

::: solution exr:brk-stack
(a) Each step is $30°$, and $\cos^2 30° = 0.75$. (b) $0.75^3 = 0.422$. (c) Two steps of $45°$ give $0.5^2 = 0.25$. Smaller steps lose less. (d) The light of a lamp has no direction, and the first film passes a half of it: $0.5 \times 0.422 = 0.211$. (e) Now the steps are $60°$ and $30°$: $0.25 \times 0.75 = 0.1875$. This is even less than with one film in the middle at $45°$. The step of $60°$ is too large.
:::

::: answer exr:brk-counts
(a) Largest near $35°$, smallest near $125°$. The direction is about $35°$. (b) About 40 at each angle. (c) About 861. (d) About 14, and the point fits. (e) $\alpha + 180°$.
:::

::: solution exr:brk-counts
(a) The two highest points are at $30°$ and $45°$, and the first one is a little higher. The two lowest are at $120°$ and $135°$. But near the top the curve is flat, so this gives $\alpha$ only roughly. The steep parts say more. At $75°$ there are about 640 clicks. On the other side of the top the same number lies between the points at $165°$, which is as good as $-15°$, and at $0°$. A straight line between these two gives $-4°$. The top is in the middle of $-4°$ and $75°$, at $35.5°$.

(b) The 12 angles go once around in equal steps. So the mean of $\cos^2$ over them is exactly $\frac12$, and the photons give a mean of 500. The mean of the 12 counts is about 540. So about 40 clicks come from the detector. The lowest points say the same: there almost no photon passes, and 45 clicks are left.

(c) $1000\cos^2 25° + 40 = 821 + 40 = 861$.

(d) The photons give $NP(1 - P) = 1000 \times 0.821 \times 0.179 = 147$. The false clicks add about 40. The root of the sum is 13.7. In the figure the point is near 865, well inside the spread.

(e) $\cos^2$ is the same for $\alpha$ and $\alpha + 180°$. The two lists of components differ only by the factor $-1$. So they describe the same state, and nothing is left to find out.
:::

::: answer exr:brk-real-films
(a) $\bigl[0.8\cos^2(90°/N)\bigr]^N$. (b) 0, 0.160, 0.216, 0.217, 0.198 and 0.173. Four films are best, and three are almost as good. (c) By the factor 2.44. (d) With real films the light goes to zero, with ideal ones to 1.
:::

::: solution exr:brk-real-films
(a) Each of the $N$ films stands at $90°/N$ to the one before. It passes $0.8\cos^2(90°/N)$, and there are $N$ of them. (b) For $N = 4$ the angle is $22.5°$, and $(0.8 \times 0.8536)^4 = 0.6828^4 = 0.217$. (c) Ideal films give $0.8536^4 = 0.531$. The ratio is $1/0.8^4 = 2.44$. (d) The loss at the angles gets smaller with each new film. The loss in the material does not: each film costs 20 %, and $0.8^N$ goes to zero. Polarizers made of crystals lose far less, and with them a long row works well.
:::

::: hint exr:brk-best-row
For (a) use $2\cos x\cos y = \cos(x + y) + \cos(x - y)$. For (c) use $\cos\varepsilon \approx 1 - \frac12\varepsilon^2$.
:::

::: answer exr:brk-best-row
(b) All steps are equal. (d) About 250.
:::

::: solution exr:brk-best-row
(a) Two steps pass the part $(\cos x\cos y)^2$. By the hint $\cos x\cos y = \frac12\bigl[\cos(x + y) + \cos(x - y)\bigr]$. The sum $x + y$ is fixed, so only the last term can change. It is largest, equal to 1, for $x = y$.

(b) Look at a row in which two neighbouring steps are different. Turn the film between them until the steps are equal. More light comes through, so the row was not the best one. In the best row all steps are equal, $90°/N$ each.

(c) In radians the step is $\varepsilon = \pi/(2N)$. Then $\cos^2\varepsilon \approx \bigl(1 - \frac12\varepsilon^2\bigr)^2 \approx 1 - \varepsilon^2$. Each film loses the part $\varepsilon^2$, and $N$ films lose about $N\varepsilon^2 = \pi^2/(4N)$.

(d) $\pi^2/(4N) = 0.01$ gives $N = 25\pi^2 = 247$. Check it with 90 films: the formula gives a loss of 2.7 %, and the exact result in @ex:brk-row is 0.973.
:::

## Kets and components

::: answer exr:brk-components
(b) $-36.9°$. (c) 0.141 and $-0.990$. (d) 0.02.
:::

::: solution exr:brk-components
(a) $0.64 + 0.36 = 1$. (b) $\tan\alpha = -0.75$, so $\alpha = -36.9°$. A film at this angle passes it for sure. Its axis has two ends, so you may also say $143.1°$. (c) With $\beta = 45°$, $a' = 0.7071 \times (0.8 - 0.6) = 0.141$ and $b' = 0.7071 \times (-0.8 - 0.6) = -0.990$. (d) $0.141^2 = 0.02$. The angle between the photon and the film is $81.9°$, and $\cos^2 81.9° = 0.020$.
:::

::: answer exr:brk-same-state
(a) All but the third one. (c) The angle from the first hand to the second is the same. (d) No film can do it, but a test for $\lvert\mathrm{C}_+\rangle$ can.
:::

::: solution exr:brk-same-state
(a) Take out the first component of each list. The second list is $i\,(1, i)$, the fourth one is $-i\,(1, i)$, and the last one is $(1 + i)\,(1, i)$, each with its number in front. So these three and the first one belong to $\lvert\mathrm{C}_+\rangle$. The third list is $\lvert\mathrm{C}_-\rangle$.

(b) In the first list the hands point to the right and up. In the last one they stand at $45°$ and at $135°$. All four hands have the length $1/\sqrt2$.

(c) The hands must have the same lengths, and the second hand must be ahead of the first by the same angle. Here it is $90°$ each time. In the third list it is $90°$ behind.

(d) A film passes a half of the photons for each of the lists. An apparatus that lets only $\lvert\mathrm{C}_+\rangle$ through passes all photons of four friends, and none of the third one.
:::

::: answer exr:brk-list
(a) Yes. (b) $E_1$ with 0.64 and $9E_1$ with 0.36. (c) $3.88\,E_1$. (d) $3.92/a$. (e) $0.08/a$. The mean energy stays the same.
:::

::: solution exr:brk-list
(a) You read 0.8 and $-0.6$, and the squares add up to 1. (b) The levels are $E_n = n^2E_1$. (c) $0.64 \times 1 + 0.36 \times 9 = 3.88$. This value itself is never measured. (d) In the middle $\psi = 0.8\sqrt{2/a} + (-0.6)(-\sqrt{2/a}) = 1.4\sqrt{2/a}$, and the square is $1.96 \times 2/a = 3.92/a$. (e) Now the two parts have opposite signs there: $0.2^2 \times 2/a = 0.08/a$. This is 49 times less. The energies need only the squares of the amplitudes, so nothing changes in (b) and (c). The sign is a phase between two parts, and only a measurement of another quantity can see it.
:::

## Inner products

::: answer exr:brk-bra
(a) $\frac13$. (b) $(1 - 2i, 2)/3$. (c) $1/(3\sqrt2)$ and $(1 + 4i)/(3\sqrt2)$. (d) $\frac{1}{18} = 0.056$ and $\frac{17}{18} = 0.944$.
:::

::: solution exr:brk-bra
(a) $|1 + 2i|^2 = 1 + 4 = 5$ and $2^2 = 4$. The sum is 9, so $N = 1/\sqrt9$. (b) The star changes the sign of $i$. (c) The bra of $\lvert\mathrm{C}_+\rangle$ is $(1, -i)/\sqrt2$. So the first bracket is $\bigl[(1 + 2i) - 2i\bigr]/(3\sqrt2) = 1/(3\sqrt2)$. The bra of $\lvert\mathrm{C}_-\rangle$ is $(1, i)/\sqrt2$, and the second one is $\bigl[(1 + 2i) + 2i\bigr]/(3\sqrt2)$. (d) $|1 + 4i|^2 = 17$. The two circular states are a basis. The photon is found in one of them or in the other.
:::

::: answer exr:brk-elliptic
(b) Between 0.36 and 0.64. No film stops it. (c) The same at every angle. (d) A test for $\lvert\mathrm{C}_+\rangle$ gives 0.98 and 0.5.
:::

::: solution exr:brk-elliptic
(a) The amplitude is $0.8\cos\theta + 0.6i\sin\theta$. The square of its size is $0.64\cos^2\theta + 0.36\sin^2\theta$. Put in $\cos^2\theta = \frac12(1 + \cos 2\theta)$ and $\sin^2\theta = \frac12(1 - \cos 2\theta)$, and you get $\frac12 + 0.14\cos 2\theta$.

(b) $\cos 2\theta$ runs from $-1$ to 1. The smallest value is $0.36$, at $\theta = 90°$.

(c) A photon in $\lvert\mathrm{H}\rangle$ passes with $\cos^2\theta$, and one in $\lvert\mathrm{V}\rangle$ with $\sin^2\theta$. All together this is $0.64\cos^2\theta + 0.36\sin^2\theta$ again. No film can tell the two sources apart.

(d) For the first source the bracket is $(0.8 + 0.6)/\sqrt2 = 0.990$, and the probability is 0.98. For the second one each photon passes with $\frac12$. So a superposition is more than a mixture: it has a phase, and the right test shows it.
:::

::: answer exr:brk-three-cells
(b) $1/\sqrt3$, $1/\sqrt2$ and $1/\sqrt6$. (d) In the cells with the probabilities $\frac16$, $\frac23$ and $\frac16$. (e) All three, in this order.
:::

::: solution exr:brk-three-cells
(a) The squares give $\frac33$, $\frac22$ and $\frac66$. The brackets are, without the roots, $1 + 0 - 1 = 0$, $1 - 2 + 1 = 0$ and $1 + 0 - 1 = 0$. (b) The bracket of each state with $(1, 0, 0)$ is its first entry. (c) $\frac13 + \frac12 + \frac16 = 1$. (d) The squares of its entries. (e) Look at the signs from left to right. The first state never changes its sign, the second one changes it once, and the third one twice. So they have 0, 1 and 2 nodes, as the states $n = 1$, 2 and 3 of a box do. But a list with three entries is only a rough picture of a wave.
:::

::: hint exr:brk-unknown
Compute the three probabilities for a general $\delta$ first. The film at $45°$ gives $\frac12 + ab\cos\delta$.
:::

::: answer exr:brk-unknown
(a) $a = 0.6$ and $b = 0.8$. (b) $\cos\delta = 0$, so $\delta$ is $90°$ or $-90°$. (c) $90°$. (d) No. (e) Three.
:::

::: solution exr:brk-unknown
(a) $a^2 = 0.36$, and $b^2 = 1 - a^2 = 0.64$.

(b) The amplitude at a film at $45°$ is $(a + b\,e^{i\delta})/\sqrt2$. Its square is $\frac12\,(a^2 + b^2 + 2ab\cos\delta) = \frac12 + ab\cos\delta$. The measured value is $\frac12$, so $\cos\delta = 0$.

(c) The bra of $\lvert\mathrm{C}_+\rangle$ gives $(a - ib\,e^{i\delta})/\sqrt2$. The real part of $-i\,e^{i\delta}$ is $\sin\delta$, so the probability is $\frac12 + ab\sin\delta$. With $ab = 0.48$ and the value 0.98 this gives $\sin\delta = 1$.

(d) At a film with the angle $\theta$ the probability is $a^2\cos^2\theta + b^2\sin^2\theta + 2ab\sin\theta\cos\theta\cos\delta$. Only $\cos\delta$ stands in it. So films cannot tell $\delta$ from $-\delta$, whatever their angle is.

(e) One test gives $a$ and $b$, one gives $\cos\delta$, and one gives the sign of $\delta$. A single photon answers only yes or no, and after the test it has a new state. So each test needs many photons, and each photon can be used for one test only.
:::

## Observables

::: answer exr:brk-mean
(a) The rows are $(0, 1)$ and $(1, 0)$. (b) 0.643. (c) 0.821 and 0.179. (d) $0°$ and $90°$.
:::

::: solution exr:brk-mean
(a) In @eq:brk-crystal $2\theta = 90°$. (b) The photon has the components $(0.940, 0.342)$. The matrix exchanges them. So the mean is $2 \times 0.940 \times 0.342 = 0.643$. (c) The angle between the photon and the mark is $25°$. $P_+ = \cos^2 25° = 0.821$ and $P_- = 0.179$. The difference is 0.643 up to rounding. (d) Both exits must have the same chance. So the photon must stand at $45°$ to the mark.
:::

::: answer exr:brk-matrix
(b) 1 and 4. (c) $(1 - i, -1)/\sqrt3$ and $(1 - i, 2)/\sqrt6$. (d) $\frac23$ for the value 1, and $\frac13$ for the value 4. (e) 2.
:::

::: solution exr:brk-matrix
(a) The diagonal is real. The star of $1 + i$ is $1 - i$, and this stands at the mirrored place. (b) $(2 - \lambda)(3 - \lambda) - (1 - i)(1 + i) = \lambda^2 - 5\lambda + 4 = (\lambda - 1)(\lambda - 4)$. (c) For $\lambda = 4$ the first line says $-2a + (1 - i)\,b = 0$, and $(1 - i, 2)$ fits. The squares add up to $2 + 4 = 6$. For $\lambda = 1$ it says $a + (1 - i)\,b = 0$, and $(1 - i, -1)$ fits, with $2 + 1 = 3$. The bracket of the two is, without the roots, $(1 + i)(1 - i) + 2 \times (-1) = 0$. (d) The first entries are the brackets with $\lvert\mathrm{H}\rangle$, up to a star. Their squares are $\frac23$ and $\frac26$. (e) $\frac23 \times 1 + \frac13 \times 4 = 2$. This is the entry at the upper left, as it must be for $\lvert\mathrm{H}\rangle$.
:::

::: answer exr:brk-ellipse
(a) 2 at $30°$ and 0.5 at $120°$. (b) The rows are $(1.625, 0.650)$ and $(0.650, 0.875)$. (c) 2.5, the sum of the eigenvalues. (d) 0.875.
:::

::: solution exr:brk-ellipse
(a) The long arrow ends near $(1.73, 1)$. Its length is 2 and its direction $30°$. The short one ends near $(-0.25, 0.43)$. Its length is 0.5 and its direction $120°$. Before the matrix, both had the length 1.

(b) As in @der:brk-crystal, $\lvert\mathrm{H}\rangle = \cos 30°\,\lvert 30°\rangle - \sin 30°\,\lvert 120°\rangle$. The matrix multiplies the first part by 2 and the second one by 0.5. The new components are
$$ 2\cos^2 30° + 0.5\sin^2 30° = 1.625 , \qquad (2 - 0.5)\sin 30°\cos 30° = 0.650 . $$
This is the first column. The table is Hermitian and real, so 0.650 stands at the upper right too. The last entry is $2\sin^2 30° + 0.5\cos^2 30° = 0.875$.

(c) In both entries together, $\sin^2$ and $\cos^2$ add up to 1 for each eigenvalue. This is true for every angle. So you can check any pair of eigenvalues: their sum is the sum of the diagonal.

(d) For $\lvert\mathrm{V}\rangle$ it is the entry at the lower right.
:::

::: answer exr:brk-not-hermitian
(b) $(2, 1)/\sqrt5$ for $+1$ and $(2, -1)/\sqrt5$ for $-1$. (c) 1 and 0.36, and the sum is larger than 1. (d) $0.75i$. No.
:::

::: solution exr:brk-not-hermitian
(a) $\lambda^2 - 2 \times \frac12 = 0$. (b) For $\lambda = 1$ the first line says $2b = a$, and for $\lambda = -1$ it says $2b = -a$. (c) The bracket of the two states is $(4 - 1)/5 = 0.6$. So a photon that gives $+1$ for sure would also give $-1$ with the probability 0.36. The chances add up to 1.36, and this is nonsense. Real eigenvalues are not enough. The states must be orthogonal too. (d) The matrix makes $(2i, \frac12)/\sqrt2$ of the column $(1, i)/\sqrt2$. The row $(1, -i)/\sqrt2$ then gives $\frac12\bigl(2i - \frac12i\bigr) = 0.75i$. No meter shows an imaginary number.
:::

::: hint exr:brk-momentum
In (a) start from $\int\phi^*\,\psi'\,\mathrm{d}x$ and move the derivative. Then compare with the star of $\int\psi^*\,\phi'\,\mathrm{d}x$.
:::

::: answer exr:brk-momentum
(c) $\hbar k$ and $ik$. (d) It makes up for a minus sign.
:::

::: solution exr:brk-momentum
(a) In an integration by parts the derivative goes over to the other factor, and the sign changes. The term from the ends is zero, because the functions are zero there:
$$ \int\phi^*\,(-i\hbar)\,\psi'\,\mathrm{d}x = +i\hbar\int(\phi^*)'\,\psi\,\mathrm{d}x = \Bigl[\int\psi^*\,(-i\hbar)\,\phi'\,\mathrm{d}x\Bigr]^* . $$
Read from the right to the left, this is @eq:brk-hermitian-bracket for $\hat{p}$.

(b) Without the factor the same step gives $-\int(\phi^*)'\,\psi\,\mathrm{d}x$. This is minus the star of $\int\psi^*\,\phi'\,\mathrm{d}x$. The sign is wrong.

(c) $\hat{p}\,e^{ikx} = \hbar k\,e^{ikx}$ and $\frac{\mathrm{d}}{\mathrm{d}x}e^{ikx} = ik\,e^{ikx}$. The first eigenvalue is real and can be a result. The second one is imaginary.

(d) The integration by parts brings one minus sign. The star turns $i$ into $-i$ and brings another one. The two cancel. This is why there is an $i$ in the momentum operator.
:::
