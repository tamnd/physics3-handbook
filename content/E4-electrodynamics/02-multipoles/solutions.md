---
title: Solutions
---

## Check yourself

::: answer chk:mpl-ready
1. $V = qd\cos\theta/(4\pi\varepsilon_0r^2)$, with the dipole moment $p = qd$ pointing from $-q$ to $q$. It falls as $1/r^2$, one power faster than the potential of a charge.
2. The torque is $\mathbf{p}\times\mathbf{E}$, of size $pE\sin\theta$, and the energy is $-pE\cos\theta$. The dipole is at rest at $\theta = 0$ and at $\theta = 180°$, and only $\theta = 0$, along the field, is stable.
3. $P_0 = 1$, $P_1 = x$ and $P_2 = (3x^2 - 1)/2$. The set has no charge and no dipole moment, so the term in $1/r^3$ leads: $V = 2qd^2P_2(\cos\theta)/(4\pi\varepsilon_0r^3)$.
4. There are $2\ell + 1 = 5$. One of them is proportional to $3z^2 - 1$ on the unit sphere; another to $xy$.
5. The principal axes are the directions in which $I_{ij}$ acts on a vector as a number, its eigenvectors. A real symmetric matrix has real eigenvalues, and eigenvectors of different eigenvalues are at right angles, so there are always three axes at right angles.
:::

::: answer chk:mpl-expansion
1. $\mathbf{p} = qa(1, -1, 0)$. Each charge has one of $x$ and $y$ zero, so $Q_{xy} = 0$. Since $\mathbf{p} \ne 0$, $Q_{xy}$ changes with the origin: by @eq:mpl-shift-q a shift $\mathbf{a}$ gives $Q'_{xy} = -3qa(a_y - a_x)$, zero only when $a_x = a_y$.
2. Both are zero. A turn about the centre leaves the shell as it is, so $\mathbf{p}$ must be zero and $Q_{ij}$ must be a multiple of $\delta_{ij}$, which has no trace only if it is zero. The same holds at every order, so the field outside is that of a point charge $Q$ at the centre, as Gauss's law gives.
3. The water molecule is neutral, so by @eq:mpl-shift-p its dipole moment is the same about every point. The ion $\mathrm{OH}^-$ has the charge $-e$, so its moment changes by $e\mathbf{a}$ when the origin moves by $\mathbf{a}$. A moment of an ion means something only together with the point it is taken about, often its centre of mass.
:::

::: answer chk:mpl-dipole
1. $E_r = 2p\cos 45°/(4\pi\varepsilon_0r^3) = \qty{7.87e7}{V/m}$ and $E_\theta = \qty{3.93e7}{V/m}$. The field points at $\arctan(\tfrac{1}{2}\tan\theta) = 26.6°$ from $\hat{\mathbf{r}}$, toward larger $\theta$.
2. By @eq:mpl-dipole-force, $\mathbf{F} = p\,\partial\mathbf{E}/\partial s = -p\lambda/(2\pi\varepsilon_0s^2)\,\hat{\mathbf{s}}$. The dipole is pulled toward the wire, where the field is stronger, and the force falls as $1/s^2$.
3. $\mathcal{D}/\varepsilon_0 = \qty{0.113}{V}$, with the inside higher if the positive sheet faces in. The field outside is zero.
:::

::: answer chk:mpl-quadrupole
1. $Q_{xx} = Q_{yy} = 2qa^2$, $Q_{zz} = -4qa^2$, and the parts off the diagonal are zero. The charge at the origin adds nothing. The tensor is axial about $z$. A positive ring round a negative middle is a flattened charge, and $Q_{zz}$ is negative, as for an oblate body.
2. If the charge and the dipole moment are zero, neither. The energy @eq:mpl-energy-series of a quadrupole holds only the derivatives of the field, which are zero in a uniform field.
3. \qty{4.33}{\micro T}, against \qty{4.48}{\micro T} from the exact sum. The next term of the pair is smaller by $\tfrac{10}{3}(s/2r)^2$, which is \qty{3}{\%} for $s/r = 0.2$, so the far-field formula is good only while the discs are close together next to the distance.
:::

::: answer chk:mpl-spherical
1. $2\ell + 1 = 9$. A symmetric tensor of rank 4 in three dimensions has 15 components. Its traces form a symmetric tensor of rank 2, six numbers, and $15 - 6 = 9$.
2. $Q_{xz}$ and $Q_{yz}$, one of them or both. The diagonal parts and $Q_{xy}$ are zero.
3. The cube is the same after the inversion $\mathbf{r} \to -\mathbf{r}$, so every odd $\ell$ drops out. The term $\ell = 2$ drops out too, because a turn by $90°$ about each axis leaves the cube as it is, so the second derivatives of $V$ are all equal, and they add to zero. The first term after the constant is $\ell = 4$.
:::

::: answer chk:mpl-magnetic
1. $m = IL^2 = \qty{1.2e-3}{A.m^2}$. On the axis $B = 2\mu_0m/4\pi r^3 = \qty{1.92}{nT}$, and on the equator half of that, \qty{0.96}{nT}, pointing against $\mathbf{m}$. At \qty{50}{cm} the loop of \qty{2}{cm} is small, and its shape does not matter.
2. On the table the phone is on the equator of the disc. On the axis at the same distance the dipole field is twice as large, \qty{48.8}{\micro T}, and points along $\mathbf{m}$ instead of against it.
3. The lines of $\mathbf{E}$ start on the positive charge and end on the negative one, so between the charges, inside the ball, the field points from $+q$ to $-q$, against $\mathbf{p}$. The lines of $\mathbf{B}$ have no ends. They close through the loop, so inside the loop the field points along $\mathbf{m}$, and the return flux outside the loop is spread thin over a large region.
:::

