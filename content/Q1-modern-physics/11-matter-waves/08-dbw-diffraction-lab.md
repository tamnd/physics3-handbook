---
title: "Lab: a hair and a mesh in laser light"
---

Davisson and Germer knew the spacing of the rows of nickel and found the wavelength of their electrons. An electron microscope turns this around: a known wavelength measures an unknown size. In this lab a laser pointer of known wavelength measures the width of a hair and the pitch of a tea strainer. The hair plays the part of a slit, and the mesh plays the part of a crystal face. The wave is light, not electrons, but the geometry is the same as in Sections 2 and 3.

## A hair and a slit

A slit of width $w$ in a wide beam of wavelength $\lambda$ sends no light in the directions where
$$
w\sin\theta_n = n\lambda, \qquad n = \pm 1, \pm 2, \dots
$$ {#eq:dbw-slit-zeros}
For $n = 1$ this is @eq:itf-gap-zero. A hair is the opposite of a slit: a strip of the same width that blocks the light where the slit lets it through. By Babinet's principle the two give the same pattern away from the direct beam (@sec:ftr-diffraction). Three conditions make the hair stand in for a slit on a wall at the distance $L$.

1. The beam must be much wider than the hair. The light that misses the hair then forms only a narrow bright spot in the middle. A pointer beam $\qty{1.5}{mm}$ wide is 20 times the width of a hair of $\qty{74}{\micro m}$.
2. The wall must lie in the far field, $L \gg w^2/\lambda$. For that hair in red light of $\qty{650}{nm}$, $w^2/\lambda = \qty{8.4}{mm}$, and the wall is $\qty{2}{m}$ away.
3. The angles must be small, so that $\sin\theta \approx \tan\theta \approx \theta$.

Then the dark places on the wall lie at the distances
$$
y_n = \frac{n\lambda L}{w}
$$ {#eq:dbw-hair-minima}
from the middle, evenly spaced by $\lambda L/w$. Human hairs are 50 to $\qty{100}{\micro m}$ wide. A hair of $\qty{74}{\micro m}$ at $L = \qty{2.00}{m}$ gives dark places $\qty{17.6}{mm}$ apart in red light. Five orders on each side span $\qty{18}{cm}$, which fits on a sheet of A4 laid sideways. The fifth order lies at $\theta = \qty{0.044}{rad}$, where $\tan\theta$ and $\sin\theta$ differ by 0.1 percent.

A tea strainer is woven from two sets of wires at right angles. It is a crossed grating, like the face of the nickel crystal of Davisson and Germer. Wires with the pitch $g$ send light where $g\sin\theta = n\lambda$ (@eq:dbw-grating), and the other set does the same at right angles. For small angles the spots form a square grid on the wall, with the spacing
$$
b = \frac{\lambda L}{g}.
$$ {#eq:dbw-mesh-spots}
A mesh of $g = \qty{0.40}{mm}$ at $\qty{2.00}{m}$ gives $b = \qty{3.25}{mm}$. A pointer beam spreads by about a milliradian, so its spot on the wall is about $\qty{2}{mm}$ wide at half height. The spots stand apart with little room between them. A coarser mesh would make them run together.

## The lab

::: lab lab:dbw-hair-mesh (A hair and a mesh in laser light) {kind=home kit=optics}
*Goal.* Measure the width of a hair from the dark places of its pattern. Measure the pitch of a tea strainer from its grid of spots.

*Kit.* A red laser pointer, class 2, below $\qty{1}{mW}$, with its wavelength on the label, here $(650 \pm 10)\ \mathrm{nm}$. A hair and a card with a hole about $\qty{10}{mm}$ across. Adhesive tape, a rubber band and a pile of books. A sheet of white paper on a wall, a ruler of $\qty{30}{cm}$ with millimetres, a tape measure and a sharp pencil. A tea strainer with a fine mesh and a magnifying glass. A room you can darken.

*Set-up.* Tape the hair across the hole of the card, pulled straight. Stand the card upright and lay the pointer on the books, so that its beam hits the hair, @fig:dbw-lab-setup. A rubber band holds the button down. Measure $\qty{2.00}{m}$ from the hair to the paper with the tape measure.

::: figure fig:dbw-lab-setup {fig=q1-11-lab-setup width=1 alt="Two panels. Panel a is a side view, not to scale. At the left a laser pointer lies on a pile of books. Its beam goes to the right through a card standing upright, labelled hair on card. The beam spreads into a fan that reaches a sheet of paper on a wall at the right. A dimension line from the card to the wall is marked L equals 2.00 m. Panel b shows the card seen along the beam, a rectangle with a round hole. A thin line, the hair, crosses the hole and is held by two strips of tape. A small spot of the beam sits on the hair in the middle."}
The set-up of the lab, not to scale. (a) Side view: the beam passes the hair and spreads into a pattern on the wall at $L = \qty{2.00}{m}$. (b) The card seen along the beam: the hair is taped across the hole, and the spot of the beam sits on it.
:::

*Steps.*

1. Darken the room and switch the pointer on. Move the card until the beam spreads into a row of spots at right angles to the hair.
2. Tape the ruler to the paper along the row of spots.
3. Mark the middle of each dark place with the pencil, five on each side of the bright middle.
4. Read the marks on the ruler. Call the two readings of the order $n$ LEFT and RIGHT.
5. Put the strainer in place of the card, with the beam through the flat bottom of the mesh. Along one row of spots, measure the distance between the spots of order $-3$ and $3$.
6. Turn the strainer slowly about the beam and watch the grid of spots.
7. Switch the pointer off. Lay the ruler on the mesh and count the wires in $\qty{20}{mm}$ under the magnifying glass.

*Analysis.* By @eq:dbw-hair-minima the two dark places of the order $n$ are $D_n = \text{RIGHT} - \text{LEFT} = 2n\lambda L/w$ apart. The difference needs no reading of the middle, which the bright spot hides. A shift of the ruler cancels too. So $D_n$ is proportional to $n$. Fit a straight line through zero (math3:P2, Chapter 10); its slope is $S = 2\lambda L/w$, so $w = 2\lambda L/S$. For the mesh, the distance between the spots of order $-3$ and $3$ is $6b$. Then $g = \lambda L/b$ by @eq:dbw-mesh-spots.

*A sample record.* The readings in @tbl:dbw-hair-record are simulated, not measured. The model has $w = \qty{74}{\micro m}$, $\lambda = \qty{650}{nm}$ and $L = \qty{2.000}{m}$, so the dark places are $\qty{17.568}{mm}$ apart. The middle of the pattern lies at $\qty{203.6}{mm}$ on the ruler. Each mark has a random error of $\qty{0.7}{mm}$ and is read to $\qty{1}{mm}$. Take your own readings and use your own numbers.

| $n$ | LEFT (mm) | RIGHT (mm) | $D$ (mm) |
| --- | --- | --- | --- |
| 1 | 185 | 220 | 35 |
| 2 | 168 | 240 | 72 |
| 3 | 151 | 256 | 105 |
| 4 | 132 | 275 | 143 |
| 5 | 116 | 291 | 175 |

: A simulated record of the hair: the readings of the two dark places of the order $n$ and their distance $D$. The readings come from a model, not from a real kit. {#tbl:dbw-hair-record}

The simulated mesh gives $\qty{20}{mm}$ between the spots of order $-3$ and $3$, and 50 wires in $\qty{20}{mm}$.

*Results.* The line through zero has the slope $S = \qty{35.29}{mm}$, @fig:dbw-lab-record. The scatter of the points gives it a standard error of $\qty{0.19}{mm}$. So
$$
w = \frac{2\lambda L}{S} = \frac{2 \times \qty{650e-9}{m} \times \qty{2.000}{m}}{\qty{35.29e-3}{m}} = \qty{73.7}{\micro m}.
$$
The error has three parts: 1.5 percent from $\lambda$, 0.5 percent from $L$, read to $\qty{1}{cm}$, and 0.55 percent from $S$. They come from three separate measurements, so they are independent and add in quadrature to 1.7 percent. The hair is $w = (73.7 \pm 1.3)\ \mathrm{\mu m}$ wide; the model had $\qty{74}{\micro m}$.

::: figure fig:dbw-lab-record {fig=q1-11-lab-record width=1 alt="Two panels. Panel a: the intensity on the wall, from 0 to 1, against the position in mm from minus 100 to 100. A tall central peak falls to zero at plus and minus 18 mm. Smaller side peaks lie between zeros spaced evenly by about 18 mm. Small marks sit over the first five zeros on each side, numbered 1 to 5 on the right. Panel b: the distance D between the two minima of one order, in mm from 0 to 200, against the order n from 0 to 5. Five dots lie close to a straight line through the origin with slope 35.3 mm."}
A simulated record of the hair, not from a real kit. The model has $w = \qty{74}{\micro m}$ and a random error of $\qty{0.7}{mm}$ on each mark. (a) The pattern of a slit of the same width, with the first five dark places on each side. The hair has the same dark places, plus the narrow spot of the beam in the middle. (b) The distance between the two dark places of the order $n$, with the line through zero of slope $\qty{35.3}{mm}$.
:::

For the mesh, $b = \qty{20}{mm}/6 = \qty{3.33}{mm}$ and $g = \lambda L/b = \qty{0.390}{mm}$. A reading error of $\qty{1}{mm}$ in $\qty{20}{mm}$ is 5 percent, so $g = (0.39 \pm 0.02)\ \mathrm{mm}$. The count of the wires gives $\qty{20}{mm}/50 = \qty{0.400}{mm}$, inside that error. When you turn the strainer, the grid of spots turns with it, @fig:dbw-lab-mesh (a). Twelve meshes turned by $7.5^\circ$ each would put their spots on circles, @fig:dbw-lab-mesh (b). A foil holds many small crystals at all angles, so its spots merge into Thomson's rings (@sec:dbw-thomson).

::: figure fig:dbw-lab-mesh {fig=q1-11-lab-mesh width=1 alt="Two square panels with axes in mm from minus 10 to 10. Panel a: a square grid of dots 3.25 mm apart, with the largest dot at the centre and smaller dots further out. Panel b: the same grid repeated at twelve angles about the centre. The dots line up on circles, and thin grey circles of radius 3.25, 4.60, 6.50 and 7.27 mm are drawn through them."}
The simulated pattern of a square mesh of pitch $\qty{0.40}{mm}$ on a wall at $\qty{2.000}{m}$, from a model, not from a real kit. The area of each dot shows the brightness of the spot. (a) One mesh: a square grid of spots $\qty{3.25}{mm}$ apart, @eq:dbw-mesh-spots. (b) Twelve copies of the grid, turned by $7.5^\circ$ each: the spots lie on circles, the start of the rings of a powder.
:::

*Doubts.* The wavelength on the label gives the largest error. Red pointers range from 630 to $\qty{670}{nm}$, and the CD of @lab:xry-cd-grating measures yours. The middle of a dark place is hard to mark to better than a millimetre. A hair is not round, so its width depends on how it lies, and it changes along the hair. The beam measures the mean width over its spot of $\qty{1.5}{mm}$. The mesh of a strainer is curved, and its wires are not evenly spaced. The spots of order 3 are faint, below 1 percent of the middle spot.

*Your record.* Make the same table and plot with your own readings. Then measure a hair of another person and a thin thread. Which of the three is widest? Put the strainer back, set a phone camera to a long exposure, and turn the strainer during the exposure. Look for rings in the photo.

::: safety
Never look into the beam, and never point it at a person or an animal. The metal of the strainer and of a ruler can reflect the beam. Keep your eyes above the height of the beam and look only at the wall. Use a pointer of class 2, below $\qty{1}{mW}$; some pointers sold online are stronger than their label says. Take the rubber band off and switch the pointer off between readings.
:::
:::

::: check chk:dbw-hair-mesh
1. A thicker hair is put in the beam. Do the dark places move closer together or further apart?
2. Why does the analysis use the distance between the two dark places of one order, not their distance from the middle?
3. Why must the beam be much wider than the hair?
:::
