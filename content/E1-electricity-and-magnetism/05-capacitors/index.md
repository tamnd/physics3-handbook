---
title: Conductors, capacitors and dielectrics
---

::: figure fig:cap-opening {fig=e1-05-opening width=1}
Left: the flash circuit of a camera. A circuit raises the 1.5 V of a battery and charges a capacitor to about 330 V. A switch then lets the capacitor empty through the flash tube in about a millisecond. Right: a capacitor that you can make at home, two sheets of kitchen foil with sheets of paper between them, pressed flat by a book. The lab of this chapter measures $\varepsilon_0$ with it.
:::

A disposable camera runs on one AA cell of 1.5 V, but its flash tube needs some hundreds of volts and a power of kilowatts. For a few seconds before each photo, a small circuit charges a capacitor to about 330 V. When you press the button, the capacitor empties through the tube in about a millisecond. The battery cannot give this power, but it can fill the capacitor slowly, and the capacitor gives the energy back all at once.

A capacitor is two conductors close together, with an insulator between them. This chapter starts with the conductors: where the charge on a conductor goes, why the field is strongest at a sharp point, and how a charge near a metal plate pulls on the plate. Then it puts two conductors together and asks how much charge they hold for each volt, and where the energy goes. The last part puts an insulator between the conductors. Its molecules turn or stretch in the field, and the capacitor holds more charge at the same voltage. So the question of the chapter is this: why does a capacitor store energy, and why does a sheet of plastic between its plates let it store more?

## Goals

After this chapter you can:

- state the conditions at the surface of a conductor, and use the method of images for a charge near a conducting plane;
- compute the capacitance of plates, spheres and coaxial cylinders, and combine capacitors in series and in parallel;
- compute the energy of a capacitor from its charge and from its field, and show that the two agree;
- explain polarization at the scale of molecules, define $\mathbf{P}$, $\mathbf{D}$ and $\kappa$, and compute the field in a dielectric;
- measure $\varepsilon_0$ to about 5 % with kitchen foil and a multimeter.

## Are you ready?

::: check chk:cap-ready
1. Two large parallel plates carry \qty{+2.0}{µC/m^2} and \qty{-2.0}{µC/m^2}. What is the field between them? Chapter 2 derives it.
2. The field between two plates \qty{2.0}{mm} apart is uniform and has the size \qty{5.0e3}{V/m}. What is the potential difference between the plates? Chapter 4 gives $\Delta V = Ed$.
3. Find $\int_0^Q (q/C)\,\mathrm{d}q$ for a constant $C$.
4. A water molecule has the dipole moment \qty{6.2e-30}{C m}. What is the largest torque on it in a field of \qty{2.0e5}{N/C}? Chapter 2 gives the torque.
:::

The answers are in the solutions at the end of the chapter.

## Predict

::: figure fig:cap-predict {fig=e1-05-predict width=0.8}
Two metal plates, joined to a battery, with a plastic sheet that fills half of the gap.
:::

@fig:cap-predict shows two metal plates joined to a battery. You slide a sheet of plastic into the gap between them. Write down your answers before you read on. Does the charge on the plates go up, go down or stay the same? Does the field between the plates change? Now disconnect the battery first and slide the sheet in again: what happens to the potential difference? @sec:cap-dielectrics answers these questions in @ex:cap-predict.
