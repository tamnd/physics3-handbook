---
title: Exercises
---

## The principle of relativity

::: exercise exr:gal-predict-check {level=1 kind=computation}
Look at the answers that you wrote for @fig:gal-predict. (a) Was your speed of the ball over the road \qty{50}{m/s}? (b) What speed did you give the light of the lamps over the road? By the Galilean rule of @eq:gal-velocity, by how many parts in $10^8$ does it exceed $c$? (c) Did your answer for the light depend on what the light moves through? Say what @sec:gal-light-speed adds.
:::

::: exercise exr:gal-pendulum-plane {level=1 kind=computation}
A pendulum \qty{0.50}{m} long hangs in the cabin of a plane. (a) Find its period on the ground, with $g = \const{g}$. (b) Find its period in the plane at cruise, at \qty{250}{m/s} on a straight, level course. (c) During the take-off run the plane accelerates at \qty{2.5}{m/s^2}. At what angle from the vertical does the pendulum hang at rest in the cabin then?
:::

::: exercise exr:gal-earth-frame {level=2 kind=estimation}
A laboratory on the Earth is not exactly an inertial frame. (a) Find the acceleration of the Earth toward the Sun, from its speed of \qty{29.8}{km/s} and its distance $\const{au}$. (b) Find the acceleration of a point on the equator toward the axis of the Earth. It turns once in \qty{86164}{s}, with a radius of $\const{R_E_mean}$. (c) Give both as fractions of $g$. Why can a lab on a table treat its frame as inertial?
:::

## The Galilean transformation

::: exercise exr:gal-two-boosts {level=2 kind=derivation}
The frame $S'$ moves at $v_1$ along the $x$ axis of $S$, and the frame $S''$ moves at $v_2$ along the $x'$ axis of $S'$. All three origins coincide at the time zero. Use @eq:gal-transformation twice to find $x''$ and $t''$ in terms of $x$ and $t$. Show that the result is a Galilean transformation with the speed $v_1 + v_2$.
:::

::: exercise exr:gal-events {level=1 kind=computation}
Two flashes happen in the frame $S$ at $x = 0$, $t = 0$ and at $x = \qty{900}{m}$, $t = \qty{3.0}{s}$. (a) Find their coordinates in a frame $S'$ that moves at $v = \qty{300}{m/s}$. (b) What is special about the two flashes in $S'$? (c) Is there a frame in which the two flashes happen at one time? Say why, with @eq:gal-transformation.
:::

::: exercise exr:gal-elastic {level=2 kind=computation}
A puck of \qty{0.20}{kg} slides at \qty{3.0}{m/s} on an air table and hits a puck of the same mass at rest, head on. The collision is elastic, so the first puck stops and the second moves on at \qty{3.0}{m/s}. (a) Check the momentum and the kinetic energy before and after in the frame of the table. (b) Do the same in a frame moving at \qty{1.5}{m/s} along the line. (c) In which frame do the two pucks swap their velocities with a change of sign? What is that frame called in M1?
:::

## Light and the ether

::: exercise exr:gal-cabin-sound {level=1 kind=computation}
A passenger at the front of the cabin of a plane at cruise, at \qty{250}{m/s}, claps; a passenger \qty{30}{m} behind hears it. (a) Relative to what does the sound move at \qty{343}{m/s}? (b) How long does the clap take to reach the passenger behind? (c) How long would it take for a passenger \qty{30}{m} in front? Explain the answers with the principle of relativity.
:::

::: exercise exr:gal-wave-back {level=2 kind=derivation}
Put $E_y = f(x' + (c + v)t')$ into @eq:gal-wave-moving and show that it is a solution, for any function $f$. Then show that $E_y = f(x' - ct')$ is not a solution unless $v = 0$.
:::

::: exercise exr:gal-maxwell-spread {level=1 kind=data}
The four speeds of @fig:gal-maxwell are 310,740,000; 314,858,000; 298,000,000 and 308,000,000 metres per second. (a) Find the difference of each from the modern $c$, in percent. (b) Find the mean of the three optical values and its spread. (c) Was Maxwell right that the electrical value agrees with them?
:::

## The ether wind

::: exercise exr:gal-swimmer {level=1 kind=computation}
@fig:gal-exr-swimmer shows a swimmer who swims at \qty{1.25}{m/s} relative to the water of a river \qty{60}{m} wide that flows at \qty{0.75}{m/s}. (a) In which direction must she head to cross straight to the point opposite? (b) How long does she take to cross and come back? (c) How long would she take to swim \qty{60}{m} upstream and back along the bank? Which trip is shorter, and by what fraction?
:::

