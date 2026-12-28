---
title: "Lab: momenta from tracks in a bubble chamber"
---

A charged particle that crosses a bubble chamber leaves a line of tiny bubbles in the liquid, and a camera photographs it. A magnetic field bends the line into an arc. The radius of the arc gives the momentum of the particle, so a ruler on a photograph measures momenta. In this lab you measure tracks on photographs taken at CERN in 1972 and published for schools.

## The radius of a track

The magnetic force on a charge $q$ is $q\,\mathbf{u} \times \mathbf{B}$. It is always at right angles to the velocity, so it does no work. The energy of the particle stays fixed, and with it the speed and $\gamma_u$. The force only turns the momentum $\mathbf{p} = \gamma_u m \mathbf{u}$, at the rate $d\mathbf{p}/dt = q\,\mathbf{u} \times \mathbf{B}$. For a velocity across the field the size of the rate is $quB$. A vector of fixed length $p$ that turns at the angular speed $\omega$ changes at the rate $p\omega$, so $\omega = quB/p$. The particle runs on a circle of radius $r = u/\omega$:

$$
r = \frac{p}{qB} .
$$ {#eq:fvc-track}

The radius measures $p = \gamma_u m u$, not $mu$. For one elementary charge, with $p$ in GeV/$c$, $B$ in tesla and $r$ in metres, @eq:fvc-track reads $p = 0.2998\,Br$. The factor 0.2998 is $c$ in units of $10^9$ m/s.

On a photograph a track is rarely a whole circle. Take two points on the arc, a chord of length $L$ apart, and measure the sagitta $s$, the largest gap between the arc and the chord. The centre of the circle lies at the distance $r - s$ from the middle of the chord, and the end of the chord at the distance $r$. By Pythagoras, $(r - s)^2 + (L/2)^2 = r^2$. Expand the square, cancel $r^2$ and divide by $2s$:

$$
r = \frac{L^2}{8s} + \frac{s}{2} .
$$ {#eq:fvc-sagitta}

Panel (a) of @fig:fvc-tracks shows this right triangle. Panel (b) draws three tracks of the lab to scale. A track of $\qty{24}{GeV}/c$ looks straight, one of $\qty{0.46}{GeV}/c$ bends into a wide arc, and one of $\qty{28.5}{MeV}/c$ closes into a small circle.

::: figure fig:fvc-tracks {fig=r1-07-tracks width=1 interactive=fvc-track}
(a) An arc of radius $r$ and a chord of length $L$. The sagitta $s$ runs from the middle of the chord to the arc, and the centre lies $r - s$ below the middle. The two dashed lines and half the chord form a right triangle with the sides $r - s$, $L/2$ and $r$. (b) The 2 m bubble chamber of CERN, \qty{0.6}{m} high, in a field of \qty{1.7}{T} out of the page, drawn to scale in metres. A beam proton $p$ of $\qty{24}{GeV}/c$ enters from the left on a circle of radius \qty{47}{m}. A photon $\gamma$, dashed because it leaves no track, turns into a positron $e^+$ and an electron $e^-$. The positron, of $\qty{0.46}{GeV}/c$, bends down on a circle of radius \qty{0.9}{m}. The electron, of $\qty{28.5}{MeV}/c$, curls up on a circle of radius \qty{5.6}{cm}.
:::

::: lab lab:fvc-tracks (Momenta from tracks in a bubble chamber) {kind=data data=cern-bubble-1972}
*Kit.* The free worksheet "Bubble chamber pictures" of CERN [@woithe2018], printed at full size or open on a screen. A ruler with millimetres, a sharp pencil and a calculator.

*Data.* The pictures were taken in the 2 m bubble chamber of CERN on 10 August 1972. The chamber held liquid hydrogen at \qty{26}{K} in a field of \qty{1.7}{T}, and protons of momentum $\qty{24}{GeV}/c$ entered it from the left. The data set `cern-bubble-1972` holds these numbers and the measurements of the worksheet's solutions.

*Steps.*

1. Open the picture of Activity 3 on page 6 of the worksheet. A photon has made an electron and a positron near the upper blue spiral. The upper blue track is the electron and the lower blue track is the positron.
2. Measure the length of the longest straight beam tracks on your print. The worksheet takes it as the \qty{2}{m} of the chamber. Divide 2 m by it to get the scale.
3. Measure the radius of the first turn of the electron's spiral, where it starts.
4. On the positron's track, mark two points as far apart as you can. Measure the chord $L$ between them and the sagitta $s$ in the middle.
5. Multiply each length by the scale. Find the radius of each track with @eq:fvc-sagitta where you need it, and the momentum with @eq:fvc-track.
6. Find the energy of each particle with @eq:fvc-energy-momentum, its Lorentz factor, and the speed that $p = mu$ would give.
7. Repeat steps 3 and 4 twice, at other points of the tracks, and take the spread of your results as their uncertainty.
:::

## What is measured and what is calculated

The ruler measures lengths on paper. The scale turns them into lengths in the chamber, and @eq:fvc-track turns them into momenta. Every step after the ruler is a calculation.

::: example ex:fvc-electron-track (The electron of the worksheet)
*Problem.* The solutions of the worksheet give the radius of the electron's track as \qty{3.5}{mm} on a print on which the beam tracks are \qty{12.5}{cm} long [@woithe2018]. Find the radius in the chamber, the momentum, the energy and the Lorentz factor of the electron, of rest energy \qty{0.511}{MeV}.

*Solution.* The scale is $2/0.125 = 16$, so the radius is $16 \times 3.5 = \qty{56}{mm}$. By @eq:fvc-track the momentum is $0.2998 \times 1.7 \times 0.056 = \qty{0.02854}{GeV}/c$, or $\qty{28.5}{MeV}/c$. The energy is $\sqrt{28.54^2 + 0.511^2} = \qty{28.545}{MeV}$, and $\gamma = 28.545/0.511 = 55.9$.

*Check.* The worksheet gives about $\qty{28}{MeV}/c$, with $c$ rounded to $3 \times 10^8$ m/s and a rounded final step. With $p = mu$ the electron would move at $u = p/m = 28.54/0.511 = 55.9$ times the speed of light.
:::

So the momentum that bends the track is $\gamma_u m u$, and the electron moves at $1 - 1/(2 \times 55.9^2) = 0.99984$ of $c$. The positron's track is much straighter. A reading of the picture at the same scale gives a chord of about \qty{0.38}{m} and a sagitta of about \qty{2.0}{cm}, so $r = 0.38^2/(8 \times 0.020) + 0.010 = \qty{0.91}{m}$, and $p = 0.2998 \times 1.7 \times 0.91 = \qty{0.46}{GeV}/c$. Your values may differ by tens of percent.

The errors are large, and most of them are not in the ruler. On the print the sagitta of the positron is only about \qty{1.3}{mm}, so an error of \qty{0.3}{mm} in it changes the radius by a quarter. The scale rests on the guess that the longest tracks span the whole chamber, and every momentum scales with it. A track that dips towards the camera or away from it gives only the part of its momentum across the field, so the whole momentum is larger than the one you read. The electron also loses energy in the liquid, so its spiral winds inwards, and only its first turn gives the momentum at the start.

The beam protons show the limit of the method. Their radius is $24/(0.2998 \times 1.7) = \qty{47}{m}$, and over the \qty{2}{m} of the chamber the sagitta is $2^2/(8 \times 47) = \qty{0.0106}{m}$, about \qty{1.1}{cm} and less than a millimetre on the print. That is why the beam tracks look straight. Large detectors such as ATLAS bend tracks over several metres, so that a sagitta of a fraction of a millimetre still gives a momentum of hundreds of GeV/$c$.

::: check chk:fvc-tracks-lab
1. Two tracks in one chamber have the radii \qty{0.1}{m} and \qty{1}{m}. Which particle has the greater momentum, and by what factor?
2. Why does the magnetic field leave the speed of a particle unchanged?
3. In a field of \qty{1.7}{T}, what radius does a track of momentum $\qty{1}{GeV}/c$ have?
:::
