---
title: Solutions
---

## Check yourself

::: answer chk:opi-ready
1. $1/s_\mathrm{i} = 1/50 - 1/75 = 1/150$, so $s_\mathrm{i} = \qty{150}{mm}$ and $m = -150/75 = -2.0$.
2. $P = 1/(-0.40) = -2.5\ \mathrm{D}$. The pair has $3.0 + 1.5 = 4.5\ \mathrm{D}$, so $f = \qty{0.22}{m}$.
3. $1/s_\mathrm{i} = 1/100 - 1/60 = -1/150$, so $s_\mathrm{i} = -\qty{150}{mm}$. The image is virtual and upright, with $m = +2.5$.
4. $\mathsf{L}(f)\,\mathsf{T}(d)$ has the rows $(1,\ \qty{0.20}{m})$ and $(-\qty{10}{m^{-1}},\ -1)$.
5. $0.52^\circ = 0.52 \times \pi/180 = \qty{9.1}{mrad}$. The image is $f\theta = \qty{9.1}{mm}$ tall.
:::

::: answer chk:opi-eye
1. By @eq:opi-retina, $h' = 16.7 \times 1.45 \times 10^{-3} = \qty{0.024}{mm}$, or \qty{24}{\micro m}.
2. $1/0.50 = 2.0\ \mathrm{D}$.
3. $1/0.40 = 2.5\ \mathrm{D}$.
4. A diverging lens. The eye has too much power, so the image of a far object lies in front of the retina. The diverging lens takes power away, and the image moves back onto the retina.
5. $P = -1/2.0 = -0.50\ \mathrm{D}$.
:::

::: answer chk:opi-magnifier
1. $f = 1/20 = \qty{50}{mm}$, and $M_\mathrm{A} = 250/50 = 5.0$.
2. $M_\mathrm{A} = 1 + 5.0 = 6.0$. $1/s_\mathrm{o} = 1/50 + 1/250$, so $s_\mathrm{o} = \qty{41.7}{mm}$.
3. The size of the image on the retina depends on the angle at the eye. Through the lens the angle is $h/f$, larger than $h/d_\mathrm{np}$, so the image on the retina is larger.
4. Without the lens, the eye can bring a small object no closer than its near point and still see it sharp. So the near point gives the largest useful angle without the lens.
:::

::: answer chk:opi-microscope
1. $M_\mathrm{A} = -10 \times 15 = -150$.
2. $m_\mathrm{o} = -160/8.0 = -20$. The object sits at $s_\mathrm{o} = 8.0 \times 168/160 = \qty{8.40}{mm}$.
3. An object inside $F$ gives a virtual image, so the objective makes no real image in the tube for the eyepiece. An object a little outside $F$ gives a real image far behind the lens, and so a large one.
4. $\mathrm{NA} = 1.515 \times \sin 60^\circ = 1.31$.
:::

::: answer chk:opi-telescope
1. $M_\mathrm{A} = -1200/20 = -60$, and the lenses are \qty{1220}{mm} apart.
2. $D_\mathrm{ep} = 80/60 = \qty{1.33}{mm}$.
3. $M_\mathrm{A} = -400/(-40) = +10$, and the tube is $400 - 40 = \qty{360}{mm}$ long.
4. About $60^\circ/30 = 2^\circ$.
5. The diameter of the objective sets how much light the telescope collects. The magnification is $-f_\mathrm{o}/f_\mathrm{e}$, so a shorter $f_\mathrm{e}$ gives a larger magnification.
:::

::: answer chk:opi-camera
1. $N = 35/10 = 3.5$, so the lens is at f/3.5.
2. By @eq:opi-exposure, $t = \qty{16}{ms} \times (4/8)^2 = \qty{4.0}{ms}$.
3. f/2 lets in $(16/2)^2 = 64 = 2^6$ times more light, six stops more.
4. By @eq:opi-dof, $1/s$ runs from $0.25 - 0.10 = 0.15\ \mathrm{m}^{-1}$ to $0.35\ \mathrm{m}^{-1}$. The sharp zone runs from \qty{2.9}{m} to \qty{6.7}{m}.
:::

