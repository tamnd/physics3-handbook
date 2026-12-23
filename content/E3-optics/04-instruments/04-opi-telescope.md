---
title: The telescope
---

A telescope looks at objects so far away that their rays arrive parallel. It cannot bring the object closer to the eye, as a magnifier does. Instead it turns each parallel beam into another parallel beam at a larger angle.

## The refractor

The objective of a refracting telescope is a lens of long focal length $f_\mathrm{o}$. It makes a real image of a far object in its focal plane (@fig:opi-telescope). The eyepiece, of focal length $f_\mathrm{e}$, has its front focal plane in the same place, so the lenses are $f_\mathrm{o} + f_\mathrm{e}$ apart. In this normal adjustment the final image is at infinity.

::: figure fig:opi-telescope {fig=e3-04-telescope width=1}
A refracting telescope in normal adjustment, not to scale. A parallel beam from a far point at the angle $\theta$ meets in the common focal plane, at the height $f_\mathrm{o}\theta$ from the axis. The eyepiece sends it out parallel again, at the larger angle $\theta'$ on the other side of the axis. Every beam passes through the image of the objective that the eyepiece makes, the exit pupil $E$.
:::

A beam from a star at the small angle $\theta$ from the axis comes to a focus at the height $f_\mathrm{o}\theta$ in the focal plane. That point lies in the focal plane of the eyepiece too, so the rays from it leave the eyepiece parallel. The ray through the centre of the eyepiece gives their angle, $f_\mathrm{o}\theta/f_\mathrm{e}$, on the other side of the axis. Without the telescope the eye sees the star at the angle $\theta$, so this angle takes the place of $\theta_0$ in @eq:opi-angular. With signs for the two sides of the axis, the angular magnification is
$$ M_\mathrm{A} = \frac{\theta'}{\theta} = -\frac{f_\mathrm{o}}{f_\mathrm{e}} . $$ {#eq:opi-telescope}
The minus sign says that the image is upside down, which does not matter for the sky.

The ray matrices of @sec:lns-matrices give the same result in one line. Light meets the objective, the gap $f_\mathrm{o} + f_\mathrm{e}$ and the eyepiece, so
$$ \mathsf{M} = \mathsf{L}(f_\mathrm{e})\,\mathsf{T}(f_\mathrm{o} + f_\mathrm{e})\,\mathsf{L}(f_\mathrm{o}) = \begin{pmatrix} -f_\mathrm{e}/f_\mathrm{o} & f_\mathrm{o} + f_\mathrm{e} \\ 0 & -f_\mathrm{o}/f_\mathrm{e} \end{pmatrix} . $$ {#eq:opi-telescope-matrix}
The entry $M_{21} = 0$ means that the system has no focal length. Parallel rays go in and parallel rays come out, so the system is afocal. The entry $M_{22} = -f_\mathrm{o}/f_\mathrm{e}$ turns each angle into the new angle, as @eq:opi-telescope says.

::: example ex:opi-telescope (A telescope of 900 mm and 10 mm)
A small refractor has an objective of focal length \qty{900}{mm}. Find its angular magnification with an eyepiece of \qty{10}{mm}, given that near opposition Jupiter covers $47''$, or 47 arcseconds. How large does it look in the telescope, and how long is the tube?

*Estimate.* $900/10 \approx 100$, so Jupiter grows to about $4700''$, or about $80'$, more than the full Moon.

*Solution.* @eq:opi-telescope gives $M_\mathrm{A} = -900/10 = -90$. Jupiter covers $47'' \times 90 = 4230''$, or $70.5'$, more than twice the full Moon, which covers $31'$. The lenses are $900 + 10 = \qty{910}{mm}$ apart. With an eyepiece of \qty{25}{mm}, $M_\mathrm{A} = -36$, and Jupiter covers $28'$, as in @fig:opi-opening.

*Check.* From @eq:opi-telescope-matrix, $M_{22} = 1 - (f_\mathrm{o} + f_\mathrm{e})/f_\mathrm{e} = 1 - 910/10 = -90$.
:::

## The exit pupil

The rim of the objective limits the width of every beam that goes through the telescope. The opening that limits the beams in an optical system is its **aperture stop**. In the eye it is the iris, and in a telescope it is the rim of the objective. The eyepiece makes a real image of the objective a little behind itself. This image of the aperture stop is the **exit pupil**, and every beam that passes the objective also passes through it. Where should the eye be? Its pupil belongs at the exit pupil, where it catches every beam.

The objective stands $f_\mathrm{o} + f_\mathrm{e}$ in front of the eyepiece. So the thin lens equation puts the exit pupil the distance $f_\mathrm{e}(f_\mathrm{o} + f_\mathrm{e})/f_\mathrm{o}$ behind the eyepiece, a little more than $f_\mathrm{e}$. Its magnification is $-f_\mathrm{e}/f_\mathrm{o}$, the entry $M_{11}$ of @eq:opi-telescope-matrix. An objective of diameter $D$ therefore has an exit pupil of diameter
$$ D_\mathrm{ep} = \frac{D f_\mathrm{e}}{f_\mathrm{o}} = \frac{D}{|M_\mathrm{A}|} . $$ {#eq:opi-exit-pupil}
The refractor of @ex:opi-telescope, with $D = \qty{70}{mm}$ and $M_\mathrm{A} = -90$, has an exit pupil \qty{0.78}{mm} wide, \qty{10.1}{mm} behind the eyepiece.

The exit pupil carries all the light that the objective collects. When it is no wider than the pupil of the eye, all that light enters the eye. A1 Chapter 4 finds the faint stars that this light shows.

::: example ex:opi-binoculars (The exit pupil of binoculars 7 × 50)
Binoculars marked $7 \times 50$ magnify 7 times and have objectives \qty{50}{mm} across. Find the exit pupil. Compare it with the pupil of the eye by day, about \qty{3}{mm}, and at night, about \qty{7}{mm}.

*Estimate.* $50/7 \approx 7$, so the exit pupil is about \qty{7}{mm} wide.

*Solution.* @eq:opi-exit-pupil gives $D_\mathrm{ep} = 50/7 = \qty{7.1}{mm}$. At night the pupil of a young eye opens to about \qty{7}{mm}, so nearly all the light from the objectives enters the eye. By day the pupil is \qty{3}{mm} wide and takes in only $(3/7.1)^2 = 18$ per cent of each beam. The pupil of the eye then becomes the aperture stop. These binoculars are made for the dusk.

*Check.* By day the eye uses only the centre of each objective, $7 \times \qty{3}{mm} = \qty{21}{mm}$ wide, so a pair marked $7 \times 21$ would show the same by day.
:::

## The field of view

The **field of view** is the angle of the scene that you see through an instrument. How wide is it in a telescope? A ring in the focal plane of the eyepiece, the field stop, cuts off the edge of the image. The eyepiece shows this ring at a fixed angle, the apparent field, often about $50^\circ$. The angles in the sky are $|M_\mathrm{A}|$ times smaller, so the true field is about the apparent field divided by $|M_\mathrm{A}|$. With $M_\mathrm{A} = -90$ it is about $0.56^\circ$, a little more than the full Moon. Binoculars that magnify 7 times show about $7^\circ$. To find an object, you start with a weak eyepiece and a wide field.

## Galileo's telescope and the reflector

Galileo used a diverging eyepiece, with a negative focal length $f_\mathrm{e}$ (@fig:opi-galileo). It stands $f_\mathrm{o} + f_\mathrm{e}$ behind the objective, so it meets the rays before they reach the image. @eq:opi-telescope still holds, and $M_\mathrm{A} = -f_\mathrm{o}/f_\mathrm{e}$ is now positive, so the image is upright. An objective of \qty{1000}{mm} and an eyepiece of $-\qty{50}{mm}$ give $M_\mathrm{A} = +20$ in a tube \qty{950}{mm} long. In 1610 Galileo wrote that his best instrument showed objects more than thirty times nearer [@galilei1880].

::: figure fig:opi-galileo {fig=e3-04-galileo width=1}
Galileo's telescope, not to scale. The diverging eyepiece stands the distance $|f_\mathrm{e}|$ in front of the image $I$ that the objective would make. The rays leave parallel, at a larger angle on the same side of the axis, so the image is upright.
:::

The image of the objective that a diverging eyepiece makes is virtual and lies inside the tube. So the eye cannot sit at the exit pupil, and the field of view is small. Opera glasses still use this design, because it is short and gives an upright image.

A concave mirror can take the place of the objective, with $f = R/2$, as in the telescope that Newton built. A small flat mirror at $45^\circ$ sends the light out through the side of the tube, before the focus, to the eyepiece (@fig:opi-reflector). He described it in his Opticks [@newton1704]. A mirror reflects all colours at the same angle, so it has no chromatic aberration (@sec:lns-aberrations). It can also be held up across its whole back, while a lens can be held only at its rim. So all large telescopes are reflectors. Their magnification is again $-f_\mathrm{o}/f_\mathrm{e}$, with the focal length of the mirror for $f_\mathrm{o}$.

::: figure fig:opi-reflector {fig=e3-04-reflector width=0.85}
Newton's reflecting telescope, not to scale. A concave mirror at the bottom of the tube sends the parallel light towards its focus. A small flat mirror at $45^\circ$ turns the light out through the side of the tube. The eyepiece looks at the image that forms there.
:::

::: check chk:opi-telescope
1. A telescope has $f_\mathrm{o} = \qty{1200}{mm}$ and $f_\mathrm{e} = \qty{20}{mm}$. Find $M_\mathrm{A}$ and the distance between the lenses.
2. Its objective is \qty{80}{mm} across. Find the diameter of the exit pupil.
3. A Galilean telescope has $f_\mathrm{o} = \qty{400}{mm}$ and $f_\mathrm{e} = -\qty{40}{mm}$. Find $M_\mathrm{A}$ and the length of the tube.
4. An eyepiece has an apparent field of $60^\circ$ and the telescope magnifies 30 times. Find the true field.
5. Why does the objective of a telescope need a large diameter, while the eyepiece needs a short focal length?
:::
