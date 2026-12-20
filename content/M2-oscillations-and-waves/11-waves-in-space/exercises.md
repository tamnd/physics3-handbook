---
title: Problems
---

Take the speed of sound $v = \qty{343}{m/s}$ and still air unless a problem says otherwise.

## Membranes and drums

::: exercise exr:wsp-soap-film {level=1 kind=computation}
A soap film fills a square wire frame $\qty{0.10}{m}$ on a side. The soap solution has the surface tension $\qty{0.025}{N/m}$. The film has two surfaces, so its tension per length is $S = \qty{0.050}{N/m}$. The film is about $\qty{1}{\mu m}$ thick, so its mass per area is $\sigma = \qty{1.0e-3}{kg/m^2}$. (a) Find the wave speed on the film. (b) Find the frequencies of the modes (1, 1) and (2, 1). (c) The air next to the film moves with it. A layer of air about $\qty{1}{cm}$ thick on each side has a mass per area of about $\qty{0.024}{kg/m^2}$. Compare this with $\sigma$, and say what it does to the frequencies of a real film.
:::

::: exercise exr:wsp-rect-2to1 {level=2 kind=computation}
A membrane is stretched over a frame of $L_x = \qty{0.40}{m}$ by $L_y = \qty{0.20}{m}$, with the wave speed $v = \qty{75.6}{m/s}$ of @ex:wsp-rect-frequencies. (a) Find $f_{11}$. (b) Show that $f_{mn}/f_{11} = \sqrt{(m^2 + 4n^2)/5}$ for this frame. (c) List the modes with $f_{mn} \le 2.3 f_{11}$ in the order of their frequencies, each with $f_{mn}/f_{11}$. (d) Two of these modes have the same frequency. Name them, find the frequency, and draw their nodal lines. Why do they have the same frequency?
:::

::: exercise exr:wsp-square-13 {level=2 kind=derivation}
A square membrane has the side $L$ and the wave speed $v$. (a) Show that the modes (1, 3) and (3, 1) have the same frequency, and find it. (b) @fig:wsp-exr-square-13 shows the two mixtures $z = \sin(\pi x/L)\sin(3\pi y/L) \pm \sin(3\pi x/L)\sin(\pi y/L)$, at one instant. Use $\sin 3u = \sin u\,(3 - 4\sin^2 u)$ to find the nodal lines of each mixture, and say which pattern is the sum and which is the difference. (c) Show that the closed nodal curve crosses the line $y = L/2$ at $x = L/4$ and $x = 3L/4$.
:::

::: figure fig:wsp-exr-square-13 {fig=m2-11-exr-square-13 width=0.62}
Two mixtures of the modes (1, 3) and (3, 1) of a square membrane, seen from above. Which one is the sum?
:::

::: exercise exr:wsp-drum-pattern {level=1 kind=computation}
@fig:wsp-exr-drum-pattern shows three modes of a circular drum head, seen from above. (a) Name each mode as $(m, n)$, with the rim counted as a nodal circle. (b) The zeros $j_{41} = 7.588$, $j_{22} = 8.417$ and $j_{03} = 8.654$ belong to these modes. Find $f_{mn}/f_{01}$ for each. (c) Find the three frequencies for the drum of @ex:wsp-drum-lowest, with $f_{01} = \qty{193}{Hz}$. (d) Find the radius of the inner nodal circle of the pattern (b), as a fraction of $R$.
:::

::: figure fig:wsp-exr-drum-pattern {fig=m2-11-exr-drum-pattern width=0.8}
Three modes of a circular drum head, seen from above, with the dashed nodal lines. The names of the modes are for you to find.
:::

::: exercise exr:wsp-drum-tune {level=2 kind=computation}
A floor tom has a head of radius $\qty{0.18}{m}$ with $\sigma = \qty{0.35}{kg/m^2}$. A drummer tunes it so that its lowest mode is at $\qty{147}{Hz}$, the note D3. (a) Find the wave speed and the tension per length $S$. (b) The drummer hopes that the drum also sounds the octave, $\qty{294}{Hz}$. Find the frequencies of the modes (1, 1), (2, 1) and (0, 2). Which mode is nearest to $\qty{294}{Hz}$, and by what percentage does it miss? (c) Can the drummer change $S$ so that a mode falls exactly on the octave of the lowest mode? Explain.
:::