::: answer chk:opi-resolution
1. $\theta_\mathrm{R} = 1.22 \times 550 \times 10^{-9}/0.100 = 6.7 \times 10^{-6}$ rad, or $1.4''$.
2. By @eq:opi-airy-radius, $r_\mathrm{A} = 1.22 \times 0.55 \times 4 = \qty{2.7}{\micro m}$.
3. By @eq:opi-microscope-limit, $d_\mathrm{min} = 0.61 \times 550/0.25 = \qty{1340}{nm}$, or \qty{1.3}{\micro m}.
4. $\qty{3.0}{m} \times 5 \times 2.91 \times 10^{-4} = \qty{4.4}{mm}$.
5. The lens blurs each point into an Airy disc. When the pixels are already smaller than the disc, still smaller pixels only sample the same blur more finely.
:::

::: answer chk:opi-telescope-lab
1. The wall is not at infinity, so the objective makes its image a little beyond its focal plane, \qty{102.2}{mm} behind it instead of \qty{101.8}{mm}.
2. $|M_\mathrm{A}| = 7.88/2 = 3.94$.
3. $|M_\mathrm{A}| = 40/10 = 4.0$.
4. The objective makes a real image upside down, and the eyepiece, a magnifier, does not turn it back. So $M_\mathrm{A}$ is negative, as @eq:opi-telescope says.
:::

## The eye

::: answer exr:opi-reduced-eye
(a) \qty{1.67}{mm}, upside down. (b) $0.06\ \mathrm{D}$, nearly zero, so the image of a far object lies far behind the retina.
:::

::: solution exr:opi-reduced-eye
(a) The tree covers $\theta = 6.0/60 = \qty{0.10}{rad}$. By @eq:opi-retina, its image is $16.7 \times 0.10 = \qty{1.67}{mm}$ tall, upside down.

(b) Now $n_1 = 1.333$ and $n_2 = 4/3 = 1.3333$. The power is $(n_2 - n_1)/R = 0.0003/(\qty{5.56e-3}{m}) = 0.06\ \mathrm{D}$, nearly zero. The surface that gave $60\ \mathrm{D}$ in air hardly bends the light, so the image of a far object lies far behind the retina. In a real eye the lens still gives about $20\ \mathrm{D}$, which is much too little.
:::

::: answer exr:opi-near-point-age
(a) \qty{0.10}{m} at 20, \qty{0.25}{m} at 45 and \qty{1.0}{m} at 60. (b) At least $+1.5\ \mathrm{D}$. (c) A little more power, such as $+2.0\ \mathrm{D}$, leaves some accommodation in reserve.
:::

::: solution exr:opi-near-point-age
(a) The near point is $1/10 = \qty{0.10}{m}$ at 20, $1/4 = \qty{0.25}{m}$ at 45 and $1/1 = \qty{1.0}{m}$ at 60.

(b) A page at \qty{0.40}{m} needs $1/0.40 = 2.5\ \mathrm{D}$ of accommodation. The eye has $1.0\ \mathrm{D}$, so the glasses must give at least $+1.5\ \mathrm{D}$.

(c) With $+1.5\ \mathrm{D}$ the eye must hold all its accommodation for as long as it reads, and the muscle tires. A little more power, such as $+2.0\ \mathrm{D}$, leaves some accommodation in reserve.
:::

::: answer exr:opi-myope-near
(a) $8.0\ \mathrm{D}$. (b) The near point moves out from \qty{10}{cm} to \qty{12.5}{cm}. (c) The print covers a larger angle, and the eye needs $2.0\ \mathrm{D}$ of accommodation in place of $4.0\ \mathrm{D}$.
:::

::: solution exr:opi-myope-near
(a) The far point needs $1/0.50 = 2.0\ \mathrm{D}$ more than a normal eye, and the near point $1/0.10 = 10\ \mathrm{D}$. The amplitude is $10 - 2.0 = 8.0\ \mathrm{D}$.

(b) The eye sees sharp the images that lie between \qty{0.10}{m} and \qty{0.50}{m}. The nearest object makes its image at $s_\mathrm{i} = -\qty{0.10}{m}$, so $1/s_\mathrm{o} = -2.0 + 1/0.10 = 8.0$, and $s_\mathrm{o} = \qty{0.125}{m}$. The near point moves out from \qty{10}{cm} to \qty{12.5}{cm}.

