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

::: answer chk:spn-field
1. $\qty{28.0}{GHz/T} \times \qty{0.34}{T} = \qty{9.52}{GHz}$, a microwave.
2. It does not move at all. This is a state with one sharp energy, and it has only one hand.
3. The rates are $\qty{28.0}{GHz/T}$ and $\qty{42.6}{MHz/T}$, so the electron is about 660 times faster. The signs of $\gamma$ are opposite, so the two turn in opposite senses.
:::

::: answer chk:spn-full-turn
1. Yes. Each turn gives the factor $-1$, around any axis, and $(-1)(-1) = 1$.
2. $P_1 = \frac12(1 + \cos 60°) = 0.75$. The second detector gets nothing for $0°$, $720°$, $1440°$ and so on.
3. The same as without any field. Both parts have the factor $-1$, so it is a common sign.
:::

::: answer chk:spn-two-spins
1. A triplet state. It is a sum of $\lvert 1, 1\rangle$ and $\lvert 1, -1\rangle$, and both have the total spin 1.
2. $P_{++} = \frac12\sin^2 30° = 0.125$, so in about 125 of 1000 pairs.
3. $\frac12$. The bracket with the singlet is $1/\sqrt2$.
:::

::: answer chk:spn-space
1. 0.36, at every place where you can find the atom.
2. $2 \times 3^2 = 18$.
3. Join the two beams exactly, without any trace of the path, and ask along $x$. If each atom were up or down, a magnet along $x$ would show one half and one half. It shows the old answer every time.
:::

::: answer chk:spn-belt
1. No. One turn is left, and 1 is an odd number.
2. At the buckle. It must not turn on the way, so watch the arrow on it.
3. $(-1)^5 = -1$.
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

::: answer exr:spn-scanner
(a) $\qty{128}{MHz}$. (b) $\qty{5.3e-7}{eV}$ and $\qty{2.3}{m}$. (c) About 10.
:::

::: solution exr:spn-scanner
(a) $\qty{42.6}{MHz/T} \times \qty{3.0}{T} = \qty{128}{MHz}$.

(b) $\Delta E = h\nu = \qty{4.136e-15}{eV.s} \times \qty{1.28e8}{Hz} = \qty{5.3e-7}{eV}$. The wavelength is $c/\nu = \qty{2.3}{m}$, longer than most patients.

(c) The ratio $\Delta E/k_\mathrm{B}T$ is $2.0 \times 10^{-5}$, so the upper level has the share $1 - 2.0 \times 10^{-5}$ of the lower one. Each level holds about half a million protons. The difference is half a million times $2.0 \times 10^{-5}$, which is about 10.

(d) The body is about 60 percent water. A gram of it holds about $4 \times 10^{22}$ protons in its water. Ten of each million make $4 \times 10^{17}$ in a gram. Together their moments give a signal that a coil can receive.
:::

::: answer exr:spn-bl
(a) 6.6. (b) About $24°$. (c) $\qty{0.10}{\micro T}$.
:::

::: solution exr:spn-bl
(a) The spin makes $\qty{29.2}{MHz/T} \times \qty{50}{\micro T} = 1460$ turns in a second. The flight takes $\qty{10}{m}/\qty{2200}{m/s} = \qty{4.5}{ms}$. This is 6.6 turns.

(b) The slower neutron flies 1 percent longer. It makes 0.066 turns more, and that is $24°$.

(c) $5°$ is $\frac{1}{72}$ of a turn. The field must be smaller by the factor $6.6 \times 72 = 477$, so $\qty{50}{\micro T}/477 = \qty{0.10}{\micro T}$. Such rooms exist. Their walls are made of a metal that leads the field around them.
:::

::: answer exr:spn-read-precession
(a) About $\qty{0.74}{\micro s}$; a muon. (b) $40°$ or $140°$. (c) $-60°$. (d) A magnet along $z$.
:::

