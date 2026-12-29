---
title: "Lab: the toy gyroscope"
---

A toy gyroscope is a heavy rotor in a light cage, spun up with a string. Set one end of its axle on the top of its tower, with the axle level, and it goes round the tower instead of falling. By @eq:gyr-level a level axle precesses at exactly

$$ \Omega = \frac{mgl}{I_3\omega_3} , $$

with no correction for the nod or for a slow spin. Friction slows the rotor during a run, so the precession speeds up. This lab measures the spin and the precession together through one run, and plots $\Omega$ against $1/\omega_3$. The theory says that the points lie on a line through zero with the slope $mgl/I_3$. The slope then gives $I_3$, the moment of the rotor, which you cannot weigh.

## The spin from its hum

The rotor of a toy is never balanced exactly. Its centre of mass lies a little off the axle, so it shakes the cage once in each turn, and the bearings click. The rotor hums at its turning rate $f$ and at the multiples $2f$, $3f$ and so on. A spectrum of the sound shows a row of narrow peaks, spaced by $f$ (@exr:gyr-hum). A spin of 25 to 80 turns a second gives a hum of 25 to \qty{80}{Hz}, a low note. The small microphone of a phone hears low notes poorly, so the lowest peak may be weaker than the second, or missing. Read $f$ from the spacing of the peaks, not from the lowest one.

Check the hum once with a film. Many phones film at 240 frames a second in slow motion. Put a dot of paint on the rotor and film it near the end of a run, at 20 to 30 turns a second, where a turn spans 8 to 12 frames. Count the frames for ten turns. At higher spins the dot moves too far between frames to be followed.

## What to expect of a toy

Take a toy of \qty{60}{g}, with its centre of mass $l = \qty{3.5}{cm}$ from the tip of the axle. Its rotor of \qty{40}{g} and radius \qty{3.5}{cm} has about $I_3 = \tfrac12 m_\mathrm{r}R^2 = \qty{2.4e-5}{kg m^2}$, and its moment across the axle about the tip is about $I_1 = \qty{9.6e-5}{kg m^2}$. Then $mgl = \qty{0.0206}{J}$ and $mgl/I_3 = \qty{858}{s^-2}$. The table gives the period $T = 2\pi/\Omega$ of one turn round the tower at some spins, and the dip of a level axle let go at rest, from the rule of @ex:gyr-let-go.

| Spin (turns a second) | $\Omega$ (\unit{rad/s}) | $T$ (\unit{s}) | Dip when let go |
|---|---|---|---|
| 80 | 1.71 | 3.68 | $1.6^\circ$ |
| 60 | 2.28 | 2.76 | $2.8^\circ$ |
| 40 | 3.41 | 1.84 | $6.2^\circ$ |
| 30 | 4.55 | 1.38 | $11^\circ$ |
| 25 | 5.46 | 1.15 | $16^\circ$ |

The nod of a fast toy is fast, at $I_3\omega_3/(2\pi I_1) = 20$ times a second at 80 turns, and small. The friction at the tip damps it within a few seconds. As the spin falls, the dip that a small knock can set off grows as $1/\omega_3^2$, and below about 25 turns a second the axle sags and nods visibly. End the record there.

::: figure fig:gyr-lab {fig=m3-08-lab width=0.8}
The set-up, seen from the side. A toy gyroscope rests by one end of its level axle on the top of its tower, at O. Its centre of mass C is $l = \qty{3.5}{cm}$ from O. The weight $mg$ acts at C, the rotor spins at $\omega_3$, and the axle goes round the vertical through O at $\Omega$. A phone on a stand films the turns from above, and a second phone beside the tower records the hum.
:::

::: lab lab:gyr-toy-gyroscope (The toy gyroscope) {kind=home kit=extras}
*Goal.* Measure the spin and the rate of precession of a toy gyroscope through one run as its spin dies down. Show that $\Omega$ is proportional to $1/\omega_3$, and find the moment $I_3$ of its rotor from the slope.

*Kit.* A toy gyroscope with its tower and its pull string. Two phones, one with the free app phyphox [@staacks2018], and a stand or a pile of books to hold one of them above the tower. A kitchen scale, a ruler, a knife edge or a pencil to balance the gyroscope on. A computer with a spreadsheet, or Python with numpy. A free sound editor, such as Audacity, helps.

*Steps.*