(c) Without the lenses, the print can come to \qty{10}{cm}, so it covers a larger angle at the eye. The eye also needs less accommodation at \qty{0.25}{m}, $4.0 - 2.0 = 2.0\ \mathrm{D}$ in place of $4.0\ \mathrm{D}$.
:::

::: answer exr:opi-bifocal
(a) \qty{0.40}{m}. (b) $-1.5\ \mathrm{D}$. (c) $+2.0\ \mathrm{D}$. The two parts differ by $3.5\ \mathrm{D}$.
:::

::: solution exr:opi-bifocal
(a) The far point needs $1/0.67 = 1.5\ \mathrm{D}$ more than a normal eye. With $1.0\ \mathrm{D}$ of accommodation, the near point needs $2.5\ \mathrm{D}$ and lies at $1/2.5 = \qty{0.40}{m}$.

(b) The upper part must take away the extra $1.5\ \mathrm{D}$, so it has $-1.5\ \mathrm{D}$.

(c) With $s_\mathrm{o} = \qty{0.25}{m}$ and $s_\mathrm{i} = -\qty{0.50}{m}$, the thin lens equation gives $P = 1/0.25 - 1/0.50 = +2.0\ \mathrm{D}$. The image at \qty{0.50}{m} lies between the near point, \qty{0.40}{m}, and the far point, \qty{0.67}{m}, so the eye can focus on it. The two parts differ by $3.5\ \mathrm{D}$.
:::

## The magnifier

::: answer exr:opi-loupe
(a) \qty{25}{mm}. (b) $M_\mathrm{A} = 11$, with the object \qty{22.7}{mm} from the lens. (c) \qty{0.32}{mrad} without the loupe and \qty{3.2}{mrad} through it.
:::

::: solution exr:opi-loupe
(a) $f = 250/10 = \qty{25}{mm}$.

(b) $M_\mathrm{A} = 1 + 10 = 11$. $1/s_\mathrm{o} = 1/25 + 1/250$, so $s_\mathrm{o} = \qty{22.7}{mm}$.

(c) Without the loupe the hair covers $0.08/250 = \qty{0.32}{mrad}$ at the near point, about the limit of the eye. Through the loupe it covers $0.08/25 = \qty{3.2}{mrad}$, ten times the limit, so the eye sees its width and its surface.
:::

::: answer exr:opi-magnifier-eye
(b) $M_\mathrm{A} = 1 + (d_\mathrm{np} - \ell)/f$. (c) As close to the lens as possible.
:::

::: solution exr:opi-magnifier-eye
(a) The rays from a point in the focal plane leave the lens parallel to the ray through the centre. That ray makes the angle $h/f$ with the axis. So every ray from the top of the object reaches the eye at the angle $h/f$, wherever the eye is.

(b) The image lies $d_\mathrm{np} - \ell$ in front of the lens, so $s_\mathrm{i} = -(d_\mathrm{np} - \ell)$. Its height is $h(d_\mathrm{np} - \ell)/s_\mathrm{o}$, and the eye sees it at the angle $h(d_\mathrm{np} - \ell)/(s_\mathrm{o}d_\mathrm{np})$. Divide by $\theta_0 = h/d_\mathrm{np}$:
$$ M_\mathrm{A} = \frac{d_\mathrm{np} - \ell}{s_\mathrm{o}} = (d_\mathrm{np} - \ell)\left(\frac{1}{f} + \frac{1}{d_\mathrm{np} - \ell}\right) = 1 + \frac{d_\mathrm{np} - \ell}{f} . $$

(c) $M_\mathrm{A}$ falls as $\ell$ grows, so the eye should be as close to the lens as possible. With $\ell = 0$ the result is @eq:opi-magnifier-near.
:::

::: answer exr:opi-two-readers
(a) 1.0 for the child and 10 for the person of 60. (b) The gain depends on the near point of the reader.
:::

::: solution exr:opi-two-readers
(a) Through the lens both readers see the angle $h/f = h/\qty{100}{mm}$. The child can see the object sharp at \qty{100}{mm} without help, so the ratio is $100/100 = 1.0$. The person of 60 sees it at \qty{1.0}{m}, so the ratio is $1000/100 = 10$.