::: solution exr:spn-read-precession
(a) The lowest places lie at 0.25, 0.98 and $\qty{1.72}{\micro s}$. One turn takes $\qty{0.74}{\micro s}$, so the rate is $\qty{1.35}{MHz}$. Divide by $\qty{10}{mT}$: $\qty{135}{MHz/T}$. This is a muon. A proton would need $\qty{2.3}{\micro s}$ for a turn, a neutron $\qty{3.4}{\micro s}$ and an electron only $\qty{3.6}{ns}$.

(b) The share is $\frac12(1 + \sin\theta\cos\phi)$. It swings between 0.18 and 0.82, so $\sin\theta = 0.64$. This gives $\theta = 40°$ or $140°$.

(c) The first dot is at 0.66, so $\cos\phi_0 = 0.32/0.64 = 0.5$ and $\phi_0 = \pm60°$. For a positive $\gamma$ the angle falls with the time, $\phi = \phi_0 - \omega_\mathrm{L}t$. From $+60°$ it would first go to $0°$, and the share would grow. The share falls, so $\phi_0 = -60°$. After a third of a turn $\phi$ is $-180°$, and there the share is lowest.

(d) A magnet along $z$. It shows $+\frac12\hbar$ with the probability $\cos^2 20° = 0.88$ for $40°$, and with 0.12 for $140°$.
:::

::: answer exr:spn-tilted-field
(a) Along $+x$. (d) Only for $\beta = 90°$.
:::

::: solution exr:spn-tilted-field
(a) The arrow keeps its $45°$ to the field. After half a turn it stands on the other side of the field, and there lies $+x$.

(b) For $180°$ the operator is $-i\,\hat{\sigma}_{\mathbf{n}}$ with $\hat{\sigma}_{\mathbf{n}} = (\hat{\sigma}_x + \hat{\sigma}_z)/\sqrt2$. $\hat{\sigma}_x$ makes $(0, 1)$ of $(1, 0)$, and $\hat{\sigma}_z$ leaves it as it is. The result is $-i\,(1, 1)/\sqrt2$, which is $\lvert{+x}\rangle$ with a common factor.

(c) Now $\hat{\sigma}_{\mathbf{n}} = \sin\beta\,\hat{\sigma}_x + \cos\beta\,\hat{\sigma}_z$. In @eq:spn-turn only the part with $\hat{\sigma}_x$ leads from $\lvert{+z}\rangle$ to $\lvert{-z}\rangle$. The amplitude is $-i\sin\beta\sin\frac{\alpha}{2}$ with $\alpha = \omega_\mathrm{L}t$. Square its size.

(d) The largest value is $\sin^2\beta$. It is 1 only for $\beta = 90°$, a field across the spin. A field with a part along the spin never turns it upside down completely.
:::

::: answer exr:spn-plate
(a) Twisted, with the elbow up. (b) As at the start. (d) It gets the factor $-1$ and then $+1$.
:::

::: solution exr:spn-plate
(a) The plate is back, but your arm is twisted, and the elbow points up. You cannot get it straight without turning the plate.

(b) The twist is gone, and the arm is as it was. The plate has made two full turns in the same sense.

(c) Your shoulder is the book, your arm is the belt, and the hand with the plate is the buckle.

(d) After the first turn the state has the factor $-1$, and after the second one $+1$.
:::

::: answer exr:spn-which-neutron
(a) At $\qty{2.4e-4}{T.m}$, by $720°$. (b) $\qty{3500}{m/s}$ and $\qty{0.113}{nm}$. (c) $\qty{0.057}{nm}$.
:::

::: solution exr:spn-which-neutron
(a) The dots are back at 1 for $B\ell = \qty{2.4e-4}{T.m}$. By @eq:spn-paths this is $\alpha = 720°$.

(b) One turn needs $\qty{1.2e-4}{T.m}$. By @eq:spn-angle $v = \qty{29.2}{MHz/T} \times \qty{1.2e-4}{T.m} = \qty{3500}{m/s}$. The wavelength is $h/(mv) = \qty{0.113}{nm}$.

(c) Your friend takes $\qty{2.4e-4}{T.m}$ for one turn. This gives twice the speed, $\qty{7000}{m/s}$, and half the wavelength, $\qty{0.057}{nm}$.

(d) Measure the wavelength without the spin. Send the beam to a crystal whose planes have a known distance, and find the angle at which it is reflected. You can also measure the speed with the time of flight.
:::

