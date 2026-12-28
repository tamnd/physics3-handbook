---
title: Exercises
---

## Moving clocks

::: exercise exr:tdl-predict-check {level=1 kind=computation}
Look at the two counts that you wrote for the prediction of the chapter opening. (a) Redo them with $\gamma$ for $0.995c$ and the time of \qty{6.4}{\micro s}. (b) Frisch and Smith counted $408 \pm 9$ an hour at sea level. Which of your counts is near it? (c) The count with dilation comes out a little high. Use @sec:tdl-muons-cosmic to say why.
:::

::: exercise exr:tdl-reciprocal {level=2 kind=computation}
Redo @ex:tdl-train for a train at $0.8c$ and platform clocks A and B \qty{2.40}{km} apart. (a) What do B and the train clock read as they meet? (b) In the frame of the train, how much does clock A advance during the trip? (c) By how much is B ahead of A in the frame of the train? (d) Show that (b) and (c) add up to the reading of B in (a).
:::

::: exercise exr:tdl-iss {level=2 kind=estimation}
An astronaut spends \qty{340}{d} on a space station that circles the Earth at \qty{7.66}{km/s}. Leave out the effect of height, which Chapter 12 treats. (a) Use $\gamma \approx 1 + \beta^2/2$ (@eq:pst-gamma-small) to find how much less her watch shows than a clock on the ground. (b) How many years in orbit would make her watch fall behind by one second?
:::

::: exercise exr:tdl-pion {level=1 kind=computation}
Charged pions at rest have a mean life of \qty{26.0}{ns}. A beam of pions leaves a target at $0.99c$. (a) Find their mean life in the laboratory. (b) What fraction is left after a flight of \qty{30}{m}? (c) What fraction would be left if moving pions lived as long as pions at rest?
:::

## Muons

::: exercise exr:tdl-fs-errors {level=2 kind=computation}
Use the counts of Frisch and Smith in @sec:tdl-muons-cosmic. (a) Add up the six runs on the summit. Find the average and its error $\sqrt{N}/n$, where $N$ is the total and $n$ the number of runs. (b) Do the same for the five runs at Cambridge. (c) The scatter of counting would give each run a spread of about $\sqrt{563}$ on the summit. Compare with the standard deviation of the six runs.
:::

::: exercise exr:tdl-fs-gamma {level=2 kind=computation}
Frisch and Smith found that a fraction $0.722$ of their muons survived the fall of \qty{1907}{m}. (a) Take $\beta = 1$ and $\tau = \qty{2.211}{\micro s}$, and find $\gamma$ from $e^{-1907/(\gamma c \tau)} = 0.722$. (b) The error of the fraction is $0.021$. Find $\gamma$ for a fraction of $0.70$. (c) What fraction, and what count from 563, would $\gamma = 1$ give?
:::

::: exercise exr:tdl-rossi {level=2 kind=estimation}
The stations of Rossi and Hall were \qty{1616}{m} and \qty{3240}{m} above sea level. (a) Show that a fall of height $h$ leaves the fraction $e^{-h/(\beta\gamma c\tau_\mu)}$ of the muons. (b) Find the fraction between the two stations for $\beta\gamma = 5$ and for $\beta\gamma = 10$. (c) Find both fractions without dilation. Which pair of numbers shows that slow muons decay faster in flight?
:::

::: exercise exr:tdl-decay-length {level=3 kind=derivation}
(a) Show that a particle with the mean life $\tau$ at rest goes the distance $\beta\gamma c\tau$ on average before it decays. (b) Show that $\beta\gamma = p/(mc)$ for a particle of momentum $p = \gamma m v$ and mass $m$. (c) Find the average distance for a muon with $pc = \qty{1}{GeV}$ and $mc^2 = \qty{105.7}{MeV}$. (d) What fraction of such muons, made \qty{15}{km} up, reaches the ground?
:::

## Muons in a ring

::: exercise exr:tdl-ring-time {level=1 kind=computation}
The muons of the ring of CERN have the mean life \qty{64.44}{\micro s}. (a) What fraction is left after \qty{200}{\micro s}? (b) How many turns of \qty{44}{m} does a muon make in that time? (c) What fraction would be left if the muons lived \qty{2.197}{\micro s}? Give the power of ten.
:::

## Moving rods