(b) The person of 60 gains ten times, and the child gains nothing. The gain depends on the near point of the reader. A standard near point makes the numbers on different magnifiers comparable.
:::

## The microscope

::: answer exr:opi-low-power
(a) $m_\mathrm{o} = -10$ and $M_\mathrm{A} = -100$. (b) $s_\mathrm{o} = \qty{17.6}{mm}$, with the lenses \qty{201}{mm} apart. (c) \qty{3.0}{mrad}.
:::

::: solution exr:opi-low-power
(a) $m_\mathrm{o} = -160/16 = -10$, and $M_\mathrm{A} = -10 \times 250/25 = -100$.

(b) The image lies $16 + 160 = \qty{176}{mm}$ behind the objective, so $s_\mathrm{o} = 16 \times 176/160 = \qty{17.6}{mm}$. The lenses are $16 + 160 + 25 = \qty{201}{mm}$ apart.

(c) At the near point the cell covers $7.5 \times 10^{-3}/250 = \qty{3.0e-5}{rad}$. The microscope multiplies this by 100, so the cell covers \qty{3.0}{mrad}.
:::

::: answer exr:opi-immersion
(a) The critical angle is $41.1^\circ$, so the ray is totally reflected. (b) $\mathrm{NA} = 1.00$. (c) $50.2^\circ$, and $\mathrm{NA} = 1.31$.
:::

::: solution exr:opi-immersion
(a) The critical angle of the glass is $\arcsin(1/1.52) = 41.1^\circ$. The ray meets the surface at $50^\circ$, more than the critical angle, so it is totally reflected.

(b) Only the rays inside the critical angle leave, so the largest half-angle in the glass is $41.1^\circ$. Then $\mathrm{NA} = 1.52 \sin 41.1^\circ = 1.00$, and a real dry objective stays below this.

(c) Snell's law gives $1.515 \sin\alpha = 1.52 \sin 50^\circ = 1.164$, so $\alpha = 50.2^\circ$. The ray goes on almost straight. A cone of half-angle $60^\circ$ in the oil gives $\mathrm{NA} = 1.515 \sin 60^\circ = 1.31$.
:::

::: answer exr:opi-bead-microscope
(a) $f = \qty{0.731}{mm}$ and $M_\mathrm{A} = 342$. (b) \qty{0.23}{mm} from the surface of the bead.
:::

::: solution exr:opi-bead-microscope
(a) $f = 1.52 \times 1.0/(4 \times 0.52) = \qty{0.731}{mm}$. With the image at infinity, $M_\mathrm{A} = 250/0.731 = 342$.

(b) The object must sit at the focal point in front of the bead, \qty{0.731}{mm} from the centre. That is $0.731 - 0.50 = \qty{0.23}{mm}$ from the surface.

(c) The bead magnifies almost as much as the microscope of @ex:opi-microscope with one piece of glass and two surfaces. But the object and the eye must almost touch it, and the field is tiny. The microscope leaves \qty{4.1}{mm} between the object and the objective, lets the eye rest at the eyepiece, and changes its magnification with a new eyepiece.
:::

## The telescope

::: answer exr:opi-reversed
(a) $-90$. (b) $-0.011$, so the house looks 90 times smaller. (c) Upside down, with less detail than the eye sees.
:::

::: solution exr:opi-reversed
(a) $M_\mathrm{A} = -900/10 = -90$.

(b) The light now enters through the lens of \qty{10}{mm}, which does the work of the objective. The lens of \qty{900}{mm} is the eyepiece. Then $M_\mathrm{A} = -10/900 = -0.011$. The house looks 90 times smaller.

(c) $M_\mathrm{A}$ is still negative, so the image is upside down. It shows less detail than the eye, because every angle is 90 times smaller.
:::

::: answer exr:opi-telescope-matrix
(b) $x = f_\mathrm{e}(f_\mathrm{o} + f_\mathrm{e})/f_\mathrm{o}$. (c) $D_\mathrm{ep} = Df_\mathrm{e}/f_\mathrm{o}$.
:::