::: exercise exr:wsp-timpani-data {level=3 kind=data}
The measured modes (1, 1), (2, 1), (3, 1) and (4, 1) of a kettledrum have the frequencies 1, 1.50, 1.98 and 2.44 times that of the mode (1, 1) [@fletcher1998]. (a) Use the zeros $j_{11} = 3.832$, $j_{21} = 5.136$, $j_{31} = 6.380$ and $j_{41} = 7.588$ to find the same ratios for an ideal membrane. By what factor does each measured ratio exceed the ideal one? (b) Suppose that the measured modes are the harmonics $2, 3, 4, 5$ of a frequency $c\,f_{11}$. Find the $c$ that fits best in the sense of least squares, and the deviation of each measured ratio from $kc$, in percent. (c) The air outside the head moves with it and adds to its mass per area. A region of the head that moves one way pushes the air out of the way; next to a region that moves the other way, the air only has to flow sideways a short distance. Use this to explain why the measured ratios in (a) are larger than the ideal ones, and why the difference grows with $m$.
:::

## Plane and spherical waves

::: exercise exr:wsp-plane-wave-vector {level=1 kind=computation}
A plane sound wave in air has the wave vector $\mathbf{k} = \qty{(12, 16, 0)}{rad/m}$. (a) Find its wave number and its wavelength. (b) Find its frequency. (c) Find the angle between its direction of travel and the axis $x$. (d) Write $\psi(\mathbf{r}, t)$ for this wave with the amplitude $A$.
:::

::: exercise exr:wsp-two-meters {level=2 kind=computation}
A small source radiates evenly in all directions in open air. Two meters A and B lie on one line from the source, with B $\qty{4.0}{m}$ farther away than A, as in @fig:wsp-exr-two-meters. A reads $\qty{2.0e-3}{W/m^2}$ and B reads $\qty{5.0e-4}{W/m^2}$. (a) Find the distance from the source to A. (b) Find the power of the source.
:::

::: figure fig:wsp-exr-two-meters {fig=m2-11-exr-two-meters width=0.7}
The source $S$ and the two meters of @exr:wsp-two-meters. The distance from $S$ to A is unknown.
:::

::: exercise exr:wsp-voice-estimate {level=1 kind=estimation}
Ordinary talk gives an intensity of about $\qty{1e-6}{W/m^2}$ at $\qty{1}{m}$ from the mouth, and a loud shout about $\qty{1e-3}{W/m^2}$. Treat the head as a small source that radiates evenly. (a) Estimate the sound power of a voice when it talks and when it shouts. (b) A stadium holds 50 000 people who all shout at once. Estimate their total sound power and compare it with a lamp of $\qty{60}{W}$.
:::

::: exercise exr:wsp-air-absorption {level=2 kind=context}
Lightning strikes $\qty{2.0}{km}$ from you. In air at $\qty{20}{°C}$ and a relative humidity of $\qty{50}{%}$, the absorption coefficient for the intensity is $\alpha = \qty{1.07e-3}{m^{-1}}$ at $\qty{1}{kHz}$ and $\alpha = \qty{0.0242}{m^{-1}}$ at $\qty{8}{kHz}$. (a) By what factor does the spreading, without absorption, lower the intensity between $\qty{10}{m}$ and $\qty{2.0}{km}$ from the flash? (b) By what factor does the absorption lower the intensity over the path of $\qty{2.0}{km}$, at each frequency? (c) Use (b) to explain why far thunder is a low rumble, while near thunder is a sharp crack.
:::

## The Doppler effect

::: exercise exr:wsp-ambulance {level=1 kind=computation}
An ambulance with a siren of $\qty{700}{Hz}$ drives at $\qty{25}{m/s}$ on a straight road. (a) What frequency do you hear, at rest beside the road far ahead of it, as it comes toward you? (b) What do you hear after it passes and goes away? (c) The ambulance is parked, and you drive toward it at $\qty{25}{m/s}$. What do you hear? Why is the answer not the same as in (a)?
:::

::: exercise exr:wsp-bat-echo {level=2 kind=computation}
A bat flies at $\qty{5.0}{m/s}$ straight toward a wall and sends out a call of $\qty{40.0}{kHz}$, as in @fig:wsp-exr-bat-wall. (a) Find the frequency that reaches the wall. (b) The wall reflects the sound as a source at rest of the frequency of (a). Find the frequency of the echo that the bat hears. (c) Show that for a bat speed $u \ll v$ the shift of the echo is about $2uf/v$, and compare this with the shift of (b).
:::