::: hint exr:spn-no-repair
For (a) write down what each half turn does to the signs of $x$, $y$ and $z$. For (c) use $\hat{\sigma}_y\hat{\sigma}_x = -i\,\hat{\sigma}_z$ from @eq:spn-products.
:::

::: answer exr:spn-no-repair
(b) $+1$ or $-1$. (c) $\lambda_z$ would have to be $+i$ or $-i$.
:::

::: solution exr:spn-no-repair
(a) Half a turn around $x$ makes $(x, -y, -z)$ of $(x, y, z)$. Half a turn around $y$ changes the signs of the first and the third number, and the result is $(-x, -y, z)$. This is half a turn around $z$.

(b) $\hat{U}_x^2 = \lambda_x^2\,\hat{\sigma}_x^2 = \lambda_x^2$. It must be 1, so $\lambda_x = \pm1$. The same holds for the two others.

(c) $\hat{U}_y\hat{U}_x = \lambda_x\lambda_y\,\hat{\sigma}_y\hat{\sigma}_x = -i\,\lambda_x\lambda_y\,\hat{\sigma}_z$. This is $\hat{U}_z$ if $\lambda_z = -i\,\lambda_x\lambda_y$. With the values of (b) the right side is $+i$ or $-i$. But by (b) $\lambda_z$ is $+1$ or $-1$. Both together are impossible.

(d) With $-i$ in all three places, each square is $-1$, and $\hat{U}_y\hat{U}_x = -\hat{U}_z$. The operators follow the turns of the arrow only up to a sign. You can push this sign from one place to another. You cannot remove it everywhere.
:::

::: answer exr:spn-total
(a) $(\cos\frac{\vartheta}{2},\; \sin\frac{\vartheta}{2},\; 0,\; 0)$. (c) $180°$, with $\frac12$. (d) In one of four cases.
:::

::: solution exr:spn-total
(a) The first spin has the list $(1, 0)$ and the second one $(\cos\frac{\vartheta}{2}, \sin\frac{\vartheta}{2})$. Multiply them. In the order $++$, $+-$, $-+$, $--$ the amplitudes are $\cos\frac{\vartheta}{2}$, $\sin\frac{\vartheta}{2}$, 0 and 0.

(b) The bracket with the singlet (@eq:spn-singlet) is $\frac{1}{\sqrt2}\sin\frac{\vartheta}{2}$. Its square is $\frac12\sin^2\frac{\vartheta}{2} = \frac14(1 - \cos\vartheta)$.

(c) At $180°$ it is $\frac12$. The pair is then in the state $\lvert{+}{-}\rangle$, and this is $(\lvert 1, 0\rangle + \lvert 0, 0\rangle)/\sqrt2$. In the singlet no spin has a direction of its own. So two spins with a direction each can never be a pure singlet.

(d) The mean of $\cos\vartheta$ over all directions is zero, so the probability is $\frac14$. You can see it without a calculation: there are four basis states, and one of them is the singlet.
:::

::: answer exr:spn-three-sources
(a) The same: one spin passes and the other is stopped. (b) 1 is the source of $\lvert 1, 0\rangle$, 2 the source with the coin, 3 the source of singlets. (c) $\frac12$ for $\lvert 1, 0\rangle$, $\frac14$ for the coin and 0 for the singlet. (d) The third one.
:::

::: solution exr:spn-three-sources
(a) In all three one spin is up along $z$ and the other is down, half of the time in each order. The filters never let both pass. This measurement cannot tell the sources apart.

(b) In each source the left spin passes with the probability $\frac12$. Look at the right spin after that. For the singlet it is in the state $\lvert{-x}\rangle$. For $\lvert 1, 0\rangle$ the bracket with $\lvert{+x}\rangle$ on the left leaves $\lvert{+}\rangle + \lvert{-}\rangle$ on the right, and this is $\lvert{+x}\rangle$. With the coin it is $\lvert{+z}\rangle$ or $\lvert{-z}\rangle$, equally often. The angle from the right filter to $+x$ is $90° - \beta$. So
$$ P_{++} = \tfrac14(1 - \sin\beta) , \qquad \tfrac14(1 + \sin\beta) , \qquad \tfrac14 $$
for the singlet, for $\lvert 1, 0\rangle$ and for the coin. These are the curves 3, 1 and 2.