::: answer chk:mpl-interaction
1. In the plane of a flat disc the field of the disc is vertical, \qty{3.05}{\micro T} downward, and a compass needle turns only in the horizontal plane. It does not turn. With the disc on its edge, north pole to the east, the compass is on the axis, where the field is $2\mu_0m/4\pi r^3 = \qty{6.1}{\micro T}$ toward the east. The needle turns east by $\arctan(6.1/40) = 8.7°$.
2. $U = -2p^2/4\pi\varepsilon_0r^3 = \qty{-2.56e-20}{J}$, about 6 times $k_\mathrm{B}T = \qty{4.14e-21}{J}$. So two neighbouring molecules line up against the shaking of heat. At \qty{0.3}{nm} the molecules are not small against their distance, and the point dipole is only a rough guide.
3. Slower, by half. The torque is set by the bulge and stays the same, but the angular momentum $C\omega$ doubles, so the same torque turns it at half the rate. A real Earth spinning faster would also have a larger bulge.
:::

## The expansion in 1/r

::: answer exr:mpl-cross
(a) $q = 0$, $\mathbf{p} = 0$, $Q_{xx} = -4qa^2$, $Q_{yy} = Q_{zz} = 2qa^2$, the rest zero: axial about $x$. (b) \qty{14.40}{mV} against \qty{14.29}{mV} on the $z$ axis; \qty{-28.80}{mV} against \qty{-29.09}{mV} on the $x$ axis. (c) None.
:::

::: solution exr:mpl-cross
(a) The total charge is $2q - q - q = 0$, and the two charges $-q$ sit at mirror points, so $\mathbf{p} = 0$. Each of them gives $-q(3a^2 - a^2) = -2qa^2$ to $Q_{xx}$ and $-q(0 - a^2) = qa^2$ to $Q_{yy}$ and to $Q_{zz}$. The charge at the origin gives nothing. So $Q_{xx} = -4qa^2$ and $Q_{yy} = Q_{zz} = 2qa^2$, with no trace and nothing off the diagonal. The tensor is axial about $x$, the line of the charges.

(b) On the $z$ axis, @eq:mpl-expansion gives
$$ V = \frac{Q_{zz}}{4\pi\varepsilon_0\cdot 2r^3} = \frac{qa^2}{4\pi\varepsilon_0r^3} = \frac{\qty{8.988e9}{N.m^2/C^2} \times \qty{1.602e-19}{C} \times \qty{1e-20}{m^2}}{\qty{1e-27}{m^3}} = \qty{14.40}{mV} . $$
The exact sum $2kq/r - 2kq/\sqrt{r^2 + a^2}$ is \qty{14.29}{mV}, so the quadrupole is high by \qty{0.75}{\%}. On the $x$ axis $V = Q_{xx}/(8\pi\varepsilon_0r^3) = \qty{-28.80}{mV}$, against the exact $2kq/r - kq/(r - a) - kq/(r + a) = \qty{-29.09}{mV}$, low by \qty{1.0}{\%}. Both errors are of the order $(a/r)^2 = \qty{1}{\%}$, the size of the next term that is not zero, $\ell = 4$. The term $\ell = 3$ is zero because the set is the same after the inversion.

(c) The charge and the dipole moment are zero, so by @eq:mpl-shift-q the quadrupole does not change either, and all three moments stay as they were.
:::

::: answer exr:mpl-shift
(c) $a_z = Q_{zz}/(4p)$, $a_x = Q_{xz}/(3p)$, $a_y = Q_{yz}/(3p)$. (d) A shift has three numbers and the quadrupole five; the two combinations $Q_{xx} - Q_{yy}$ and $Q_{xy}$ are fixed by the body.
:::

::: solution exr:mpl-shift
(a) About the new origin the charge $q_n$ sits at $\mathbf{x}_n - \mathbf{a}$. Expand each term of @eq:mpl-moments:
$$ 3(x_i - a_i)(x_j - a_j) - \lvert\mathbf{x} - \mathbf{a}\rvert^2\delta_{ij} = (3x_ix_j - r^2\delta_{ij}) - 3(x_ia_j + a_ix_j) + 2(\mathbf{x}\cdot\mathbf{a})\delta_{ij} + (3a_ia_j - a^2\delta_{ij}) . $$
Multiply by $q_n$ and add: the first bracket gives $Q_{ij}$, the next two give $\mathbf{p}$, and the last one gives $q$. That is @eq:mpl-shift-q.

(b) With $q = 0$ and $p_i = p\,\delta_{iz}$, the change is $\Delta Q_{ij} = -3p(\delta_{iz}a_j + a_i\delta_{jz}) + 2pa_z\delta_{ij}$. So $\Delta Q_{zz} = -4pa_z$, $\Delta Q_{xz} = -3pa_x$ and $\Delta Q_{yz} = -3pa_y$. On the other side $\Delta Q_{xx} = \Delta Q_{yy} = 2pa_z$ and $\Delta Q_{xy} = 0$, so $Q_{xx} - Q_{yy}$ and $Q_{xy}$ stay as they are.

