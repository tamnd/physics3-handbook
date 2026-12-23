---
title: The photoelectric effect
---

::: figure fig:pho-opening {fig=q1-04-opening width=1 alt="A scheme of a vacuum vessel drawn as a large rounded box. In the middle a wheel carries three small cylinders labelled Na, K and Li. The cylinder on the left faces a window in the left wall, through which a wavy arrow labelled mercury light enters. A dashed arc around the left cylinder is labelled copper gauze. Above the left cylinder a small blade labelled knife is joined by a dotted line to a box labelled magnet outside the top of the vessel. On the right of the wheel a vertical plate is labelled plate for the contact potential. A pipe at the bottom is labelled to the pump."}
The idea of Millikan's apparatus of 1916, redrawn as a scheme from the description in his paper, not to scale [@millikan1916]. A wheel inside a vacuum carries cylinders of sodium, potassium and lithium. A knife, moved from outside by a magnet, cuts a fresh surface from each metal. Light of one line of a mercury arc falls on the fresh surface, and a cage of copper gauze collects the electrons. The wheel can turn each metal to face a plate that measures the contact potential.
:::

In 1916 Robert Millikan in Chicago built a small machine shop inside a vacuum, @fig:pho-opening. Inside a glass vessel pumped to a low pressure, a wheel held cylinders of three alkali metals. A knife, worked by a magnet from outside, cut a thin layer from a cylinder and left a surface that no air had touched. Then Millikan let the light of one line of a mercury arc fall on the fresh metal. He measured the voltage that stopped the electrons it sent out. He did this for several lines of mercury, from the ultraviolet to the green [@millikan1916]. Millikan did not believe in quanta of light, and he expected a formula of Einstein's to fail. But his points fell on Einstein's line.

The question of this chapter: a dim violet light frees electrons from potassium at once, but a bright red light frees none. How can that be?

The answer is that light gives its energy to matter in quanta of the size $h\nu$, one quantum to one electron. A dim light has few quanta, but each one is large enough to free an electron. A bright red light has many quanta, but none is large enough. The constant $h$ is the constant of Planck from Chapter 3, and the photoelectric effect measures it in a new way.

The first section collects the facts. A phototube gives a current that grows with the power of the light, but its stopping potential does not grow with the power. The stopping potential grows with the frequency instead. Below a threshold frequency there is no current at all, and the current starts without delay (@sec:pho-observations). Estimates show that a classical wave cannot give these results. It would need seconds or days to free an electron in dim light. The energy that it gives would also grow with the intensity and fall with the frequency (@sec:pho-waves-fail). Einstein's light quanta of 1905 give all of them with one equation, $K_\mathrm{max} = h\nu - \phi$. The equation also predicts a straight line of the stopping potential against the frequency, with the slope $h/e$ (@sec:pho-einstein-equation). The rest of the chapter measures that line. Section 4 fits Millikan's data for sodium and gets $h$ with its uncertainty. Section 5 counts the photons in a beam of light. Section 6 applies the effect to solar cells, cameras and the eye. In the home lab of Section 7 you measure $h$ with LEDs, a small board and the spectrometer of Chapter 1. Section 8 collects six common misconceptions with the evidence against them.

## Goals

- Describe the phototube and its five results, with the current against the voltage for several powers and colours of the light.
- Define the stopping potential and the threshold frequency, and read the largest kinetic energy of the electrons from a stopping potential.
- Show by an estimate that a classical wave cannot give the threshold, the lack of delay and the dependence on the frequency.
- State Einstein's equation $K_\mathrm{max} = h\nu - \phi$ with its conditions, and read $h/e$ and $\phi$ from the line of $V_0$ against $\nu$.
- Fit Millikan's data of 1916 for sodium by least squares, and give $h$ with its uncertainty.
- Count the photons in a beam, and explain a photomultiplier, a solar cell and the threshold of vision.
- Measure $h$ with LEDs and the phone spectrometer, and name the systematic errors.

## Prerequisites

From Chapter 1 you need the facts of Lenard and the first estimate of the delay (@sec:cri-light-electrons). From Chapter 3 you need Planck's constant and the energy quantum (@sec:bbr-planck), and from Chapter 2 the electronvolt (@sec:fst-units). From E1 Electricity and Magnetism you need the electric potential and the intensity of an electromagnetic wave (@sec:emw-energy). The mathematics is the straight line and the least-squares fit (math3:P2, Chapter 10).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You double the power of the light on a metal. Does the speed of the fastest electrons grow, fall or stay the same?
2. Red light of any power frees no electrons from zinc. If you wait an hour, will it free some?
3. The light changes from green to violet. Does the voltage that stops the electrons grow, fall or stay the same?
4. In dim light, does the first electron leave at once, or after a delay?