::: exercise exr:tdl-ship {level=1 kind=computation}
A spaceship \qty{120}{m} long in its own frame passes a space station at $0.8c$. (a) How long is the ship for the station? (b) How long does the ship take to pass one point of the station, by the clock at that point? (c) How long does it take by the clocks of the ship? (d) Which clock is present at both events in (b) and (c), and how are the two times related?
:::

::: exercise exr:tdl-two-frames {level=2 kind=computation}
A muon of energy \qty{1}{GeV} is made \qty{15}{km} above the ground and falls straight down. Its rest energy is \qty{105.7}{MeV}. (a) Find $\gamma$ and $\beta$. (b) In the frame of the ground, find the time of the fall, the mean life of the muon, and the fraction that survives. (c) In the frame of the muon, find the thickness of the air, the time of the crossing and the fraction that survives. (d) Compare.
:::

::: exercise exr:tdl-earth {level=2 kind=estimation}
(a) Show that for $v \ll c$ a rod of length $L_0$ is shorter by about $L_0\beta^2/2$. (b) The Earth moves round the Sun at \qty{29.8}{km/s}. By how much is its diameter of \qty{12742}{km} shorter in the frame of the Sun, along the motion? (c) What fraction of the diameter is that?
:::

## What a camera sees

::: exercise exr:tdl-terrell-cube {level=1 kind=computation}
A cube of side \qty{2.0}{m} passes a distant camera at $0.9c$, across the line of sight. (a) How wide do its near face and its rear face look in the photograph? (b) By what angle does the cube seem turned? (c) Show that the two widths fit a cube of side \qty{2.0}{m} at rest.
:::

::: exercise exr:tdl-terrell-car {level=2 kind=estimation}
A car \qty{4}{m} long passes a distant camera at \qty{30}{m/s}. (a) How wide does its rear face look in the photograph, by @eq:tdl-terrell-widths? (b) By what angle does the car seem turned? Give it in degrees. (c) By how much is the near side of the car shorter than \qty{4}{m}? Why did no one notice the Terrell rotation before 1959?
:::

## The lab

::: exercise exr:tdl-lab-time {level=2 kind=computation}
Two detectors count 0.28 muons each second on the roof of @sec:tdl-muon-lab. The ratio of the rates has the error $\sigma_R \approx R\sqrt{2/N}$ when each place counts about $N$ muons. (a) How many muons must each place count so that the predictions 0.989 and 0.818 lie five errors apart? How many hours is that at each place? (b) How many muons, and how many days at each place, would show the drop of 0.011 from 1 that dilation still leaves, at three errors?
:::

::: exercise exr:tdl-lab-mountain {level=2 kind=computation sim=muons}
For a detector on the summit of Mount Washington and one at sea level, \qty{1907}{m} lower, the program `sims/R1/muons` gives the ratio 0.771 with time dilation and 0.028 without it. It takes \qty{1.2}{kg/m^3} for the air all the way down. (a) The summit counts 0.28 muons each second. How many does sea level count in one hour, in each case? (b) Frisch and Smith found 0.722 for their narrow band of speeds near $0.995c$. Why is the ratio for all speeds higher? (c) The program uses the spectrum of sea level on the summit too. The true spectrum on the summit has more slow muons, since fewer have decayed or stopped. Which way does that move the ratio with dilation?
:::

::: exercise exr:tdl-lab-floors {level=2 kind=estimation}
A student does the lab inside a tower, on the top floor and on the ground floor. Between them lie 30 floors of concrete, each \qty{20}{cm} thick and about \qty{46}{g/cm^2}. (a) How many metres of air at \qty{1.2}{kg/m^3} weigh as much? (b) A muon loses about \qty{2}{MeV} in each \qty{1}{g/cm^2}. What energy does it need to cross the floors? (c) The program gives the ratio 0.40 even with dilation. What would the student conclude if she compared it with the predictions for \qty{100}{m} of air?
:::

## Light delay and dilation

::: exercise exr:tdl-ticks {level=2 kind=computation}
A clock flies straight toward you at $0.6c$ and then, after it passes, straight away from you. It sends a flash at each tick, once each second of its own time. (a) How long is the time between two flashes in your frame, where they are sent? (b) In that time the clock comes nearer by $v$ times it. How long apart do the flashes reach you as it comes nearer? (c) How long apart as it goes away? (d) Take out the time that the light travels. What interval is left, both ways?
:::
