---
title: Solutions
---

## Check yourself

::: answer chk:spn-two-numbers
1. The list is $\lvert{-x}\rangle$, so a magnet along $x$ shows $-\frac12\hbar$ for sure. A magnet along $z$ shows both results with the probability $\frac12$.
2. The first two. Multiply $(1, i)$ by $i$ and you get $(i, -1)$. The third one is $\lvert{-y}\rangle$.
3. $180°$. Up and down exclude each other.
:::

::: answer chk:spn-pauli
1. $\hat{\sigma}_x$ gives $(0, 1)$, and $\hat{\sigma}_y$ gives $(0, i)$. Both are $\lvert{-z}\rangle$, because a common factor $i$ makes no difference.
2. $\hat{\sigma}_x\hat{\sigma}_y = i\,\hat{\sigma}_z$, and $\hat{\sigma}_z$ has the square 1. So the product is the number $i$.
3. The values are 7 and 1. The value 7 is sure in the state $\lvert{+x}\rangle$.
:::

::: answer chk:spn-directions
1. Half of the angle is $60°$, so the list is $(0.500, 0.866)$. The probability of $+\frac12\hbar$ is 0.25, and of $-\frac12\hbar$ it is 0.75.
2. $\frac12$. No lists are needed, because the angle between the two directions is $90°$.
3. It is $+0.8$ or $-0.8$. The three means are the components of an arrow of length 1, and $0.6^2 + 0.8^2 = 1$.
:::

::: answer chk:spn-filters
1. Two steps of $60°$, each with the share 0.75. Together this is 0.5625.
2. If the beam $-x$ is blocked, all atoms get through with $\lvert{+x}\rangle$. If the beam $+x$ is blocked, nothing comes out.
3. 50 and 50. The trace is there, whether anybody looks at it or not.
:::

## Exercises

::: answer exr:spn-two-lists
(a) 0.36 and 0.64 for both. (b) 0.98 for the first and 0.50 for the second. (c) 0.50 and 0.02. (d) Yes.
:::

::: solution exr:spn-two-lists
(a) $+\frac12\hbar$ comes with $0.6^2 = 0.36$ and $-\frac12\hbar$ with $0.8^2 = 0.64$. The factor $-i$ does not matter here.

(b) The bracket of $\lvert{+x}\rangle$ with the first list is $(0.6 + 0.8)/\sqrt2 = 0.990$, and the probability is 0.98. For the second list it is $(0.6 - 0.8i)/\sqrt2$. The square of its size is $(0.36 + 0.64)/2 = 0.50$.

(c) The bra of $\lvert{+y}\rangle$ has the entries $(1, -i)/\sqrt2$. The first list gives $(0.6 - 0.8i)/\sqrt2$, so again 0.50. The second one gives $(0.6 - i \cdot (-0.8i))/\sqrt2 = (0.6 - 0.8)/\sqrt2$. Its square is 0.02.

(d) Yes. Turn the magnet along $x$. One kind goes up in 98 of 100 cases and the other kind in 50 of 100. A single atom does not tell you for sure.
:::

::: answer exr:spn-bars
(a) $(0.707, 0.424 + 0.566i)$. (b) $(0.949, 0.316)$. (c) The arrow of the means would be too long. (d) No. The atoms do not share one state.
:::

::: solution exr:spn-bars
Each mean is $2P - 1$ in units of $\frac12\hbar$.

(a) The means are 0.6, 0.8 and 0. The mean along $z$ is zero, so both numbers have the size 0.707. The angle between the hands has $\cos\phi = 0.6$ and $\sin\phi = 0.8$, so $\phi = 53.1°$. The list is $(0.707,\; 0.707 \times (0.6 + 0.8i))$.

(b) The means are 0.6, 0 and 0.8. $|a|^2 = 0.9$ and $|b|^2 = 0.1$, so the sizes are 0.949 and 0.316. The mean along $y$ is zero, so $\phi$ is $0°$ or $180°$. The mean along $x$ is positive, so $\phi = 0$. Check: $2 \times 0.949 \times 0.316 = 0.60$.