(c) Ask that the three new values be zero: $a_z = Q_{zz}/(4p)$, $a_x = Q_{xz}/(3p)$ and $a_y = Q_{yz}/(3p)$. The first is the centre of the dipole of @sec:mpl-expansion; the other two move it across the axis.

(d) The quadrupole has five free numbers and the shift only three, so in general two are left. They are $Q_{xx} - Q_{yy}$ and $Q_{xy}$, the moments with $m = \pm 2$ about the axis of the dipole (@tbl:mpl-dictionary). These do not depend on the origin, and they say how the charge is spread round the axis of the dipole, which belongs to the body. Only a body whose charges are spread round that axis in the same way at every angle loses its whole quadrupole at the centre of the dipole.
:::

## The electric dipole

::: answer exr:mpl-dipole-lines
(c) $\theta = 54.7°$ and $125.3°$, where $3\cos^2\theta = 1$. (d) It is $8\sqrt{5/2} = 12.6$ times its value on the equator.
:::

::: solution exr:mpl-dipole-lines
(a) The function $1/r$ obeys Laplace's equation away from the origin, and so does each of its derivatives, since the derivatives can be taken in either order. $V = -\mathbf{p}\cdot\nabla(1/r)$ is a sum of three of them. Directly, take $\mathbf{p}$ along $z$, so $V \propto zr^{-3}$. With $\nabla^2r^n = n(n + 1)r^{n-2}$,
$$ \nabla^2(zr^{-3}) = z\,\nabla^2r^{-3} + 2\,\partial_zr^{-3} = 6zr^{-5} - 6zr^{-5} = 0 . $$

(b) Along a field line, $\mathrm{d}r/E_r = r\,\mathrm{d}\theta/E_\theta$, so $\mathrm{d}r/r = 2\cot\theta\,\mathrm{d}\theta$. This integrates to $\ln r = 2\ln\sin\theta + \text{constant}$, or $r = C\sin^2\theta$.

(c) $\mathbf{E}\cdot\mathbf{p}$ is proportional to $3(\mathbf{p}\cdot\hat{\mathbf{r}})^2 - p^2 = p^2(3\cos^2\theta - 1)$. It is zero at $\cos\theta = \pm 1/\sqrt{3}$, at $54.7°$ and $125.3°$. On these two cones the field is at right angles to $\mathbf{p}$, and $E_z = 0$.

(d) The size of the field is $p\sqrt{1 + 3\cos^2\theta}/(4\pi\varepsilon_0r^3)$. At the equator $r = C$ and the size is $p/(4\pi\varepsilon_0C^3)$. At $r = C/2$, $\sin^2\theta = 1/2$, so $\theta = 45°$ and the size is $\sqrt{5/2}\times 8\,p/(4\pi\varepsilon_0C^3)$. The field is 12.6 times its value on the equator, mostly because the line comes in closer.
:::

::: answer exr:mpl-steam
(a) \qty{1.97e25}{m^{-3}}. (b) $\langle\cos\theta\rangle = 4.0 \times 10^{-4}$, so \qty{2.5e-33}{C.m}. (c) $P = \qty{4.9e-8}{C/m^2}$ and $P/(\varepsilon_0E) = 5.5 \times 10^{-3}$. (d) It stays the same; it falls to $3.4 \times 10^{-3}$.
:::

::: solution exr:mpl-steam
(a) $n = P/(k_\mathrm{B}T) = \qty{101325}{Pa}/(\qty{1.381e-23}{J/K} \times \qty{373.15}{K}) = \qty{1.97e25}{m^{-3}}$.

(b) $pE = \qty{6.19e-24}{J}$ and $3k_\mathrm{B}T = \qty{1.55e-20}{J}$, so $\langle\cos\theta\rangle = 4.0 \times 10^{-4}$. Each molecule gives on average $p\langle\cos\theta\rangle = \qty{2.5e-33}{C.m}$ along the field.

(c) $P = n\,p\langle\cos\theta\rangle = \qty{4.9e-8}{C/m^2}$. With $\varepsilon_0E = \qty{8.85e-6}{C/m^2}$, the ratio is
$$ \frac{P}{\varepsilon_0E} = \frac{np^2}{3\varepsilon_0k_\mathrm{B}T} = 5.5 \times 10^{-3} . $$
The molecules turn little, but there are many of them.

(d) The field does not appear in the ratio, so doubling $E$ doubles $P$ and leaves the ratio as it is, while $pE$ stays small next to $k_\mathrm{B}T$. At fixed pressure $n$ goes as $1/T$, and the mean turn as $1/T$ too, so the ratio goes as $1/T^2$: it falls by $(373/473)^2 = 0.62$, to $3.4 \times 10^{-3}$. The measured value for steam is a little larger, since the field also shifts the charges inside each molecule. Chapter 3 calls the ratio the susceptibility.
:::

::: hint exr:mpl-steam
The pressure of a gas is $nk_\mathrm{B}T$.
:::

::: answer exr:mpl-disc-layer
(a) $V = -(\mathcal{D}/2\varepsilon_0)(1 - \lvert z\rvert/\sqrt{z^2 + R^2})$ for $z < 0$. (c) $p = \pi R^2\mathcal{D}$ along $+z$. (d) \qty{0.113}{V}; \qty{50.9}{mV}, \qty{16.5}{mV} and \qty{0.280}{mV}, against \qty{0.282}{mV} for the dipole; good to \qty{1}{\%} beyond about \qty{8.6}{cm}.
:::

