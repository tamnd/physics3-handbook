---
title: The nucleus
---

::: figure fig:rth-opening {fig=q1-06-opening width=1 alt="A scheme of an apparatus in a vertical cut. A round box labelled B stands on a flat platform labelled A, and a plate labelled P closes its top. A tube labelled T comes up through the middle of the platform, through a joint labelled C, and holds a thin foil labelled F at its top. Left of the foil a small source labelled R sits in a holder with a slit labelled D, and a thin beam goes from R through D to F. A distance of 2.5 cm is marked from R to F. A microscope labelled M goes through the right wall of the box, and a screen labelled S is fixed to its inner end. A dashed circle of radius 1.6 cm around F passes through S. A curved arrow under the platform shows that the platform and the box turn. Below the platform, the tube goes down to a stand labelled L."}
The apparatus of Geiger and Marsden (1913), redrawn as a scheme after their Fig. 1 [@geiger1913]. The source R and the foil F sit on the tube T, which is fixed to the stand L. The box B turns on the platform A with the microscope M and the screen S, so the screen sees the foil from any angle. The distances of 2.5 cm and 1.6 cm are drawn to scale; the rest is not.
:::

From 1909 to 1913, Hans Geiger and Ernest Marsden spent many hours in a dark room in Manchester. They counted small flashes of light through a microscope. Each flash on a screen of zinc sulphide marked the hit of one alpha particle. In 1913 the screen turned around a gold foil, @fig:rth-opening. They counted the alpha particles that the foil turned through angles from $5°$ to $150°$ [@geiger1913]. Most went straight through. A few came back towards the source. Ernest Rutherford later described the moment [@rutherford1938]. It was "almost as incredible as if you fired a 15-inch shell at a piece of tissue paper and it came back and hit you".

The question of this chapter: alpha particles of several MeV fall on a gold foil less than a micrometre thick, and some come back. What did Rutherford learn from the alpha particles that came back?

He learned that the positive charge of an atom and nearly all its mass sit in a small nucleus at its centre. An alpha particle that passes close to the nucleus feels a force about thirty million times stronger than the largest force in Thomson's atom. It follows a hyperbola, as a comet does near the Sun, but the force pushes it away. The angle of the hyperbola fixes the share of alpha particles turned through each angle. Geiger and Marsden's counts follow this share, and so they measure the charge and the size of the nucleus.

Section 1 computes what Thomson's atom does to an alpha particle (@sec:rth-thomson-atom). Each atom turns it by less than a hundredth of a degree, and many atoms together cannot turn it back. Section 2 describes the large angles that Geiger and Marsden saw in 1909 and Rutherford's idea of 1911 (@sec:rth-large-angles). Section 3 solves the orbit of an alpha particle near a nucleus (@sec:rth-orbits). Section 4 turns the orbit into the cross section, which a counter can measure (@sec:rth-cross-section). Section 5 tests the formula against the counts of 1913 (@sec:rth-data). Section 6 asks how big the nucleus is (@sec:rth-size), and Section 7 what it is made of (@sec:rth-protons-neutrons). In the lab of Section 8 you find a hidden shape with marbles (@sec:rth-marble-lab), and Section 9 collects six misconceptions (@sec:rth-misconceptions).

## Goals

- Estimate the deflection of an alpha particle by Thomson's atom, and show that large angles are then all but impossible.
- Solve the hyperbolic orbit in a repulsive Coulomb field with the conservation laws of mechanics, and relate the impact parameter to the angle.
- Define the cross section and the differential cross section, and derive the Rutherford formula with its conditions.
- Test the formula with the counts of Geiger and Marsden against the angle, the thickness of the foil and the energy.
- Estimate the size of the nucleus from the closest approach and from the charge radii, and fit $R = r_0 A^{1/3}$.
- Describe the nucleus as protons and neutrons, and use the unified mass unit and the binding energy per nucleon.

## Prerequisites

You need from Chapter 1 the alpha rays (@sec:cri-new-rays) and Thomson's model of the atom (@sec:cri-atoms), and from Chapter 2 the electronvolt (@sec:fst-units). From the mechanics of M1 you need the impact parameter (@sec:collisions-in-2d) and the centre-of-mass frame with the reduced mass (@sec:centre-of-mass-frame). You also need the shape of an orbit (@sec:orbit-shape). From E1 you need the field of a uniformly charged ball (@sec:gau-symmetry). The mathematics is the derivative of the trigonometric functions (math3:N1, Chapter 7) and the solid angle (math3:N2, Chapter 11).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. An alpha particle crosses about 1900 atoms in a thin gold foil, and each atom turns it by less than $0.01°$. Can the foil turn it through $90°$?
2. You double the energy of the alpha particles. Does the number turned back through more than $90°$ grow, stay the same or fall, and by what factor?
3. Two alpha particles with the same energy pass a gold nucleus. One is turned through $90°$, and the other comes straight back. Which one comes closer to the nucleus?
4. A gold nucleus is about $\qty{14}{fm}$ across. Is the area that turns alpha particles of $\qty{7.7}{MeV}$ through more than $90°$ smaller or larger than the area of the nucleus?