::: figure fig:wsp-exr-bat-wall {fig=m2-11-exr-bat-wall width=0.7}
The bat of @exr:wsp-bat-echo, its call to the wall and the echo back.
:::

::: exercise exr:wsp-car-closest {level=3 kind=derivation}
A car with a horn of the frequency $f$ moves at the speed $v_\mathrm{src}$ along a straight road and passes a listener at the closest distance $d$, as in @fig:wsp-car-pass. The car is nearest at $t = 0$. Use @eq:wsp-doppler-angle with the angle $\theta$ at the time when the sound left the car. (a) Show that the listener hears exactly $f$ at the time $t = d/v$. (b) Show that at $t = 0$, when the car is nearest, the listener hears $f/(1 - v_\mathrm{src}^2/v^2)$, whatever $d$ is. (c) Find these values for the car of @ex:wsp-car-horn and $d = \qty{5.0}{m}$.
:::

::: exercise exr:wsp-sonic-boom {level=2 kind=computation}
A jet flies level at the height $h = \qty{2.0}{km}$ at Mach 1.5, as in @fig:wsp-exr-jet-boom. Take $v = \qty{343}{m/s}$ at all heights. (a) Find the half angle of the Mach cone. (b) When you hear the boom, how far has the jet flown past the point straight above you? (c) How long after the jet passed straight above you do you hear the boom?
:::

::: figure fig:wsp-exr-jet-boom {fig=m2-11-exr-jet-boom width=0.9}
The jet of @exr:wsp-sonic-boom and one edge of its Mach cone, at the instant when the cone reaches the observer $O$.
:::

## The lab

::: exercise exr:wsp-lab-semitone {level=2 kind=data}
In run 2 of the simulated readings of @lab:wsp-doppler-swing, phone B heard $f'_\mathrm{max} = \qty{4074.8}{Hz}$ and $f'_\mathrm{min} = \qty{3929.4}{Hz}$. Take $v = \qty{340}{m/s}$. (a) Find the ratio $f'_\mathrm{max}/f'_\mathrm{min}$, and the interval in semitones. One semitone is the ratio $2^{1/12}$. (b) How fast must the phone move for the interval to be one semitone? (c) About how long would one turn take at that speed with $\ell = \qty{1.50}{m}$? Take $\cos\theta_\mathrm{c} \approx 1$. Is it a safe speed to turn at? (d) A friend says that a tone of $\qty{8000}{Hz}$ would make the shift easier to hear and easier to measure. Is she right on each point?
:::

::: exercise exr:wsp-lab-one-phone {level=2 kind=derivation}
In the version of @lab:wsp-doppler-swing with one phone, a speaker at rest plays the tone $f$, and the phone in the pouch records it while it moves on the circle at the speed $u$. (a) Show that $f'_\mathrm{max} = f(v + u)/v$ and $f'_\mathrm{min} = f(v - u)/v$. Show that the first formula of @eq:wsp-lab-speed still gives $u$, but that $f$ is now the mean $(f'_\mathrm{max} + f'_\mathrm{min})/2$. (b) Take $u = \qty{6.18}{m/s}$, $f = \qty{4000.6}{Hz}$ and $v = \qty{340}{m/s}$. Find $f'_\mathrm{max}$ and $f'_\mathrm{min}$ for the moving observer, and for the moving source of the lab. (c) Show that the two pairs differ by the same amount, about $f u^2/v^2$. The readings have an uncertainty of about $\qty{0.5}{Hz}$ for the mean of five values. Can the lab tell whether the source or the observer moves? Test your answer on run 2 of the simulated readings.
:::

::: exercise exr:wsp-lab-inside {level=3 kind=derivation}
The lab of @lab:wsp-doppler-swing puts phone B outside the circle. This problem shows why. The phone on the cord moves at the speed $u$ on a circle of radius $r$ round the point $O$. Phone B is at rest at the distance $D$ from $O$, in the plane of the circle. Only a thought experiment puts phone B inside the circle: never stand or put anything there. (a) You hold phone B at $O$. What does it hear? (b) Show that the part of the velocity along the line from the phone to phone B has the largest size $u$ when $D > r$, and $uD/r$ when $D < r$. (c) Find $f'_\mathrm{max}$ for phone B at $D = r/2$, for the run 2 of the lab, with $u = \qty{6.18}{m/s}$, $f = \qty{4000.6}{Hz}$ and $v = \qty{340}{m/s}$.
:::