::: figure fig:gal-exr-swimmer {fig=r1-01-exr-swimmer width=0.8}
A river \qty{60}{m} wide flows to the right at \qty{0.75}{m/s}, for @exr:gal-swimmer. A swimmer at A swims at \qty{1.25}{m/s} relative to the water. Path 1 crosses straight to B and back; path 2 goes \qty{60}{m} upstream along the bank to C and back.
:::

::: exercise exr:gal-unequal-arms {level=3 kind=derivation}
The two arms of a real interferometer cannot be made equal to a fraction of a wavelength. Let the arm along the ether wind have the length $L_1$ and the arm across it $L_2$ (@fig:gal-exr-arms). (a) With @eq:gal-times-small, find $t_\parallel - t_\perp$ to the order $\beta^2$. (b) Turn the apparatus by $90^\circ$, so that the arm of length $L_2$ lies along the wind. Find the new difference. (c) Show that the change of the difference is $(L_1 + L_2)\beta^2/c$, so the turn still shows the wind. Why does the unequal length not spoil the test?
:::

::: figure fig:gal-exr-arms {fig=r1-01-exr-arms width=0.8}
An interferometer with unequal arms, for @exr:gal-unequal-arms. The arm of length $L_1$ lies along the ether wind $v$ and the arm of length $L_2$ across it. A turn by $90^\circ$ swaps the two directions.
:::

::: exercise exr:gal-beta-series {level=2 kind=computation}
(a) Find the exact difference $1/(1 - \beta^2) - 1/\sqrt{1 - \beta^2}$ for $\beta = 0.1$ and for $\beta = 10^{-4}$, and compare each with $\beta^2/2$. (b) Your calculator may give zero for $\beta = 10^{-4}$. Why? (c) Show that the next term of the series is $\tfrac58 \beta^4$, and check it against the result for $\beta = 0.1$.
:::

## The answer of 1887

::: exercise exr:gal-swing-sodium {level=1 kind=computation}
Michelson and Morley found their fringes first with the yellow light of sodium, of wavelength \qty{589}{nm}. (a) Find the amplitude of the swing of @eq:gal-swing for arms of \qty{11}{m} at $\beta = 10^{-4}$. (b) The screw of their telescope read to a fiftieth of a fringe. How many divisions of the screw is the amplitude? (c) Why does the choice of the light hardly change the test?
:::

::: exercise exr:gal-seasons {level=2 kind=estimation}
Suppose that the Sun moves through the ether at \qty{20}{km/s}, in the plane of the orbit of the Earth (@fig:gal-exr-seasons). (a) Find the largest and the smallest speed of the Earth through the ether during the year. (b) Find the amplitude of the swing of @eq:gal-swing at each, for arms of \qty{11}{m} and light of \qty{550}{nm}. (c) Michelson and Morley turned their stone in July only. Could the ether have hidden from them by this chance? What would readings every three months have added?
:::

::: figure fig:gal-exr-seasons {fig=r1-01-exr-seasons width=0.8}
The orbit of the Earth seen from above, for @exr:gal-seasons, not to scale. The Sun moves through the ether at \qty{20}{km/s} to the right. The Earth moves round the Sun at \qty{29.8}{km/s}. At A its orbital velocity points with the motion of the Sun, and half a year later, at B, against it.
:::

::: exercise exr:gal-mm-data {level=2 kind=data}
The data set `data/E3/michelson-morley-1887` holds the six sets of readings of 1887, in divisions of the screw at the 17 marks of a turn. (a) Take the noon set of 8 July. Remove the straight creep by a line through the first and the last reading, and convert to fringes with 0.02 fringe for each division. (b) Fit $p\cos 2\varphi + q\sin 2\varphi$ to the 16 values that remain, by least squares or with a spreadsheet, and find the amplitude $\sqrt{p^2 + q^2}$. (c) Compare it with the 0.20 fringe of @eq:gal-swing at $\beta = 10^{-4}$, and with the scatter of the readings about your fit.
:::

## Ways out

