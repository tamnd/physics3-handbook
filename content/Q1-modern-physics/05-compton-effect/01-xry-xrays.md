---
title: "X-rays: how to make them and their spectrum"
---

Chapter 1 told how Röntgen found X-rays in 1895, where cathode rays hit the glass of his tube (@sec:cri-new-rays). This section describes the tube that makes X-rays today, and the two parts of its spectrum: a continuum that ends sharply at a shortest wavelength, and lines that belong to the metal of the target. The shortest wavelength gives a third way to measure $h$, after Planck's law and the photoelectric effect.

## The X-ray tube

An **X-ray** is electromagnetic radiation with a wavelength from about $\qty{0.01}{nm}$ to $\qty{10}{nm}$, shorter than ultraviolet light and longer than most gamma rays. Its photons have energies from about $\qty{100}{eV}$ to $\qty{100}{keV}$, a thousand to a hundred thousand times the energy of a photon of visible light. The two names overlap: an X-ray comes from electrons, and a gamma ray from a nucleus.

The tube of @fig:xry-tube is the kind that William Coolidge built in 1913 [@coolidge1913]. A hot filament of tungsten, the cathode, gives off electrons. A high voltage $V$, from about $\qty{20}{kV}$ to $\qty{150}{kV}$, accelerates them across a vacuum to a block of metal, the anode or target. Each electron arrives with the kinetic energy $eV$, whatever path it took, and stops in the metal within a few micrometres. X-rays leave the target in all directions, and a thin window of beryllium, which absorbs few X-rays, lets a beam out.

::: figure fig:xry-tube {fig=q1-05-tube width=1 alt="A scheme of a glass tube in a horizontal line. On the left a coiled filament, labelled cathode, is joined to a small source labelled heater. On the right a thick block with a slanted face, labelled target, is joined to a cooling pipe. A high voltage V joins the cathode to the target below the tube. A narrow beam of electrons, labelled electrons, goes from the filament to the slanted face. From the spot where it hits, three straight arrows labelled X-rays go down through a small window labelled beryllium window in the wall of the tube."}
An X-ray tube of the kind of Coolidge, a scheme not to scale. Electrons from the hot filament are accelerated through the voltage $V$ and hit the target. X-rays leave the spot where they hit, and a window of beryllium lets them out. Most of the energy of the electrons heats the target, which is cooled.
:::

Most of the energy of the electrons only heats the target. Less than one percent of it leaves as X-rays at the voltages of this section, and the fraction grows with the voltage and with the atomic number of the target. So the target is a metal with a high melting point, such as tungsten or molybdenum, or a metal that conducts heat well, such as copper, on a block that water cools.

::: example ex:xry-electrons (The electrons of a 30 kV tube)
A tube runs at $V = \qty{30}{kV}$. Find the speed of the electrons when they reach the target.

Each electron gains the kinetic energy $K = eV = \qty{30}{keV}$. This is 5.87 percent of the rest energy $m_\mathrm{e}c^2 = \qty{511.0}{keV}$, so the relations of Chapter 2 are needed. By @eq:fst-kinetic, $\gamma = 1 + K/(m_\mathrm{e}c^2) = 1.0587$, and $\beta = \sqrt{1 - 1/\gamma^2} = 0.3284$. The electrons arrive at a third of the speed of light, $\qty{9.84e7}{m/s}$. The formula $K = \frac{1}{2}m_\mathrm{e}v^2$ would give $\beta = 0.3427$, 4 percent too high.
:::

## Bremsstrahlung

When a fast electron passes near a nucleus in the target, the electric force of the nucleus bends its path and slows it down, @fig:xry-bremsstrahlung. A charge that accelerates radiates, by the Larmor formula of @sec:cri-atoms. The radiation that a charge sends out when it is slowed down or bent in this way is **bremsstrahlung**, German for "braking radiation". An electron can lose a small part of its energy in one encounter or most of it, and it usually loses its energy in many encounters, so the photons of bremsstrahlung have all energies from zero up to the kinetic energy of the electron. Their spectrum is a continuum.

