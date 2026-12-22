---
title: Geiger and Marsden's large angles
---

In 1909, as Rutherford told it later, Geiger asked him for a small piece of research for Ernest Marsden, a student of twenty. Rutherford proposed that Marsden look for alpha particles turned through large angles [@rutherford1938]. Section 1 says that there should be none. Marsden and Geiger found that some alpha particles come back from a plate of metal, about one in eight thousand from platinum. This section describes how they counted, what they found, and how Rutherford explained it in 1911.

## Counting flashes

How do you count particles that you cannot see? A fast alpha particle that hits a crystal of zinc sulphide makes a small flash of light, a scintillation. Through a microscope of low power, in a dark room, an observer sees each flash as a point of light. Each flash marks the arrival of one alpha particle. So the observer counts the flashes on a small area of the screen, about $\qty{1}{mm^2}$, for a minute at a time. The method is slow, and the eye tires, but it counts single particles.

The counts are small, so they scatter. If the observer counts $N$ flashes, the count has a standard deviation of about $\sqrt{N}$, as Chapter 7 shows. A count of 100 is uncertain by about 10 percent, and a count of 10 000 by 1 percent.

## The reflection from a plate

The first experiment looked for alpha particles that a plate of metal sends back to the side of the source, @fig:rth-gm1909.

::: experiment xp:rth-gm1909 (Alpha particles reflected by metal plates, 1909)
Geiger and Marsden filled a small conical glass tube with radium emanation, which sends out alpha particles [@geiger1909]. A thin window of mica closed one end of the tube. A plate of lead stood between the tube and a screen of zinc sulphide. So no alpha particle could reach the screen in a straight line. A plate of metal, the reflector, lay about $\qty{1}{cm}$ from the end of the tube. Alpha particles that the reflector turned back could reach the screen, and the observer counted them with a microscope. About one flash per minute came from the air without a reflector; the counts are corrected for it. For eight metals the counts per minute were

| Metal | Pb | Au | Pt | Sn | Ag | Cu | Fe | Al |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Atomic weight $A$ | 207 | 197 | 195 | 119 | 108 | 64 | 56 | 27 |
| Counts per minute | 62 | 67 | 63 | 34 | 27 | 14.5 | 10.2 | 3.4 |

The plates were thick enough to stop every alpha particle.
:::

::: figure fig:rth-gm1909 {fig=q1-06-gm1909 width=0.8 alt="A scheme of an apparatus in a plane. On the left a narrow cone labelled A B, the source tube, points down to the right, and its end B is closed by a thin line. Below it a long horizontal plate labelled R R, the reflector, lies on the floor. A thick vertical block labelled P, lead, stands above the plate with a gap under it, between the tube and a small screen labelled S on the right. A microscope labelled M looks at S from the right. Two arrows go from B down to the reflector, and from there one arrow goes up to the right, under the lead block, to the screen."}
The apparatus of Geiger and Marsden (1909), a scheme after their description [@geiger1909]. Alpha particles from the tube AB fall on the reflector RR. The lead plate P stops every particle that would go straight to the screen S. The microscope M sees only the particles that the reflector turns back.
:::

The heavier metals sent back more. Gold sent back 20 times as many alpha particles as aluminium. In a second test, gold foils were laid one on another, and the count grew with the number of foils. So the alpha particles came back from inside the metal, not from its surface. About half of them came from a layer of gold as thick as $\qty{2}{mm}$ of air in stopping power, about half a micrometre. To turn alpha particles back in such a thin layer, Geiger and Marsden remarked, a magnet would need about $10^9$ gauss, or $\qty{1e5}{T}$.

In a third test they put a source of radium C, a product of the emanation, in front of a plate of platinum. They counted the particles that came back and compared them with all the particles that fell on the plate. About one alpha particle in 8000 came back [@geiger1909]. For a picture of the atom in which every alpha particle goes straight through, this is a large share.

## One push, not many

Rutherford took up the result in 1911 [@rutherford1911]. Section 1 shows that many small pushes cannot turn an alpha particle back. So, he argued, a large angle must come from one push in a single encounter with one atom. Such a push needs a field much stronger than Thomson's atom can give. A field grows as $1/r^2$ close to a charge, so the charge must sit in a small volume.