::: solution exr:opi-telescope-matrix
(a) Write $d = f_\mathrm{o} + f_\mathrm{e}$. First
$$ \mathsf{T}(d)\,\mathsf{L}(f_\mathrm{o}) = \begin{pmatrix} 1 - d/f_\mathrm{o} & d \\ -1/f_\mathrm{o} & 1 \end{pmatrix} . $$
The lens $\mathsf{L}(f_\mathrm{e})$ leaves the upper row and adds $-1/f_\mathrm{e}$ times the upper row to the lower row:
$$ \mathsf{M} = \begin{pmatrix} 1 - d/f_\mathrm{o} & d \\ -1/f_\mathrm{o} - (1 - d/f_\mathrm{o})/f_\mathrm{e} & 1 - d/f_\mathrm{e} \end{pmatrix} . $$
With $d = f_\mathrm{o} + f_\mathrm{e}$, $1 - d/f_\mathrm{o} = -f_\mathrm{e}/f_\mathrm{o}$ and $1 - d/f_\mathrm{e} = -f_\mathrm{o}/f_\mathrm{e}$. The lower left entry is $-1/f_\mathrm{o} + 1/f_\mathrm{o} = 0$. This is @eq:opi-telescope-matrix.

(b) From the objective, the gap $d$ and the eyepiece give the matrix $\mathsf{L}(f_\mathrm{e})\,\mathsf{T}(d)$, with the upper row $(1,\ d)$ and the lower row $(-1/f_\mathrm{e},\ 1 - d/f_\mathrm{e})$. A further gap $x$ adds $x$ times the lower row to the upper row. The upper right entry is $d + x(1 - d/f_\mathrm{e})$. A ray with $h = 0$ reaches the height $\big(d + x(1 - d/f_\mathrm{e})\big)\alpha$, which is zero for
$$ x = \frac{d}{d/f_\mathrm{e} - 1} = \frac{f_\mathrm{e}(f_\mathrm{o} + f_\mathrm{e})}{f_\mathrm{o}} . $$
This $x$ does not depend on $\alpha$, so every ray from the centre of the objective crosses the axis there. That point is the image of the centre of the objective, the centre of the exit pupil.

(c) The two rays at $\pm D/2$ with the same angle leave at the heights $M_{11}(\pm D/2) + M_{12}\alpha$. Their distance is $|M_{11}|D = Df_\mathrm{e}/f_\mathrm{o}$, the width $D_\mathrm{ep}$ of @eq:opi-exit-pupil.
:::

::: hint exr:opi-telescope-matrix
In (b) the ray starts at the height 0. Use the matrix $\mathsf{T}(x)\,\mathsf{L}(f_\mathrm{e})\,\mathsf{T}(f_\mathrm{o} + f_\mathrm{e})$ and set its upper right entry to zero. In (c) take two rays of one beam, at the heights $\pm D/2$ with the same angle.
:::

::: answer exr:opi-binocular-choice
(a) \qty{5.0}{mm} and \qty{5.25}{mm}. (b) The whole beam of the $10 \times 50$, and 91 per cent of the beam of the $8 \times 42$. (c) About $5^\circ$ and $6.3^\circ$. The $8 \times 42$ is easier to keep on a moving bird.
:::

::: solution exr:opi-binocular-choice
(a) $50/10 = \qty{5.0}{mm}$ and $42/8 = \qty{5.25}{mm}$.

(b) The pupil of \qty{5}{mm} takes in the whole beam of the $10 \times 50$. It takes in $(5/5.25)^2 = 91$ per cent of the beam of the $8 \times 42$, so that pair wastes a little light.

(c) The true fields are about $50^\circ/10 = 5^\circ$ and $50^\circ/8 = 6.3^\circ$. The $8 \times 42$ shows more sky and magnifies the shake of the hands less, so it is easier to keep on a moving bird.
:::

::: answer exr:opi-erector
(a) $m = -1$, so $I_2$ is upright and of the size of $I_1$. (b) $M_\mathrm{A} = +20$, with the eyepiece \qty{725}{mm} from the objective against \qty{525}{mm}.
:::

::: solution exr:opi-erector
(a) $m = -100/100 = -1$. The objective turns the image upside down, and the third lens turns it again, so $I_2$ is upright and of the same size as $I_1$.

(b) $I_2$ has the size of $I_1$, so the angle at the eye is the same as before, and $|M_\mathrm{A}| = 500/25 = 20$. The image is upright, so $M_\mathrm{A} = +20$. The eyepiece now stands $500 + 100 + 100 + 25 = \qty{725}{mm}$ from the objective, against \qty{525}{mm} before.