::: solution exr:mpl-disc-layer
(a) From a point on the axis at the height $z > 0$, the disc fills the cone of half angle $\alpha$, with $\cos\alpha = z/\sqrt{z^2 + R^2}$. A cone of half angle $\alpha$ holds the solid angle $\Omega = 2\pi(1 - \cos\alpha)$, so @eq:mpl-layer gives
$$ V = \frac{\mathcal{D}}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) . $$
Below the disc the point faces the negative sheet, $\Omega$ has the other sign, and $V = -(\mathcal{D}/2\varepsilon_0)(1 - \lvert z\rvert/\sqrt{z^2 + R^2})$.

(b) As $z \to 0$ from above, $V \to \mathcal{D}/2\varepsilon_0$, and from below $V \to -\mathcal{D}/2\varepsilon_0$. The jump is $\mathcal{D}/\varepsilon_0$, as @eq:mpl-layer-jump says for any layer.

(c) For $z \gg R$, $1 - z/\sqrt{z^2 + R^2} \approx R^2/2z^2$, so $V \approx \mathcal{D}R^2/(4\varepsilon_0z^2)$. This is $p/(4\pi\varepsilon_0z^2)$, the potential of a dipole on its axis, with $p = \pi R^2\mathcal{D}$: the moment of each patch, $\mathcal{D}\,\mathrm{d}A$, added over the disc.

(d) The jump is $\qty{1e-12}{C/m}/\qty{8.854e-12}{F/m} = \qty{0.113}{V}$, and $\mathcal{D}/2\varepsilon_0 = \qty{56.5}{mV}$. At \qty{1}{mm} the bracket is $0.900$ and $V = \qty{50.9}{mV}$; at \qty{1}{cm} it is $0.293$ and $V = \qty{16.5}{mV}$; at \qty{10}{cm}, $V = \qty{0.280}{mV}$, against \qty{0.282}{mV} from (c). The ratio of the exact value to the far one is $1 - \tfrac{3}{4}R^2/z^2$ to first order, so the error is \qty{1}{\%} at $z = 8.6R$, about \qty{8.6}{cm}.
:::

::: hint exr:mpl-disc-layer
A cone of half angle $\alpha$ holds the solid angle $2\pi(1 - \cos\alpha)$.
:::

## The quadrupole

::: answer exr:mpl-ion-co2
(c) End on \qty{-0.103}{eV}, side on \qty{+0.051}{eV}; the difference is \qty{0.154}{eV}, or 6.0 $k_\mathrm{B}T$. The molecule points an oxygen end at the ion. (d) The point charges give \qty{-0.109}{eV} and \qty{+0.049}{eV}; the water molecule gives \qty{-0.223}{eV}.
:::

::: solution exr:mpl-ion-co2
(a) With the charge $Q'$ at $z = R$, the potential near the origin is $V_\mathrm{e} = Q'/(4\pi\varepsilon_0\lvert\mathbf{r} - R\hat{\mathbf{z}}\rvert)$, and its second derivative along the axis is $V_{zz} = 2Q'/(4\pi\varepsilon_0R^3)$. The gradient is axial about $z$, so @eq:mpl-quad-energy gives $U = Q_{zz}V_{zz}/4 = Q'\Theta/(4\pi\varepsilon_0R^3)$, with $Q_{zz} = 2\Theta$.

(b) Now the charge sits at $x = R$. The gradient is axial about $x$: $V_{xx} = 2Q'/(4\pi\varepsilon_0R^3)$ and $V_{yy} = V_{zz} = -Q'/(4\pi\varepsilon_0R^3)$. The quadrupole is axial about $z$, with $Q_{xx} = Q_{yy} = -\Theta$ and $Q_{zz} = 2\Theta$. Then
$$ Q_{ij}V_{ij} = \frac{Q'\Theta}{4\pi\varepsilon_0R^3}\,(-2 + 1 - 2) = -\frac{3Q'\Theta}{4\pi\varepsilon_0R^3} , $$
and with the factor $1/6$ of @eq:mpl-energy-series, $U = -Q'\Theta/(8\pi\varepsilon_0R^3)$.

(c) $e/(4\pi\varepsilon_0R^3) = \qty{1.15e19}{V/m^2}$ at \qty{0.5}{nm}, so end on $U = \qty{-1.65e-20}{J} = \qty{-0.103}{eV}$, and side on half of it with the other sign, \qty{+0.051}{eV}. The difference, \qty{0.154}{eV}, is 6.0 times $k_\mathrm{B}T = \qty{0.0259}{eV}$. The ion is near the negative oxygen end in the first case and near the positive carbon atom in the second. So the molecule turns an end toward a positive ion, and the ion holds it there most of the time.

(d) With $\delta = 0.332\,e$ at $b = \qty{116.0}{pm}$ the exact sums of three Coulomb energies are \qty{-0.109}{eV} end on and \qty{+0.049}{eV} side on. These are \qty{6}{\%} and \qty{4}{\%} from the quadrupole terms, since $b/R = 0.23$ is not small. A water molecule that points its oxygen at the ion has $U = -pe/(4\pi\varepsilon_0R^2) = \qty{-0.223}{eV}$, twice as much. Its energy also falls as $1/R^2$, not $1/R^3$.
:::

