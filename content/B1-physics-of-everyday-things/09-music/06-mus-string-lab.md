---
title: "Lab: tension and pitch"
---

A spare guitar string, a plank and a bucket of water can test the law of the string at home. The bucket hangs on the end of the string, so its weight sets the tension, and a kitchen or luggage scale tells you that weight. A phone app reads the pitch. Add water a litre at a time, and the pitch climbs with the square root of the weight, as @eq:mus-fundamental says. From the climb you can find the mass per length of the string, and compare it with the width printed on its packet.

::: lab lab:mus-tension-pitch (Tension and pitch) {kind=home kit=phone}
*Goal.* Measure the pitch of a steel string at five tensions. Fit the frequency against the square root of the tension with a line through zero, and find the mass per length $\mu$ from its slope. Compare it with $\mu$ from the width of the wire.

*Kit.* A plain steel guitar string, the G string of a light set, sold as 0.017 inch, or $\qty{0.432}{mm}$, across. A plank about $\qty{80}{cm}$ long, two screws and two hard pencils. A bucket with a handle, a jug of $\qty{1}{L}$ and water. A luggage scale, or a kitchen scale that weighs up to $\qty{6}{kg}$. A tape measure, two clamps, safety glasses and the phone with the free app phyphox.

::: safety
Wear safety glasses, and keep your face out of the line of the string. A string that snaps can whip back. Add the water a litre at a time and never load the string beyond $\qty{6}{kg}$, below the pull of a string on a guitar. Keep your feet out from under the bucket. Work at a table away from the stove, and wipe up spilled water at once.
:::

@fig:mus-lab-setup shows the setup.

::: figure fig:mus-lab-setup {fig=b1-09-lab-setup width=1}
A plank clamped to a table, seen from the side. A guitar string runs from a screw at the far end, over two pencils $\qty{600}{mm}$ apart. It then passes over a second screw at the edge of the table, down to a bucket of water. The part between the pencils swings. The phone lies on the plank near the string. The drawing is to scale, except for the width of the string.
:::

*Method.*

1. Clamp the plank to the table so that its end lies at the edge. Drive one screw near the far end and one near the edge, each about $\qty{1}{cm}$ proud of the wood.
2. Hook the ball end of the string on the far screw. Lead it over the second screw and tie the bucket to the other end.
3. Slide the two pencils under the string, $L = \qty{600}{mm}$ apart. Measure $L$ between the tops of the pencils.
4. Lift the bucket onto the scale, pour in $\qty{1}{L}$ of water, and read the mass $m$ of the bucket and the water together. Let it hang, and tap the plank so that the string settles over the screw.
5. Open the Audio Autocorrelation tool of phyphox, which shows the frequency of a note. Pluck the string gently in the middle, about $\qty{1}{mm}$ to the side, and read the frequency half a second later. Repeat three times and take the mean.
6. Add a litre of water and repeat steps 4 and 5, up to five litres.

*Analysis.* The tension is the weight of the bucket, $F_\mathrm{T} = mg$. By @eq:mus-fundamental the pitch is $f_1 = \sqrt{F_\mathrm{T}}/(2L\sqrt{\mu})$. So $f_1$ against $\sqrt{F_\mathrm{T}}$ is a line through zero with the slope $s = 1/(2L\sqrt{\mu})$, and
$$ \mu = \frac{1}{4L^2 s^2} . $$
For the bare wire, $\mu = \rho\pi d^2/4$ with $\rho = \qty{7850}{kg/m^3}$ for steel, as in @sec:mus-strings. A wire of $\qty{0.4318}{mm}$ has $\mu = \qty{1.150}{g/m}$.

*Sample readings.* The readings below are simulated, not measured. They take a wire of exactly $\qty{0.4318}{mm}$ and $L = \qty{600}{mm}$, with an empty bucket of $\qty{0.40}{kg}$. A random error of about $\qty{0.6}{Hz}$ is added to each pitch, which is then rounded to $\qty{0.1}{Hz}$. The model column uses @eq:mus-fundamental with $\mu = \qty{1.150}{g/m}$.

| Water (L) | $m$ (kg) | $F_\mathrm{T}$ (N) | $\sqrt{F_\mathrm{T}}$ ($\mathrm{N^{1/2}}$) | $f_1$, simulated (Hz) | Model (Hz) |
| --- | --- | --- | --- | --- | --- |
| 1 | 1.42 | 13.93 | 3.732 | 91.2 | 91.7 |
| 2 | 2.40 | 23.54 | 4.852 | 119.4 | 119.3 |
| 3 | 3.41 | 33.45 | 5.784 | 142.9 | 142.2 |
| 4 | 4.43 | 43.46 | 6.592 | 162.9 | 162.0 |
| 5 | 5.40 | 52.97 | 7.278 | 179.6 | 178.9 |

The best line through zero has the slope $s = \qty{24.66(4)}{Hz/N^{1/2}}$. The points scatter about it by up to $\qty{0.8}{Hz}$, near the error put in, and show no trend. So
$$ \mu = \frac{1}{4 \times (\qty{0.600}{m})^2 \times (\qty{24.66}{Hz/N^{1/2}})^2} = \qty{1.142e-3}{kg/m} , $$
or $\qty{1.142(4)}{g/m}$, with the uncertainty from the fit. The width of the wire gives $\qty{1.150}{g/m}$, 0.7 percent more. @fig:mus-lab-fit shows the readings and the line. In the moving version, sliders set the tension, the length and $\mu$ of a string, and the pitch and the name of the note follow.

::: figure fig:mus-lab-fit {fig=b1-09-lab-fit width=0.85 interactive=mus-tension}
The pitch of a steel string $\qty{600}{mm}$ long against the square root of its tension. The dots are five simulated readings, for one to five litres of water in the bucket. The line is the best line through zero, with the slope $\qty{24.66}{Hz/N^{1/2}}$. The readings are simulated, not measured.
:::

*Model and limits.* The simulated readings cannot test the law, because they were made from it. They show that the method finds $\mu$ to about 0.3 percent from pitches read to about $\qty{0.6}{Hz}$. A real string adds errors of its own. The string rubs on the screw where it bends down to the bucket. So the tension in the swinging part can differ a little from $mg$; tapping the plank lets it settle. The round pencils make $L$ uncertain by about $\qty{1}{mm}$, which moves $\mu$ by 0.3 percent. The stiffness of this thin wire raises its fundamental by less than 0.1 percent (@eq:mus-stiff).

*Questions.* How much must the bucket weigh for the string to sound A2, at $\qty{110}{Hz}$? Does a hard pluck give the same pitch as a gentle one?
:::

The answers follow from the law and its limits. A pitch of $\qty{110}{Hz}$ needs $F_\mathrm{T} = \mu(2Lf_1)^2 = \qty{1.142e-3}{kg/m} \times (2 \times \qty{0.600}{m} \times \qty{110}{Hz})^2 = \qty{19.9}{N}$, so the bucket and its water must have the mass $\qty{2.03}{kg}$. A hard pluck gives a slightly higher pitch at first. @eq:mus-fundamental is for a small swing. A wide swing stretches the string, so its tension and its pitch start a little high and fall back as the swing dies away. The effect is largest at the lowest load, which is why step 5 asks for a gentle pluck and a reading half a second later.

The fit and the width differ by 0.7 percent. The packet gives the width as 0.017 inch, to two figures. Any wire from 0.0165 to 0.0175 inch carries that label, so its $\mu$ may differ from $\qty{1.150}{g/m}$ by up to 6 percent. The pitch measures $\mu$ far better than the packet does.