(c) The means are 0.8, 0 and 0.8. For a list the squares of the three means add up to 1, by @eq:spn-mean-arrow. Here the sum is 1.28.

(d) All three means are zero. No arrow of length 1 has this property, so there is no list. Each atom may have a state, but the beam is a mixture of atoms with different states. A list describes atoms that were all prepared in the same way, for example by a filter.
:::

::: answer exr:spn-fourth-axis
(a) It would need $\cos\phi = 0$ and $\sin\phi = 0$. (b) The chance along $z$ must be $\frac12$. (c) Two. (d) No direction is perpendicular to all three axes.
:::

::: solution exr:spn-fourth-axis
(a) The chance along $x$ is $\frac12(1 + \cos\phi)$, as in @der:spn-y. The bracket with $\lvert{+y}\rangle$ is $\frac12(1 - i\,e^{i\phi})$, and the square of its size is $\frac12(1 + \sin\phi)$. Both must be $\frac12$. So $\cos\phi = 0$ and $\sin\phi = 0$. But $\cos^2\phi + \sin^2\phi = 1$.

(b) A chance of $\frac12$ along $z$ gives both numbers the size $1/\sqrt2$. The first one can be made real, because a common phase does not count.

(c) Two. Next to $\pm z$ only $e^{i\phi} = \pm1$ is real. This is the pair $\pm x$.

(d) A chance of $\frac12$ means that the two directions are perpendicular. In space there is no fourth direction that is perpendicular to $x$, $y$ and $z$.
:::

::: answer exr:spn-read-table
(a) $c_0 = 2$ and $\mathbf{c} = (3, 4, 0)$. (b) 7 and $-3$. (c) $(1,\; 0.6 + 0.8i)/\sqrt2$. (d) 2.
:::

::: solution exr:spn-read-table
(a) Both entries on the diagonal are 2, so $c_0 = 2$ and $c_z = 0$. The entry at the lower left is $c_x + ic_y = 3 + 4i$.

(b) The arrow has the length 5. The values are $2 + 5 = 7$ and $2 - 5 = -3$.

(c) The larger value belongs to a spin along the arrow. It lies on the equator, $\theta = 90°$, and $e^{i\phi} = 0.6 + 0.8i$. By @eq:spn-n-state the list is $(1,\; 0.6 + 0.8i)/\sqrt2$. Test the first row: $2 + (3 - 4i)(0.6 + 0.8i) = 2 + 5 = 7$.

(d) The mean in $\lvert{+z}\rangle$ is the entry at the upper left, 2. A single result is 7 or $-3$, each with the probability $\frac12$.
:::

::: answer exr:spn-two-arrows
(b) The number $|\mathbf{a}|^2$. (c) For the same or the opposite direction. (d) For two directions at a right angle.
:::

::: solution exr:spn-two-arrows
(a) Multiply out. There are nine terms. The three terms with equal matrices give $a_xb_x + a_yb_y + a_zb_z = \mathbf{a}\cdot\mathbf{b}$. The terms with $\hat{\sigma}_x\hat{\sigma}_y$ and $\hat{\sigma}_y\hat{\sigma}_x$ give $(a_xb_y - a_yb_x)\,i\,\hat{\sigma}_z$. The bracket is the component along $z$ of $\mathbf{a}\times\mathbf{b}$. The other four terms give the components along $x$ and $y$ in the same way.

(b) $\mathbf{a}\times\mathbf{a} = 0$, so the square is the number $|\mathbf{a}|^2$. This is @der:spn-arrow-value.

(c) In the other order the cross product changes its sign, and the scalar product does not. So the operators commute if $\mathbf{a}\times\mathbf{b} = 0$. Then the two arrows lie on one line.

(d) If $\mathbf{a}\cdot\mathbf{b} = 0$, only the part with the cross product is left, and it changes its sign.
:::

::: answer exr:spn-circuit
(a) $2\sqrt{c_x^2 + c_z^2}/h$. (b) $\qty{5.4}{GHz}$. (c) $\qty{1.9}{GHz}$. (d) $\qty{2.8}{\micro A}$. (e) Each sense with the probability $\frac12$.
:::