1. Weigh the gyroscope to find $m$. Balance it, rotor at rest, across a knife edge with the axle level, and mark the balance point, its centre of mass. Measure $l$ from it to the tip of the axle that rests on the tower.
2. Set the tower on a hard table. Put the first phone on the stand, \qty{30}{cm} or more above the tower, looking down, and start a film. Lay a ruler on the table under the tower as a mark for the turns.
3. Put the second phone on the table \qty{20}{cm} from the tower, with its microphone toward it. Start Audio Spectrum in phyphox, or record the sound with any recorder app, so that you can find its spectrum later.
4. Spin the rotor with the string as hard as you can. Set the tip of the axle on the tower, hold the axle level, and let go gently. Keep quiet, and let it run until you can see the axle sag. Stop both records.
5. From the film, read the times $t_k$ at which the axle passes over the ruler, always in the same direction. The period of turn $k$ is $T_k = t_{k} - t_{k-1}$, and $\Omega_k = 2\pi/T_k$ at the middle time.
6. From the sound, find the spin $f$ at the middle time of each turn. In Audacity, select half a second of sound round that time and plot its spectrum. Take $f$ as the mean spacing of the peaks, and $\omega_3 = 2\pi f$. In phyphox, read the peaks live every few seconds and note the time.
7. Plot $\Omega_k$ against $1/\omega_3$. Fit a line through zero, $\Omega = s/\omega_3$, and find $I_3 = mgl/s$. Compare it with $\tfrac12 m_\mathrm{r}R^2$ for the rotor without its cage, if you know its mass and radius.
8. Near the end of a second run, film the rotor from the side at 240 frames a second, and count the frames of ten turns. Compare with the spin from the hum at that time.

::: safety
A fast rotor can hurt fingers and catch hair, and a gyroscope that falls off its tower can roll off the table. Keep the table clear and its edge far away. Pull the string straight out of the axle, away from your face and from other people. Do not stop the rotor with your fingers; let it run down, or press it gently on a cloth.
:::
:::

## What a run should show

::: figure fig:gyr-lab-run {fig=m3-08-lab-run width=1}
A run of the toy of this section, computed as a phone would record it, with an error of \qty{0.03}{s} in each time and $1\%$ in each spin. The rotor starts at 80 turns a second and slows by the factor $\mathrm{e}$ every \qty{50}{s}, and the record stops at 25 turns. (a) The spin at the middle of each turn, and the period of each turn, against time. (b) $\Omega$ against $1/\omega_3$, with the fitted line through zero, slope \qty{857.0(59)}{s^-2}, and the line $mgl/I_3 = \qty{858.1}{s^-2}$ of the model.
:::

A run of about a minute gives some thirty turns round the tower. In the computed run of @fig:gyr-lab-run the axle goes round 29 times in \qty{57.1}{s}, and the period falls from \qty{3.55}{s} to \qty{1.19}{s} as the spin falls to a third. The points of panel (b) lie on one line through zero, and its slope gives
$$ I_3 = \frac{mgl}{s} = \frac{\qty{0.020594}{J}}{\qty{857.0(59)}{s^-2}} = \qty{2.403(17)e-5}{kg m^2} , $$
against \qty{2.400e-5}{kg m^2} in the model. Most of the error comes from the times of the fast turns at the end, where \qty{0.03}{s} is $2.5\%$ of a period.

The axle sinks slowly through a run. The friction at the tip opposes the precession, and its torque turns $\mathbf{L}$ down, so the axle with it. A small sag changes the rate little: at a tilt $\delta$ below level the slow root of @eq:gyr-two-rates differs from $mgl/(I_3\omega_3)$ by the share $I_1\,mgl\sin\delta/(I_3\omega_3)^2$, which is $0.4\%$ for $\delta = 10^\circ$ at 60 turns a second. But a toy whose axle sinks far, or whose cage touches the tower, no longer follows the rule. Leave out the turns in which the axle has sagged by more than about $10^\circ$. Points that scatter round a line through zero, but more than in @fig:gyr-lab-run, come from the hum: pick a longer stretch of sound for the spectrum, and read more peaks.

The moment $\tfrac12 m_\mathrm{r}R^2$ of a uniform disc is a lower bound for most toy rotors, whose mass sits in a heavy rim. A fit that gives $I_3$ some tens of percent above it is no fault. The fit measures the rotor of your toy.

::: check chk:gyr-lab
1. The axle of a toy at 40 turns a second has sagged by $10^\circ$ below level. By what share does its rate of precession differ from $mgl/(I_3\omega_3)$?
2. The spectrum of the hum shows peaks at 104, 156 and \qty{208}{Hz}, and nothing below. What is the spin, and why is there no peak at \qty{52}{Hz}?
3. The rotor slows twice as fast in one run as in another. Should the slope of the fit change?
:::