::: hint exr:mpl-ion-co2
In (b) the gradient is axial about the line to the charge, and the quadrupole about its own axis. Write both as diagonal matrices and add the products of their diagonals.
:::

::: answer exr:mpl-spheroid
(c) $a = \qty{7.69}{fm}$, $b = \qty{5.73}{fm}$, $a/b = 1.34$.
:::

::: solution exr:mpl-spheroid
(a) The map $x = x''$, $y = y''$, $z = (a/b)z''$ takes the ball of radius $b$ to the spheroid and multiplies every volume by $a/b$, so means over the volume are carried across unchanged. Over a ball of radius $b$, $\langle x''^2\rangle = \tfrac{1}{3}\langle r''^2\rangle = \tfrac{1}{3}\cdot\tfrac{3}{5}b^2 = b^2/5$, and the same for $y''$ and $z''$. So $\langle x^2\rangle = \langle y^2\rangle = b^2/5$ and $\langle z^2\rangle = (a/b)^2\,b^2/5 = a^2/5$.

(b) $3z^2 - r^2 = 2z^2 - x^2 - y^2$, so
$$ Q_0 = \frac{1}{e}\int\rho\,(3z^2 - r^2)\,\mathrm{d}V = Z\left(\frac{2a^2}{5} - \frac{2b^2}{5}\right) = \frac{2}{5}Z\,(a^2 - b^2) . $$

(c) $a^2 - b^2 = 5Q_0/(2Z) = 5 \times \qty{748}{fm^2}/142 = \qty{26.3}{fm^2}$. Divide by $a + b = \qty{13.42}{fm}$ to get $a - b = \qty{1.96}{fm}$. So $a = \qty{7.69}{fm}$, $b = \qty{5.73}{fm}$ and $a/b = 1.34$, a rugby ball a third longer than it is wide.

(d) The deuteron is one proton and one neutron, held loosely, far apart for most of the time. Its charge is that of one proton spread by the motion of the pair, not a uniform density with sharp edges. Its small quadrupole comes from a small part of its state in which the two nucleons turn about each other, and that has no picture as a solid spheroid.
:::

::: answer exr:mpl-gradient-turn
(b) $\tau = \tfrac{3}{8}Q_{zz}V_{zz}\sin 2\beta$; zero at $\beta = 0$, $90°$ and $180°$, and only $90°$ is stable. (c) \qty{-24.9}{kHz} at $90°$, \qty{74.7}{kHz} below the value at $\beta = 0$, \qty{49.8}{kHz}.
:::

::: solution exr:mpl-gradient-turn
(a) The gradient is $V_{ij} = V_{zz}\,\mathrm{diag}(-\tfrac{1}{2}, -\tfrac{1}{2}, 1)$, with no trace. Then
$$ Q_{ij}V_{ij} = \frac{Q_{zz}}{2}\left(3n_iV_{ij}n_j - V_{ii}\right) = \frac{3Q_{zz}V_{zz}}{2}\left(n_z^2 - \frac{n_x^2 + n_y^2}{2}\right) = \frac{3Q_{zz}V_{zz}}{2}\,P_2(\cos\beta) , $$
since $n_z = \cos\beta$ and $n_x^2 + n_y^2 = \sin^2\beta$. The term in @eq:mpl-energy-series is $Q_{ij}V_{ij}/6$, which gives $U = \tfrac{1}{4}Q_{zz}V_{zz}P_2(\cos\beta)$. At $\beta = 0$ it is @eq:mpl-quad-energy.

(b) With $\mathrm{d}P_2/\mathrm{d}\beta = -3\cos\beta\sin\beta$, the torque that drives $\beta$ up is
$$ \tau = -\frac{\mathrm{d}U}{\mathrm{d}\beta} = \frac{3}{8}\,Q_{zz}V_{zz}\sin 2\beta . $$
It is zero at $\beta = 0$, $90°$ and $180°$. For $Q_{zz}V_{zz} > 0$ the torque drives $\beta$ up between $0$ and $90°$ and down between $90°$ and $180°$, so $90°$ is stable and the axis lies across the gradient. That is where $P_2$, and so $U$, is least. For $Q_{zz}V_{zz} < 0$ the two ends of the axis are stable instead.

(c) At $\beta = 0$, $U/h = \qty{49.8}{kHz}$, from @ex:mpl-gradient without the rounding. At $90°$, $P_2 = -\tfrac{1}{2}$, so $U/h = \qty{-24.9}{kHz}$, and the difference is $\tfrac{3}{2} \times \qty{49.8}{kHz} = \qty{74.7}{kHz}$. A free deuteron does not lie still at $90°$: its spin is quantized, and the gradient shifts the levels of the spin, which is the splitting measured by radio waves.
:::

## Spherical moments

::: answer exr:mpl-inner-square
(a) $V \approx (4q/4\pi\varepsilon_0a)(1 - z^2/2a^2)$ along $z$ and $(4q/4\pi\varepsilon_0a)(1 + x^2/4a^2)$ along $x$. (c) Held in the plane, pushed out along $z$. (d) $\ell = 4$, with $m = \pm 4$.
:::