So Rutherford put all the positive charge of the atom, and nearly all its mass, into a small central part, the **nucleus**. The electrons fill the rest of the atom, out to a radius of about $\qty{0.1}{nm}$. This is the **Rutherford model** of the atom. He treated the nucleus and the alpha particle as point charges and computed the orbit of the alpha particle near the nucleus. Section 3 does this computation.

How small must the nucleus be? An alpha particle of $\qty{7.7}{MeV}$ that heads straight at a gold nucleus stops when its kinetic energy has turned into electric potential energy. This happens at the distance of $\qty{29.5}{fm}$, as @ex:rth-closest computes. There the force on the alpha particle is $\qty{41.8}{N}$. The largest force in Thomson's atom of gold is at its surface, $\qty{1.44e-6}{N}$, so the nucleus pushes 29 million times harder. And the nucleus must be smaller than $\qty{29.5}{fm}$, or the alpha particle would reach it. A model of the atom with a nucleus $\qty{1}{cm}$ across would have to be about $\qty{230}{m}$ across. Section 6 measures the size of the gold nucleus.

::: figure fig:rth-two-atoms {fig=q1-06-two-atoms width=1 interactive=thomson-vs-rutherford alt="Two panels side by side, each with nine horizontal lines of alpha particles coming in from the left at even heights. In the left panel, labelled Thomson, a large shaded circle fills the middle, and all nine lines cross it and leave on the right almost straight. In the right panel, labelled Rutherford, a small dot sits in the middle of a dashed circle of the same size. The line that heads at the dot turns back towards the left. The two lines next to it are bent away from the dot by about 17 degrees, and the outer lines pass almost straight."}
The same beam of alpha particles on Thomson's atom (left) and on Rutherford's atom (right), a scheme not to scale. In Thomson's atom no particle is turned by more than a small angle. In Rutherford's atom most particles pass far from the nucleus and go straight on. A particle that passes close to it is turned through a large angle.
:::

Rutherford's model gave more than a picture. It gave a formula for the share of alpha particles turned through each angle, @eq:rth-rutherford of Section 4. With it he read the old data again. The share depends on the square of the charge of the nucleus. From the one particle in 8000 back from platinum, he found a central charge of about $100e$. From Geiger's counts at small angles, he found 97 and 114 units for gold. So the charge of the nucleus is about half the atomic weight in units of $e$. Moseley's X-ray lines (@sec:xry-moseley) later set it equal to the atomic number $Z$, 79 for gold.

He also read the table of @xp:rth-gm1909. In a thick plate, an alpha particle sees nuclei only down to the depth from which it can still come back. Bragg had found that each atom slows an alpha particle in proportion to $\sqrt{A}$, so the number of atoms within this depth falls as $1/\sqrt{A}$. The chance of a large turn at one atom grows as the square of its charge. With the charge in proportion to $A$, it grows as $A^2$. The count should then grow as $A^2/\sqrt{A} = A^{3/2}$. The counts of the table divided by $A^{3/2}$ give values from 208 to 283 in units of $10^{-4}$ counts per minute. Their mean is 244, with the standard deviation 22, @fig:rth-gm1909-counts. Rutherford called the agreement "reasonably good", given how hard the experiments were.

::: figure fig:rth-gm1909-counts {fig=q1-06-gm1909-counts width=1 alt="A plot of the counts per minute, from 0 to 80, against the atomic weight A, from 0 to 220. Eight dots, labelled Al, Fe, Cu, Ag, Sn, Pt, Au and Pb, rise from 3.4 at A equal to 27 to about 62 to 67 at A near 200. A curve that rises ever more steeply, labelled proportional to A to the power three halves, passes from the origin close to all the dots."}
The counts of alpha particles reflected by thick plates of eight metals, from the table of Geiger and Marsden (1909) [@geiger1909]. The curve is $0.0244\,A^{3/2}$ counts per minute, with the mean of the eight quotients; it is the law that Rutherford derived in 1911 [@rutherford1911].
:::

::: check chk:rth-large-angles
1. Why did Geiger and Marsden put a plate of lead between the source and the screen?
2. By the law $A^{3/2}$, what ratio of counts do you expect from gold and aluminium? Compare it with the table of @xp:rth-gm1909.
3. Thomson's atom and Rutherford's atom of gold have the same charge. Why does the nucleus push an alpha particle 29 million times harder at its closest point?
:::