(c) The prisms fold the long path of the light into a short case, and they lose almost no light at their reflecting faces.
:::

::: answer exr:opi-galileo-tube
(a) $M_\mathrm{A} = +20$, in a tube \qty{950}{mm} long. (b) \qty{1050}{mm}, and $M_\mathrm{A} = -20$. (c) A virtual image \qty{47.5}{mm} in front of the eyepiece, inside the tube.
:::

::: solution exr:opi-galileo-tube
(a) $M_\mathrm{A} = -1000/(-50) = +20$. The tube is $1000 - 50 = \qty{950}{mm}$ long.

(b) With $f_\mathrm{e} = +\qty{50}{mm}$, the lenses are $1000 + 50 = \qty{1050}{mm}$ apart, and $M_\mathrm{A} = -20$.

(c) The objective is \qty{950}{mm} in front of the eyepiece. Then $1/s_\mathrm{i} = 1/(-50) - 1/950 = -20/950$, so $s_\mathrm{i} = -\qty{47.5}{mm}$. The image is virtual and lies \qty{47.5}{mm} in front of the eyepiece, inside the tube. The eye cannot reach that place. The pupil of the eye then limits the beams. The eye sees only the beams that pass through both the objective and its own pupil. So the field of view is small.
:::

## The camera

::: answer exr:opi-stops-ring
(a) f/2. (b) f/4, and the time grows by 4. (c) Two stops.
:::

::: solution exr:opi-stops-ring
(a) $N = 50/25 = 2.0$, so the lens is at f/2.

(b) $N = 50/12.5 = 4.0$. By @eq:opi-exposure the time must grow by $(4/2)^2 = 4$.

(c) Each stop halves the light, and $4 = 2^2$, so the change is two stops.
:::

::: answer exr:opi-sunny-sixteen
(a) \qty{1.2}{ms} at f/5.6 and \qty{0.31}{ms} at f/2.8. (b) \qty{0.13}{ms}, about 1/8000 of a second. (c) \qty{40}{ms}, \qty{4.9}{ms} and \qty{1.2}{ms}. Only f/2.8 stays below \qty{2}{ms}.
:::

::: solution exr:opi-sunny-sixteen
(a) By @eq:opi-exposure, $t = \qty{10}{ms} \times (5.6/16)^2 = \qty{1.2}{ms}$ at f/5.6, and $t = \qty{10}{ms} \times (2.8/16)^2 = \qty{0.31}{ms}$ at f/2.8.

(b) $t = \qty{10}{ms} \times (1.8/16)^2 = \qty{0.13}{ms}$, about 1/8000 of a second.

(c) Each time grows four times: \qty{40}{ms} at f/16, \qty{4.9}{ms} at f/5.6 and \qty{1.2}{ms} at f/2.8. Only f/2.8 stays below \qty{2}{ms}.
:::

::: answer exr:opi-hyperfocal
(a) $s_\mathrm{H} = \qty{2.9}{m}$, sharp from \qty{1.5}{m} to infinity. (b) \qty{13}{m}, sharp from \qty{6.5}{m}. (c) The time grows by 20. The Airy disc at f/8 is \qty{11}{\micro m} across, well below \qty{29}{\micro m}.
:::

::: solution exr:opi-hyperfocal
(a) By @eq:opi-hyperfocal, $s_\mathrm{H} = (0.026)^2/(8 \times 29 \times 10^{-6}) = \qty{2.9}{m}$. Focused there, the lens shows everything from \qty{1.5}{m} to infinity sharp.

(b) $s_\mathrm{H} = (0.026)^2/(1.8 \times 29 \times 10^{-6}) = \qty{13}{m}$, and the sharp zone runs from \qty{6.5}{m} to infinity.

(c) The exposure time grows by $(8/1.8)^2 = 20$, more than four stops, so a moving subject or a shaking hand blurs the photo more. By @eq:opi-airy-radius the Airy disc at f/8 has a radius of \qty{5.4}{\micro m} and a diameter of \qty{11}{\micro m}. That is still well below $b_\mathrm{c} = \qty{29}{\micro m}$, so diffraction costs little at f/8.
:::