::: solution exr:mpl-inner-square
(a) Write the inner series as a sum of Legendre polynomials, $V = \sum_n q_n\sum_\ell r^\ell P_\ell(\cos\gamma_n)/(4\pi\varepsilon_0a^{\ell + 1})$, which is @eq:mpl-inside before the addition theorem. The term $\ell = 0$ is $4q/(4\pi\varepsilon_0a)$. The term $\ell = 1$ is zero, since the charges come in opposite pairs. Along $z$ every $\cos\gamma_n$ is zero, so the four values of $P_2$ are $-\tfrac{1}{2}$, and the term $\ell = 2$ is $-2qz^2/(4\pi\varepsilon_0a^3)$. Along $x$ the values of $\cos\gamma_n$ are $1$, $-1$, $0$ and $0$, the values of $P_2$ add to $1 + 1 - \tfrac{1}{2} - \tfrac{1}{2} = 1$, and the term is $+qx^2/(4\pi\varepsilon_0a^3)$.

(b) From (a), $V_{zz} = -4q/(4\pi\varepsilon_0a^3)$ and $V_{xx} = +2q/(4\pi\varepsilon_0a^3)$. A turn by $90°$ about $z$ gives $V_{yy} = V_{xx}$. The three add to zero.

(c) The energy of a positive test charge is $q_0V$. It rises in every direction in the plane, so the charge is held there, and it falls along $z$, so the charge is pushed out along the axis. The centre is a saddle, as Earnshaw's theorem asks.

(d) Along the diagonal each $\cos\gamma_n$ is $\pm 1/\sqrt{2}$, so each $P_2$ is $\tfrac{1}{4}$, and their sum is again $1$. The terms $\ell = 3$ are zero, since the set is the same after the inversion. For $\ell = 4$ the sum of $P_4(\cos\gamma_n)$ is $1 + 1 + \tfrac{3}{8} + \tfrac{3}{8} = 2.75$ along $x$ and $4P_4(1/\sqrt{2}) = -1.625$ along the diagonal. A turn by $90°$ about $z$ leaves the square as it is, so in the plane only $m = 0$ and $m = \pm 4$ can appear. The part $m = 0$ is the same at every $\varphi$, so the difference comes from $m = \pm 4$, the pattern $\cos 4\varphi$.
:::

::: hint exr:mpl-inner-square
$P_4(x) = (35x^4 - 30x^2 + 3)/8$.
:::

::: answer exr:mpl-magnet-pair
(b) On the $x$ axis, $B_z = -3\mu_0ms/(4\pi x^4)$ for $x > 0$; on the $z$ axis, $B_x = -3\mu_0ms/(4\pi z^4)$, horizontal, from the disc with north up toward the one with south up. (c) Only $\ell = 2$, $m = \pm 1$. (d) \qty{7.3}{\micro T}, against \qty{48.8}{\micro T} above one disc.
:::

::: solution exr:mpl-magnet-pair
(a) The two potentials differ only by the place of the dipole. For $r \gg s$,
$$ \Phi = \frac{m}{4\pi}\left(\frac{z}{\lvert\mathbf{r} - \tfrac{s}{2}\hat{\mathbf{x}}\rvert^3} - \frac{z}{\lvert\mathbf{r} + \tfrac{s}{2}\hat{\mathbf{x}}\rvert^3}\right) \approx -\frac{ms}{4\pi}\,\frac{\partial}{\partial x}\,\frac{z}{r^3} = \frac{3ms\,xz}{4\pi r^5} . $$

(b) $\partial\Phi/\partial x = (3ms/4\pi)(z/r^5 - 5x^2z/r^7)$ and $\partial\Phi/\partial z = (3ms/4\pi)(x/r^5 - 5xz^2/r^7)$. On the $x$ axis, $z = 0$, only the second is left, so $B_z = -3\mu_0ms/(4\pi x^4)$ for $x > 0$: vertical, as the phone of the opening reads it. On the $z$ axis, $x = 0$, only the first is left, so $B_x = -3\mu_0ms/(4\pi z^4)$ for $z > 0$. Straight above the pair the field is horizontal and points along $-x$. The lines leave the top of the disc with north up, at $x = s/2$, and arch over into the top of the other.

(c) $xz/r^2 = \sin\theta\cos\theta\cos\varphi$ is a combination of $Y_2^1$ and $Y_2^{-1}$ with nothing else, so the only moments are $q_{2,\pm 1}$. In Cartesian form the only part of the tensor that is not zero is $Q_{xz}$, as @tbl:mpl-dictionary pairs it.

(d) $3\mu_0ms/(4\pi z^4) = 3 \times 10^{-7} \times 0.244 \times 0.01/10^{-4}\ \unit{T} = \qty{7.3}{\micro T}$ at \qty{10}{cm} above. One disc on its axis gives $2\mu_0m/(4\pi z^3) = \qty{48.8}{\micro T}$, which is $2r/3s = 6.7$ times more. On the $x$ axis at \qty{10}{cm}, (b) gives the same \qty{7.3}{\micro T}, and the exact sum of the two dipole fields gives the \qty{7.4}{\micro T} of the opening.
:::

## Magnetic moments

::: answer exr:mpl-earth-current
(a) \qty{2.0e9}{A}. (b) \qty{4.5e16}{m^3}, a ball of radius \qty{221}{km}. (c) It is far above the Curie point.
:::

::: solution exr:mpl-earth-current
(a) A ring of radius $b$ has $m = I\pi b^2$, so $I = \qty{7.69e22}{A.m^2}/(\pi \times (\qty{3.48e6}{m})^2) = \qty{2.0e9}{A}$, two billion amperes.