(c) Put in $\sin 90° = 1$: 0, $\frac12$ and $\frac14$.

(d) The third source. There each spin has its direction from the start. In a singlet the two results along $x$ are opposite as well, and with the coin they have nothing to do with each other.
:::

::: answer exr:spn-short-arrow
(a) 0.36. (b) $0.48\,s\,\hbar$, 0 and $-0.14\,\hbar$. (c) 1, 0.56 and 0.28, in units of $\frac12\hbar$. (d) Only for $s = 1$.
:::

::: solution exr:spn-short-arrow
(a) $0.6^2 = 0.36$, because $f$ is normalized.

(b) By @eq:spn-overlap $\langle S_x\rangle = \hbar \times 0.6 \times 0.8 \times s = 0.48\,s\,\hbar$. For $S_y$ the imaginary part of the same integral counts, and it is zero. $\langle S_z\rangle = \frac12\hbar\,(0.36 - 0.64) = -0.14\,\hbar$.

(c) In units of $\frac12\hbar$ the length is $\sqrt{(0.96\,s)^2 + 0.28^2}$. This gives 1.00, 0.56 and 0.28.

(d) A spin that points somewhere has an arrow of length 1 (@eq:spn-mean-arrow). So it holds only for $s = 1$, when $f$ and $g$ are the same function. In the other cases the spin is joined to the place. The atom as a whole has a sharp state, but its spin has no list of its own. It is like one spin of a singlet.
:::

::: hint exr:spn-overlap
A bell curve with the spread $\sigma$ is $e^{-z^2/2\sigma^2}/(\sigma\sqrt{2\pi})$, and its root has $e^{-z^2/4\sigma^2}$. For (a) add the two exponents and sort by powers of $z$. For (b) you may use that the mean of $\cos\kappa z$ over a bell curve is $e^{-\kappa^2\sigma^2/2}$.
:::

::: answer exr:spn-overlap
(c) $\qty{0.57}{ns}$ and $1.7 \times 10^{-9}$; the turning. (d) $\qty{4.0}{\micro m}$.
:::

::: solution exr:spn-overlap
(a) By @eq:spn-overlap you need $\hbar\int\psi_+^*\psi_-\,\mathrm{d}z$. The product of the two roots has the exponent
$$ -\frac{(z - \frac{d}{2})^2 + (z + \frac{d}{2})^2}{4\sigma^2} = -\frac{z^2}{2\sigma^2} - \frac{d^2}{8\sigma^2} . $$
The first part is the bell curve again, and its integral is 1. The second part is a number. With the factor $\frac12$ of the two roots $\frac{1}{\sqrt2}$ you get $\frac12\hbar\,e^{-d^2/8\sigma^2}$.

(b) Now $\psi_+^*\psi_- = \frac12\,g^2\,e^{i\kappa z}$. The real part of its integral is half of the mean of $\cos\kappa z$ over the bell curve. This gives $\frac12\hbar\,e^{-\kappa^2\sigma^2/2}$.

(c) $|\gamma|$ is $2\pi \times \qty{28.0}{GHz/T} = \qty{1.76e11}{s^-1.T^-1}$. So $t = 1/(|\gamma|G\sigma) = \qty{0.57}{ns}$. By then $d = \qty{5.2e4}{m/s^2} \times (\qty{5.7e-10}{s})^2 = \qty{1.7e-14}{m}$, and $d/\sigma = 1.7 \times 10^{-9}$. The exponent of (a) is still zero for all practical purposes. The turning takes the answer away.

(d) The probability of $+\frac12\hbar$ is $\frac12(1 + e^{-d^2/8\sigma^2})$. It is 0.99 if the exponential is 0.98. Then $d^2/8\sigma^2 = 0.0202$ and $d = 0.40\,\sigma = \qty{4.0}{\micro m}$. So the packets need not lie exactly on top of each other. The turning must be taken back much better.
:::