::: solution exr:spn-circuit
(a) By @eq:spn-values the levels are $c_0 \pm |\mathbf{c}|$. Their distance is $2|\mathbf{c}|$, and as a frequency it is $2\sqrt{c_x^2 + c_z^2}/h$.

(b) At $x = 0$ the part $c_z$ is zero. The lowest point of the curve is $2|c_x|/h = \qty{5.4}{GHz}$.

(c) At $x = \qty{6}{\micro A}$ the distance is about $\qty{12.6}{GHz}$. So $2c_z/h = \sqrt{12.6^2 - 5.4^2} = \qty{11.4}{GHz}$. For each microampere this is $\qty{1.9}{GHz}$.

(d) $1.9\,x = 5.4$ gives $x = \qty{2.8}{\micro A}$. The distance there is $5.4 \times \sqrt2 = \qty{7.6}{GHz}$.

(e) The arrow points along $x$, so the lower state is $\lvert{+x}\rangle$ or $\lvert{-x}\rangle$, whichever has the lower energy. Both amplitudes have the same size. You find each sense in half of the measurements, although the energy is sharp.
:::

::: answer exr:spn-there-and-back
(a) $(1,\; 0.5 + 0.866i)/\sqrt2$. (b) $\theta = 106.3°$, $\phi = 180°$. (c) Along $-y$. (d) $(1,\; -0.5 - 0.866i)/\sqrt2$.
:::

::: solution exr:spn-there-and-back
(a) Half of $\theta$ is $45°$. So both sizes are $1/\sqrt2$, and $e^{i\,60°} = 0.5 + 0.866i$.

(b) $\cos\frac{\theta}{2} = 0.6$ gives $\frac{\theta}{2} = 53.1°$ and $\theta = 106.3°$. The sign of the second number is the phase $180°$. The spin points towards $-x$ and $16.3°$ below the equator.

(c) Take out the factor $i$: $(i, 1) = i\,(1, -i)$. This is $\lvert{-y}\rangle$.

(d) The opposite direction has $\theta = 90°$ and $\phi = 240°$. The bracket of the two states is $\frac12\bigl(1 + e^{-i\,60°}e^{i\,240°}\bigr) = \frac12(1 - 1) = 0$.
:::

::: answer exr:spn-globe
(a) $69°$ and $41°$. (b) On the equator. (c) $83°$. (d) 0.56.
:::

::: solution exr:spn-globe
(a) $\theta$ is counted from the North Pole, so $90° - 21° = 69°$ and $90° - 49° = 41°$. Hanoi has the list $(0.824,\; 0.566\,e^{i\,106°})$. Paris has $(0.937,\; 0.350\,e^{i\,2°})$.

(b) On the equator, where $\cos\theta = 0$. Singapore is close to it.

(c) With the latitudes $\beta_1$ and $\beta_2$ the scalar product is
$$ \sin\beta_1\sin\beta_2 + \cos\beta_1\cos\beta_2\cos(\phi_1 - \phi_2) = 0.270 + 0.934 \times 0.656 \times \cos 104° = 0.122 . $$
This is the cosine of $83°$.

(d) By @eq:spn-two-directions the probability is $\frac12(1 + 0.122) = 0.56$.
:::

::: answer exr:spn-three-rows
(a) 0.81. (b) 0.25. (c) 0. (d) 0.41.
:::

::: solution exr:spn-three-rows
(a) Three steps of $30°$. Each has the share $\cos^2 15° = 0.933$, and $0.933^3 = 0.81$.

(b) Two steps of $90°$ give $0.5^2 = 0.25$.

(c) The first step of $180°$ stops everything. The last filter has the direction of the first one, but nothing arrives there.

(d) The first filter passes half of the atoms from the oven. So $0.5 \times 0.81 = 0.41$.
:::

::: answer exr:spn-which-row
(a) 1 is for $180°$, 2 for $90°$, 3 for $0°$. (c) $45°$. (d) $60°$ and 0.56.
:::