(b) $V = m/M = \qty{7.69e22}{A.m^2}/\qty{1.7e6}{A/m} = \qty{4.5e16}{m^3}$. A ball of that volume has the radius $(3V/4\pi)^{1/3} = \qty{221}{km}$, small next to the core of radius \qty{3480}{km}.

(c) Iron loses its magnetization above its Curie point, \qty{770}{°C}, and the core is at several thousand degrees. Only the outer few tens of kilometres of the Earth are cool enough to hold a magnetization, and their rocks hold far less iron. The field comes from currents in the liquid iron of the outer core, kept going by its flow.
:::

::: answer exr:mpl-cube-loop
(c) $\mathbf{a} = L^2(1, -1, 1)$. (d) $m = \qty{6.93e-4}{A.m^2}$ along $(1, -1, 1)/\sqrt{3}$, and \qty{0.139}{nT} at \qty{1}{m} along it.
:::

::: solution exr:mpl-cube-loop
(a) Move the origin by $\mathbf{b}$, so $\mathbf{r}'$ becomes $\mathbf{r}' - \mathbf{b}$. The vector area changes by $-\tfrac{1}{2}\mathbf{b}\times\oint\mathrm{d}\mathbf{l}'$, and $\oint\mathrm{d}\mathbf{l}' = 0$ for a closed loop.

(b) For a flat loop put the origin in its plane. Then $\tfrac{1}{2}\mathbf{r}'\times\mathrm{d}\mathbf{l}'$ is the area of the thin triangle from the origin to the element, times the normal, and the triangles add up to the area inside the loop.

(c) For straight sides, $\mathbf{a} = \tfrac{1}{2}\sum\mathbf{r}_k\times\mathbf{r}_{k+1}$ over the corners. With the origin at the first corner the terms are $(0, 0, L^2)$, $(L^2, -L^2, 0)$, $(0, -L^2, L^2)$ and $(L^2, 0, 0)$, and two are zero. Half the sum is $L^2(1, -1, 1)$. The three faces at $(L, 0, L)$ are $x = L$, $y = 0$ and $z = L$. The loop is their edge, and with the normals that the direction of the current gives by the right-hand rule they are $L^2\hat{\mathbf{x}}$, $-L^2\hat{\mathbf{y}}$ and $L^2\hat{\mathbf{z}}$. Their sum is the same. By Stokes's theorem any surface with the loop as its edge gives the same vector area.

(d) $m = I\sqrt{3}L^2 = \qty{6.93e-4}{A.m^2}$, along the diagonal $(1, -1, 1)/\sqrt{3}$. On that line at \qty{1}{m}, $B = 2\mu_0m/4\pi r^3 = \qty{1.39e-10}{T}$.
:::

::: answer exr:mpl-muonium
(a) \qty{4464.2}{MHz}. (b) $2.0 \times 10^{-4}$ too high. (c) The muon is a point, with no spread of charge or moment.
:::

::: solution exr:mpl-muonium
(a) In @eq:mpl-hyperfine put $\mu_\mu$ for $\mu_\mathrm{p}$. Then $\Delta E/h = \qty{4529.3}{MHz}$. The factor for the density is $(1 + 1/206.768)^{-3} = 0.98563$, which gives \qty{4464.2}{MHz}. The muon is lighter than the proton, so this factor matters more than for hydrogen.

(b) $(4464.2 - 4463.3)/4463.3 = 2.0 \times 10^{-4}$.

(c) The proton is a body of about \qty{0.84}{fm} with its charge and its moment spread out, and the cloud of the electron overlaps it. Part of the miss for hydrogen comes from that structure, which the contact term leaves out. The muon is a point, as far as any experiment can tell. Its miss comes only from small effects of relativity and from the radiative corrections of quantum electrodynamics, which can be computed. Those corrections are of the order of $\alpha^2 = 5 \times 10^{-5}$ and $\alpha(m_\mathrm{e}/m_\mu)$, which gives the size of the miss.
:::

## Moments in fields

::: answer exr:mpl-two-turn
(b) Head to tail, $U = -2p^2/4\pi\varepsilon_0r^3$, is the minimum; side by side and opposite, $U = -p^2/4\pi\varepsilon_0r^3$, is a saddle. (d) \qty{-11.9}{mJ} head to tail, \qty{-5.95}{mJ} side by side.
:::

::: solution exr:mpl-two-turn
(a) With $\hat{\mathbf{r}} = \hat{\mathbf{x}}$, $\mathbf{p}_1\cdot\mathbf{p}_2 = p^2\cos(\theta_1 - \theta_2) = p^2(\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2)$ and $(\mathbf{p}_1\cdot\hat{\mathbf{r}})(\mathbf{p}_2\cdot\hat{\mathbf{r}}) = p^2\cos\theta_1\cos\theta_2$. @eq:mpl-two-dipoles gives the result.

(b) The torques are $-\partial U/\partial\theta_1$ and $-\partial U/\partial\theta_2$. Both vanish when the dipoles are along the line or across it: $\theta_1, \theta_2 \in \{0, 90°, 180°, 270°\}$ with both along or both across. Along and the same way, $U = -2$ in units of $p^2/4\pi\varepsilon_0r^3$, the lowest value the expression can take. Across and opposite, put $\theta_1 = 90° + \alpha$ and $\theta_2 = -90° + \beta$. To second order $U = -1 + \tfrac{1}{2}(\alpha^2 + \beta^2) + 2\alpha\beta$. Its matrix of second derivatives has the eigenvalues 3 and $-1$, so turning the two dipoles by equal angles in opposite senses, $\alpha = -\beta$, lowers $U$: a saddle. That turn brings both toward the same direction along the line. Along and opposite, $U = +2$, and across and the same way, $U = +1$, are a maximum and a saddle.