::: answer exr:opi-blur-exact
(b) From $s_\mathrm{o}s_\mathrm{H}/(s_\mathrm{H} + s_\mathrm{o})$ to $s_\mathrm{o}s_\mathrm{H}/(s_\mathrm{H} - s_\mathrm{o})$. (c) For $s_\mathrm{o} = s_\mathrm{H}$, from $s_\mathrm{H}/2$ to infinity. For $s_\mathrm{o} = s_\mathrm{H}/3$, from $s_\mathrm{H}/4$ to $s_\mathrm{H}/2$.
:::

::: solution exr:opi-blur-exact
(a) The cone of light from the point is $D$ wide at the lens and has its tip at $s'_\mathrm{i}$. At the sensor, at $s_\mathrm{i}$, similar triangles give
$$ b = D\,\frac{|s_\mathrm{i} - s'_\mathrm{i}|}{s'_\mathrm{i}} = D s_\mathrm{i} \left| \frac{1}{s'_\mathrm{i}} - \frac{1}{s_\mathrm{i}} \right| . $$
The thin lens equation for the two points gives $1/s'_\mathrm{i} - 1/s_\mathrm{i} = 1/s_\mathrm{o} - 1/s$, so $b = D s_\mathrm{i}\,|1/s - 1/s_\mathrm{o}|$ with no approximation. With $s_\mathrm{i} \approx f$ and $D = f/N$, this is @eq:opi-blur.

(b) By @eq:opi-hyperfocal, @eq:opi-dof reads $|1/s - 1/s_\mathrm{o}| \le 1/s_\mathrm{H}$. The limits are $1/s = 1/s_\mathrm{o} \pm 1/s_\mathrm{H} = (s_\mathrm{H} \pm s_\mathrm{o})/(s_\mathrm{o}s_\mathrm{H})$, so the zone runs from $s_\mathrm{o}s_\mathrm{H}/(s_\mathrm{H} + s_\mathrm{o})$ to $s_\mathrm{o}s_\mathrm{H}/(s_\mathrm{H} - s_\mathrm{o})$.

(c) Behind the focus the zone reaches $s_\mathrm{o}^2/(s_\mathrm{H} - s_\mathrm{o})$, and in front $s_\mathrm{o}^2/(s_\mathrm{H} + s_\mathrm{o})$, which is less. For $s_\mathrm{o} = s_\mathrm{H}$ the zone runs from $s_\mathrm{H}/2$ to infinity. For $s_\mathrm{o} = s_\mathrm{H}/3$ it runs from $s_\mathrm{H}/4$ to $s_\mathrm{H}/2$. It reaches $s_\mathrm{H}/12$ in front of the focus and $s_\mathrm{H}/6$ behind it, twice as far.
:::

::: hint exr:opi-blur-exact
In (a) write $s_\mathrm{i}/s'_\mathrm{i} - 1 = s_\mathrm{i}(1/s'_\mathrm{i} - 1/s_\mathrm{i})$, and use the thin lens equation for both points. In (b) the two limits are $1/s = 1/s_\mathrm{o} \pm 1/s_\mathrm{H}$.
:::

## How fine a detail

::: answer exr:opi-double-star
(a) $2.77''$, $1.98''$ and $0.69''$. The refractor and the reflector show two stars, and the binoculars barely. (b) At least 24.
:::

::: solution exr:opi-double-star
(a) By @eq:tel-rayleigh, $\theta_\mathrm{R} = 1.22 \times 550 \times 10^{-9}/0.050 = 1.34 \times 10^{-5}$ rad, or $2.77''$, for the binoculars. The refractor gives $1.98''$ and the reflector $0.69''$. The refractor and the reflector show the pair apart. For the binoculars the pair lies at $0.90\,\theta_\mathrm{R}$. The sum still dips a little between the stars, as @fig:opi-exr-double-star shows, so a sharp eye may barely see two stars.

(b) $1' = 60''$, so the angles must grow by $60/2.5 = 24$ at least.
:::

::: answer exr:opi-satellite
(a) \qty{6.4}{cm}. (b) No. (c) $D = \qty{11}{m}$.
:::