::: solution exr:spn-which-row
(a) At $\beta = 0$ the filter in the middle is the same as the first one, so only the last step counts. It gives 0 for $180°$, 0.5 for $90°$ and 1 for $0°$. These are the curves 1, 2 and 3.

(b) The share is $\cos^2\frac{\beta}{2}$ for the first step, times the share of the second one. For $0°$ this is $\cos^4\frac{\beta}{2}$. For $90°$ it is $\cos^2\frac{\beta}{2}\cos^2\frac{90° - \beta}{2}$. For $180°$ it is $\cos^2\frac{\beta}{2}\sin^2\frac{\beta}{2} = \frac14\sin^2\beta$.

(c) The best angle is $45°$, with 0.73. The two steps are then equally large. If one step gets smaller by a little, the other one gets larger by the same angle. Near the end of its range the cosine falls faster, so you lose more than you win.

(d) Again the middle is best, $\beta = 60°$. Both steps have the share $\cos^2 30° = 0.75$, and $0.75^2 = 0.56$. Without the filter in the middle only $\cos^2 60° = 0.25$ would pass.
:::

::: answer exr:spn-real-filters
(b) About 247. (c) About 16. (d) 0.73.
:::

::: solution exr:spn-real-filters
(a) For a small angle $\epsilon$ in radians $\cos^2\epsilon \approx 1 - \epsilon^2$. Here $\epsilon = \pi/2N$. Each step loses $\pi^2/4N^2$, and $N$ steps lose about $\pi^2/4N$.

(b) $\pi^2/4N = 0.01$ gives $N = 247$.

(c) Now the total loss is about $\pi^2/4N + 0.01\,N$. The first part falls with $N$ and the second one grows. The sum is smallest when the two are equal: $N^2 = \pi^2/0.04 = 247$, so $N \approx 16$.

(d) $\bigl(\cos^2\frac{90°}{16}\bigr)^{16} \times 0.99^{16} = 0.857 \times 0.851 = 0.73$. More filters are not always better.
:::

::: hint exr:spn-longer-way
Write $\lvert{+z}\rangle$ with the two states along $x$. Multiply one of them by $e^{i\delta}$, and go back to the basis along $z$. For (c) take out the phase $e^{i\delta/2}$ first.
:::

::: answer exr:spn-longer-way
(a) $\frac12(1 + e^{i\delta},\; 1 - e^{i\delta})$. (b) $\sin^2\frac{\delta}{2}$; half a wavelength. (c) In the plane of $y$ and $z$, at the angle $\delta$ from $z$, towards $-y$. (d) 50 and 50.
:::

::: solution exr:spn-longer-way
(a) By @eq:spn-x $\lvert{+z}\rangle = (\lvert{+x}\rangle + \lvert{-x}\rangle)/\sqrt2$. Behind the second magnet the state is $(\lvert{+x}\rangle + e^{i\delta}\lvert{-x}\rangle)/\sqrt2$. With the lists of the two states this is $\frac12(1 + e^{i\delta},\; 1 - e^{i\delta})$.

(b) The probability is $\frac14\,|1 - e^{i\delta}|^2 = \frac12(1 - \cos\delta) = \sin^2\frac{\delta}{2}$. It is 1 for $\delta = 180°$. The way must be longer by half a wavelength, or by $1\frac12$, $2\frac12$ and so on.

(c) Take out $e^{i\delta/2}$. The first number is $\frac12(e^{-i\delta/2} + e^{i\delta/2}) = \cos\frac{\delta}{2}$. The second one is $\frac12(e^{-i\delta/2} - e^{i\delta/2}) = -i\sin\frac{\delta}{2}$. Compare with @eq:spn-n-state: $\theta = \delta$ and $\phi = -90°$. The arrow starts at $+z$ and runs towards $-y$ and on to $-z$. It turns around the axis $x$. So a longer way for one of the two beams turns the spin.

(d) The mean of $\sin^2\frac{\delta}{2}$ over all $\delta$ is $\frac12$. The last magnet shows 50 and 50, as if a detector had noted the way. Here nothing has noted it. But for a beam with many wavelengths the result looks the same.
:::