(c) Side by side and opposite is a saddle, so the pair can lower its energy by turning both discs toward the line, onto their edges, which ends head to tail. A light pair can do it. A heavier pair has to lift its centre of mass to stand on edge, and the table and the weight hold it flat.

(d) $\mu_0m^2/4\pi r^3 = 10^{-7} \times 0.244^2/10^{-6}\ \unit{J} = \qty{5.95e-3}{J}$. Head to tail, twice that.
:::

::: answer exr:mpl-tide-height
(c) \qty{0.54}{m} for the Moon, \qty{0.25}{m} for the Sun. (d) The continents, the depth of the oceans, and resonance in bays.
:::

::: solution exr:mpl-tide-height
(a) The potential of $M'$ at the point $\mathbf{r}$ near the centre is $-GM'/\lvert\mathbf{d} - \mathbf{r}\rvert = -(GM'/d)\sum(r/d)^\ell P_\ell(\cos\theta)$. The term $\ell = 0$ is a constant. The term $\ell = 1$ is a uniform field that moves the Earth as a whole. The term $\ell = 2$ is the tide.

(b) On the surface, $gh + \Phi_\mathrm{t}(R)$ is constant, so $h = (GM'R^2/gd^3)P_2(\cos\theta) + \text{const} = (M'/M)(R^4/d^3)P_2(\cos\theta) + \text{const}$. The constant keeps the volume of water fixed.

(c) $P_2$ runs from 1 under the body to $-\tfrac{1}{2}$ at right angles, so the range is $\tfrac{3}{2}(M'/M)(R^4/d^3)$. For the Moon, $1.5 \times 0.0123 \times (\qty{6.371e6}{m})^4/(\qty{3.844e8}{m})^3 = \qty{0.54}{m}$. For the Sun, $M'/M = 332\,946$ and the range is \qty{0.25}{m}.

(d) The bulge would have to run round the Earth in a day, at about \qty{460}{m/s} at the equator. A long wave in an ocean \qty{4}{km} deep travels at only $\sqrt{gH} \approx \qty{200}{m/s}$, and the continents stand in the way. The real tide is a set of waves that turn round points of no tide in each ocean. Where a bay has a natural period near \qty{12.4}{h}, the tide in it builds up by resonance, as in the Bay of Fundy. The solid Earth also yields to the tide, which lowers the tide measured against the ground.
:::

::: answer exr:mpl-mars
(a) 7.5 arcseconds a year, one turn in about 173 000 years. (b) $GM'/d^3 = \qty{8.6e-16}{s^{-2}}$, 0.077 of $n^2$.
:::

::: solution exr:mpl-mars
(a) $\omega = 2\pi/\qty{88643}{s} = \qty{7.088e-5}{rad/s}$, and $n = 2\pi/\qty{5.935e7}{s} = \qty{1.0587e-7}{rad/s}$. Then
$$ \Omega_\mathrm{p} = \frac{3n^2H\cos\varepsilon}{2\omega} = \qty{1.152e-12}{rad/s} , $$
which is \qty{3.64e-5}{rad}, or 7.5 arcseconds, a year. A full turn takes $1\,296\,000/7.5 = 173\,000$ years. Mars has no large moon, so its precession is slower than that of the Earth, though its bulge is larger.

(b) $GM'/d^3 = \qty{7.09e5}{m^3/s^2}/(\qty{9.376e6}{m})^3 = \qty{8.6e-16}{s^{-2}}$, which is 0.077 of $n^2 = \qty{1.12e-14}{s^{-2}}$. But the torque goes as $\sin\beta\cos\beta$, with $\beta$ the angle between the axis and the line to the body. Phobos goes round almost in the plane of the equator, where $\beta$ is near $90°$ all the time, so it pulls on the bulge almost evenly from all sides, and the torque is nearly zero.
:::

## The lab

::: answer exr:mpl-lab-offset
(b) $-2.73$ at \qty{3}{cm} and $-2.94$ at \qty{15}{cm}. (c) The line meets the $r$ axis at $r = -\delta$. (d) The same by fraction: $-4r/(r + \delta)$.
:::

::: solution exr:mpl-lab-offset
(a) $|B_z| = C/(r + \delta)^3$, so $\ln|B_z| = \ln C - 3\ln(r + \delta)$ and $\mathrm{d}\ln|B_z|/\mathrm{d}\ln r = -3r/(r + \delta)$.

(b) $-3 \times 3/3.3 = -2.73$ and $-3 \times 15/15.3 = -2.94$. The slope is wrong by the fraction $\delta/r$, which is largest at the close points, and a fit through them carries that error.

(c) $|B_z|^{-1/3} = C^{-1/3}(r + \delta)$, a straight line in $r$. Its slope gives $C$, and so $m$, and it crosses the $r$ axis at $r = -\delta$. A plot of $|B_z|^{-1/3}$ against $r$ shows the offset at once, and a fit with $\delta$ free removes it.

(d) For the pair the local slope is $-4r/(r + \delta)$, wrong by the same fraction $\delta/r$: $-3.64$ at \qty{3}{cm}. Measured from the midpoint, the offset of the pair is the offset of the mark, so both slopes need the same correction.
:::