::: figure fig:xry-bremsstrahlung {fig=q1-05-bremsstrahlung width=0.8 alt="A scheme of a dot labelled nucleus plus Ze near the centre. A path labelled electron comes in from the left along a straight line above the nucleus, bends down around it, and leaves to the lower right more slowly, shown by shorter arrows. From the bend a wavy arrow labelled photon h nu goes up to the right."}
Bremsstrahlung, a scheme. The electric force of the nucleus bends the path of the electron and slows it down, and the electron sends out a photon. The photon takes the kinetic energy that the electron loses.
:::

Kramers found in 1923 a simple model of the continuum of a thick target, in which each electron stops in the metal [@kramers1923]. The intensity per unit frequency falls linearly from zero frequency to an end. Per unit wavelength, the same spectrum is

$$
I_\lambda \propto Z\left(\frac{1}{\lambda_\mathrm{min}} - \frac{1}{\lambda}\right)\frac{1}{\lambda^2}, \qquad \lambda > \lambda_\mathrm{min},
$$ {#eq:xry-kramers}

where $Z$ is the atomic number of the target and $\lambda_\mathrm{min}$ the shortest wavelength, which the next part gives. The factor $1/\lambda^2$ comes from the change of variable from the frequency to the wavelength, as for Planck's law in Chapter 3. The derivative of @eq:xry-kramers is zero where $\lambda = \frac{3}{2}\lambda_\mathrm{min}$, so the continuum has its peak at one and a half times the shortest wavelength. The model holds for the X-rays made inside the target. The target and the window absorb the longest wavelengths before they leave, so a real spectrum falls to zero on the long side too, and its peak moves to a shorter wavelength.

## The shortest wavelength

A classical electron that stops quickly sends out a short pulse, and a short pulse has a spectrum with no sharp end. The measured continuum has a sharp end, @fig:xry-tube-spectrum. Below a wavelength $\lambda_\mathrm{min}$ there are no X-rays at all, and $\lambda_\mathrm{min}$ depends on the voltage of the tube and not on the metal of the target.

The photon picture gives the end at once. One electron arrives with the kinetic energy $eV$. Each photon that it makes takes energy from the electron, so no photon can have more than $eV$. The largest frequency is $\nu_\mathrm{max} = eV/h$, and the shortest wavelength is

$$
\lambda_\mathrm{min} = \frac{hc}{eV}.
$$ {#eq:xry-lmin}

::: law law:xry-duane-hunt (The Duane-Hunt law) {evidence=xp:xry-duane-hunt lean="none: a law of nature tested by measurement; the algebra is one line"}
The continuous X-ray spectrum of a tube at the voltage $V$ has no wavelengths shorter than $\lambda_\mathrm{min} = hc/(eV)$. The law holds when the electrons reach the target with the kinetic energy $eV$, which needs a steady voltage and a good vacuum. The electrons also leave the cathode with a few electronvolts and enter the target past its work function, so the law neglects energies of a few eV against $eV$, a part in $10^4$ at $\qty{30}{kV}$.
:::

This is the **Duane-Hunt law**. In numbers, $hc/e = \qty{1239.84}{kV.pm}$, so

$$
\lambda_\mathrm{min} = \frac{\qty{1239.84}{pm}}{V/\qty{1}{kV}}.
$$ {#eq:xry-lmin-pm}

A tube at $\qty{30}{kV}$ gives no X-rays shorter than $\qty{41.33}{pm}$, and by @eq:xry-kramers its continuum has its peak near $\qty{62.0}{pm}$. Double the voltage, and the shortest wavelength halves.

::: figure fig:xry-tube-spectrum {fig=q1-05-tube-spectrum width=1 interactive=tube-spectrum alt="A plot of the intensity in arbitrary units, from 0 to 1.6, against the wavelength from 20 to 140 picometres, with three curves labelled 15 kV, 25 kV and 35 kV. Each curve is zero up to its own shortest wavelength, at 82.7, 49.6 and 35.4 picometres, then rises to a broad peak and falls slowly to the right. The 35 kV curve is the highest and the 15 kV curve the lowest. The 25 kV and 35 kV curves have two narrow spikes at the same places, labelled K beta at 63.2 picometres and K alpha at 71.1 picometres; the spikes of the 35 kV curve are taller. The 15 kV curve has no spikes. A dotted vertical line at 62.0 picometres is labelled K edge."}
The spectrum of a tube with a molybdenum target at three voltages, from Kramers' model of the continuum, @eq:xry-kramers, with the lines added at the wavelengths of the NIST database [@deslattes2003]; a model, not a measurement. The absorption of the window is left out, and the heights of the lines are drawn for the picture. The continuum ends at $\lambda_\mathrm{min} = hc/(eV)$. The lines K-alpha and K-beta appear only when $eV$ is more than the energy of the K edge, $\qty{20.0}{keV}$.
:::

::: experiment xp:xry-duane-hunt (The least voltage for six wavelengths, 1915)
William Duane and Franklin Hunt at Harvard ran a tungsten tube of Coolidge from a battery of storage cells, which gives a steady voltage [@duane1915]. They reflected the X-rays from a crystal of calcite, by Bragg's law of @sec:xry-bragg, so that only one wavelength $\lambda_0$ reached the ionization chamber, and they raised the voltage until the chamber first saw rays. This least voltage $V_0$ is the voltage at which $\lambda_0$ is the shortest wavelength of the tube. They did this at six angles of the crystal. With their spacing of calcite and a correction of 2.5 minutes of arc to each angle, the six points are

| $V_0$ (kV) | 39.15 | 37.95 | 34.90 | 32.25 | 28.40 | 25.00 |
| --- | --- | --- | --- | --- | --- | --- |
| $\lambda_0$ (pm) | 31.20 | 32.26 | 34.91 | 37.56 | 42.85 | 49.20 |

The extract of their table is the data set `data/Q1/duane-hunt1915`.
:::

The products $V_0\lambda_0$ are the same within 1 percent at all six points, as @eq:xry-lmin says. Each point gives $h = eV_0\lambda_0/c$, @fig:xry-duane-hunt. With the exact $e$ of today, the six values have the mean $h = \qty{6.522e-34}{J.s}$ and the standard deviation $\qty{0.035e-34}{J.s}$, so the standard error of the mean is $\qty{0.014e-34}{J.s}$. The exact value is $\qty{6.626e-34}{J.s}$, 1.6 percent higher, which is seven standard errors. The scatter of the six points cannot explain the difference; it is a systematic error that is the same for all six. An error of $0.04°$ in the angle scale, the size of their correction for the slit, changes $\sin\theta$ at $3°$ by 1.4 percent, and the calibration of the voltmeter could be off by a percent. Duane and Hunt used $e = 4.71 \times 10^{-10}$ esu, 2 percent below the value of today, and found $h = 6.39 \times 10^{-27}$ erg s, close to the value of Planck at the time, $6.41 \times 10^{-27}$ erg s.

::: figure fig:xry-duane-hunt {fig=q1-05-duane-hunt width=1 alt="A plot of the shortest wavelength lambda min in picometres, from 0 to 55, against one over the voltage, from 0 to 0.045 per kilovolt. Six dots lie close to a straight line from the origin; the highest is at 0.040 per kilovolt and 49.2 picometres. A solid line through the origin, labelled 1220 kV pm, passes through the dots. A dashed line through the origin, labelled hc over e equal to 1240 kV pm, lies a little above it."}
The six points of Duane and Hunt (1915), the shortest wavelength against the inverse of the voltage, with the correction of 2.5 minutes of arc to their angles. The solid line has the mean slope $V_0\lambda_0$ of the six points. The dashed line is $\lambda_\mathrm{min} = hc/(eV)$ with the exact constants.
:::

## Characteristic lines

On top of the continuum, each metal adds sharp lines, @fig:xry-tube-spectrum. Their wavelengths do not change with the voltage, and they differ from one metal to the next: these are the **characteristic X-rays** of the target. A molybdenum target has a strong line K-alpha at $\qty{71.1}{pm}$ and a weaker line K-beta at $\qty{63.2}{pm}$. A copper target has K-alpha at $\qty{154.2}{pm}$. Charles Barkla found in 1906 to 1911 that each element sends out a hard group of X-rays, which he called K, and a softer group, L, before anyone could measure their wavelengths.

The lines come from the inner electrons of the atoms of the target, @fig:xry-levels. The electrons of an atom are in shells: two electrons in the innermost shell K, eight in the next shell L, then M and so on. A fast electron of the beam can knock an electron out of the K shell and leave a hole. An electron of the L shell then falls into the hole and sends out a photon with the difference of the two energies. This photon is the line K-alpha. An electron that falls from the M shell gives the line K-beta, with a larger energy:

$$
h\nu_{\mathrm{K}\alpha} = E_\mathrm{L} - E_\mathrm{K}, \qquad h\nu_{\mathrm{K}\beta} = E_\mathrm{M} - E_\mathrm{K},
$$ {#eq:xry-line-energy}

where $E_\mathrm{K}$, $E_\mathrm{L}$ and $E_\mathrm{M}$ are the energies of an electron in the shells, all negative. A hole in the L shell, filled from the M shell, gives the line L-alpha, at a longer wavelength.

::: figure fig:xry-levels {fig=q1-05-levels width=0.8 alt="An energy diagram with horizontal lines. The top line, labelled free electron 0, is at zero. Below it are short lines labelled M and L, and far below a line labelled K at minus 20.0 keV. An arrow labelled K edge 20.0 keV goes up from K to zero. Two downward arrows end on K: a short one from L labelled K alpha 17.4 keV and a longer one from M labelled K beta 19.6 keV. A short downward arrow from M to L is labelled L alpha."}
The levels of the inner electrons of molybdenum, a scheme not to scale. A hole in the K shell is filled from the L shell (K-alpha) or from the M shell (K-beta). Removing a K electron needs at least $\qty{20.0}{keV}$, the energy of the K edge. The energies are those of the NIST database [@deslattes2003].
:::

To knock out a K electron, the electron of the beam needs at least the binding energy of the K shell, the energy of the K edge. For molybdenum this is $\qty{20.0}{keV}$, so the K lines appear only when the voltage is more than $\qty{20.0}{kV}$. In @fig:xry-tube-spectrum the tube at $\qty{15}{kV}$ gives only the continuum. At $\qty{25}{kV}$ and $\qty{35}{kV}$ the K lines appear, and they grow with the voltage. The photon of K-alpha has less energy than the K edge, $\qty{17.4}{keV}$ in place of $\qty{20.0}{keV}$, because the electron that fills the hole was itself bound in the L shell.

A spectrometer of high resolution splits K-alpha into two lines, K-alpha 1 at $\qty{70.93}{pm}$ and K-alpha 2 at $\qty{71.36}{pm}$ for molybdenum, from two levels of the L shell. The first is about twice as strong as the second. A spectrometer that does not split them sees one line at the mean with the weights 2 and 1, $\qty{71.07}{pm}$, which this chapter rounds to $\qty{71.1}{pm}$.

A tube for medical images has a target of tungsten and runs at about $\qty{50}{kV}$ to $\qty{120}{kV}$. A sheet of aluminium a few millimetres thick in the beam absorbs most of the photons of low energy. Those photons would stop in the skin, give a dose to the patient, and add nothing to the image.

::: check chk:xry-xrays
1. A tube runs at $\qty{50}{kV}$. What is the shortest wavelength of its X-rays, and where does Kramers' model put the peak of the continuum?
2. A tube with a copper target runs at $\qty{20}{kV}$, and the K edge of copper is at $\qty{8.98}{keV}$. Does its spectrum have the K lines of copper? Does the spectrum of a molybdenum target at the same voltage have them?
3. Why is the photon of K-alpha less energetic than the energy needed to make the hole in the K shell?
:::