::: exercise exr:gal-rain {level=1 kind=computation}
Rain falls straight down at \qty{8.0}{m/s}, and a cyclist rides at \qty{5.0}{m/s} (@fig:gal-exr-rain). (a) At what angle from the vertical does the rain come at the cyclist? (b) At what speed do the drops hit the cyclist? (c) Which quantity of @eq:gal-aberration plays the part of the \qty{8.0}{m/s}, and which the \qty{5.0}{m/s}?
:::

::: figure fig:gal-exr-rain {fig=r1-01-exr-rain width=0.8}
Rain that falls straight down at \qty{8.0}{m/s} on a cyclist who rides to the right at \qty{5.0}{m/s}, for @exr:gal-rain. Relative to the cyclist the rain comes slanting from in front, at the angle $\alpha$ from the vertical.
:::

::: exercise exr:gal-double-fold {level=3 kind=derivation}
A star moves round a circle with the speed $\beta c$ and the period $P$. Its velocity toward us is $\beta c\cos(2\pi t/P)$. Under the rule of Ritz its light moves toward us at $c(1 + \beta\cos(2\pi t/P))$ over the distance $D$. (a) Show that, to first order in $\beta$, light sent at the time $t$ arrives at $t + D/c - (D/c)\beta\cos(2\pi t/P)$. (b) The images come out of order when the arrival time decreases while $t$ grows. Show that this happens for $(D/c)\beta > P/(2\pi)$. (c) Find the distance beyond which a star with $\beta = 10^{-4}$ and $P = \qty{10}{d}$ would show scrambled orbits, in light years. (d) Many such stars are much farther away. What do their orbits say about the rule of Ritz?
:::

::: exercise exr:gal-contraction-earth {level=1 kind=computation}
By the contraction of FitzGerald and Lorentz, by how much would the diameter of the Earth, \qty{12742}{km}, shrink along its motion at \qty{29.8}{km/s}? Why could no one on the Earth measure it?
:::

::: exercise exr:gal-kennedy {level=2 kind=computation}
In the instrument of Kennedy and Thorndike the arms differed by $L_1 - L_2 = \qty{16}{cm}$, and the light of mercury had the wavelength \qty{546.1}{nm}. (a) Take the contraction but no slow clocks. Show from @eq:gal-t-perp that the difference of the two round trips is $2(L_1 - L_2)/(c\sqrt{1 - \beta^2})$. Show that a change of $\beta$ moves the fringes by about $(L_1 - L_2)(\beta_A^2 - \beta_B^2)/\lambda$. (b) Find that shift if the speed of the Earth through the ether changes from \qty{20}{km/s} to \qty{40}{km/s} over half a year.
:::

## The cable lab

::: exercise exr:gal-lab-unknown {level=2 kind=data}
The lab of @sec:gal-cable-lab is run with an unknown cable of velocity factor 0.66 in place of the long one. @fig:gal-exr-counts shows the counts of \num{10000} edges, after the zero is taken away. (a) Find the mean count and the delay. (b) Find the length of the unknown cable, with the short cable of \qty{1}{m} on the other input. (c) What error of the length comes from the counts, if the scatter of single runs is half a count?
:::

::: figure fig:gal-exr-counts {fig=r1-01-exr-counts width=0.8}
Simulated readings, not a measurement, for @exr:gal-lab-unknown. The counts of \num{10000} edges in steps of \qty{8}{ns}, after the zero is taken away. There are 25 counts in 4000 runs and 26 counts in 6000 runs.
:::

::: exercise exr:gal-dither {level=2 kind=derivation}
A delay is $n + f$ counts, with $n$ a whole number and $0 \le f < 1$. The edge starts at a random place inside a count, spread evenly. (a) Show that the board reads $n + 1$ counts with the probability $f$ and $n$ counts with the probability $1 - f$. (b) Show that the mean reading is $n + f$, the true delay. (c) Show that the scatter of single readings is $\sqrt{f(1 - f)}$ counts, largest for $f = 0.5$. (d) Why would an edge locked to the crystal of the board give no such help?
:::

::: exercise exr:gal-echo {level=3 kind=context}
The lab uses two cables. With one cable and one pin, the board can time an echo instead. Leave the far end of the cable open, and the edge comes back to the near end after a round trip. (a) Explain why the series resistor of \qty{50}{\ohm} is needed for a clean echo. (b) For \qty{50}{m} of RG-58, how many counts does the round trip take? (c) Design the program and the steps of the lab with the echo, and say which errors it removes and which it adds.
:::