::: solution exr:opi-satellite
(a) $\theta_\mathrm{R} = 1.22 \times 500 \times 10^{-9}/2.4 = 2.54 \times 10^{-7}$ rad. At \qty{250}{km} this covers $\qty{2.5e5}{m} \times 2.54 \times 10^{-7} = \qty{6.4}{cm}$.

(b) No. The strokes, \qty{14}{mm} wide, are far below \qty{6.4}{cm}. Even a whole letter covers only about one Airy disc, so each letter is a blur.

(c) $D = 1.22 \times 500 \times 10^{-9} \times \qty{2.5e5}{m}/\qty{0.014}{m} = \qty{11}{m}$, larger than any mirror that a satellite carries.
:::

::: answer exr:opi-phone-pixels
(a) \qty{1.21}{\micro m}. (b) 1.7 large pixels, or about 3.4 small pixels. (c) The phone then samples the image like the sensor of 12 megapixels.
:::

::: solution exr:opi-phone-pixels
(a) By @eq:opi-airy-radius, $r_\mathrm{A} = 1.22 \times 0.55 \times 1.8 = \qty{1.21}{\micro m}$.

(b) The disc is \qty{2.42}{\micro m} across, so it covers $2.42/1.41 = 1.7$ large pixels or $2.42/0.70 \approx 3.4$ small pixels.

(c) Four pixels in a square make one pixel $2 \times 0.70 = \qty{1.40}{\micro m}$ wide, the same as the large pixels. The phone then samples the image like the sensor of 12 megapixels. It loses the finest detail that the small pixels could record, down to the Airy disc. In dim light the noise hides that detail anyway.
:::

::: answer exr:opi-microscope-colour
(a) \qty{0.22}{\micro m} in blue light and \qty{0.32}{\micro m} in red light. (b) At least about 330.
:::

::: solution exr:opi-microscope-colour
(a) By @eq:opi-microscope-limit, $d_\mathrm{min} = 0.61 \times 450/1.25 = \qty{220}{nm}$, or \qty{0.22}{\micro m}, in blue light. In red light it is $0.61 \times 650/1.25 = \qty{320}{nm}$.

(b) At \qty{25}{cm}, $1'$ is \qty{73}{\micro m}. So $M_\mathrm{A} = 73/0.22 \approx 330$ at least.

(c) $d_\mathrm{min}$ goes as $\lambda/\mathrm{NA}$. A short wavelength makes the numerator small, and oil makes the numerical aperture large.
:::

::: answer exr:opi-snellen-room
(a) \qty{17.5}{mm}. (b) \qty{4.4}{mm}. (c) 6/30.
:::

::: solution exr:opi-snellen-room
(a) The letter covers $5'$ at \qty{12}{m}, so it is $\qty{12}{m} \times 5 \times 2.91 \times 10^{-4} = \qty{17.5}{mm}$ tall.

(b) $\qty{3.0}{m} \times 5 \times 2.91 \times 10^{-4} = \qty{4.4}{mm}$.

(c) A letter \qty{44}{mm} tall covers $5'$ at $44/8.7 \times \qty{6}{m} = \qty{30}{m}$. The sight is 6/30.
:::

## The lab

::: answer exr:opi-kit-microscope
(a) $s_\mathrm{i} = \qty{190}{mm}$ and $m_\mathrm{o} = -6.3$. (b) $M_\mathrm{A} = -15.5$, with the lenses \qty{292}{mm} apart. (c) It gains only a factor of 1.6 over the stronger lens by itself.
:::

::: solution exr:opi-kit-microscope
(a) $1/s_\mathrm{i} = 1/25.9 - 1/30.0$, so $s_\mathrm{i} = \qty{190}{mm}$. The lateral magnification is $m_\mathrm{o} = -190/30.0 = -6.3$.

(b) The eyepiece gives $d_\mathrm{np}/f_\mathrm{e} = 250/101.8 = 2.46$, so $M_\mathrm{A} = -6.3 \times 2.46 = -15.5$. The image of the objective is the object of the eyepiece, so the lenses stand $190 + 102 = \qty{292}{mm}$ apart.

(c) The stronger lens by itself gives $250/25.9 = 9.7$. The microscope gains only a factor of 1.6 over it, in a tube about \qty{30}{cm} long. An objective of a few millimetres and a stronger eyepiece would make it better, as in @sec:opi-microscope.
:::
