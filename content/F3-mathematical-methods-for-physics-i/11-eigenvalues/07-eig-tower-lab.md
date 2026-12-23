---
title: "Lab: the modes of a tower"
---

Now build the tower. @sec:eig-tower predicts its three mode frequencies, in the ratio $1 : 2.80 : 4.05$ when the floors are equal. All you need is rulers, plasticine and a phone. First you pull on the tower at rest, measure the stiffness of each storey, and compute the eigenvalues. Then you tap the tower, film it, and read the three frequencies from the spectrum of the motion. @fig:eig-lab-setup shows the set-up.

::: figure fig:eig-lab-setup {fig=f3-11-lab-setup width=1}
(a) The tower from the front. A heavy book lies flat, and two thin plastic rulers stand upright against its two opposite edges as the columns, \qty{20}{cm} apart, with their broad faces towards the sway. Three rulers on edge between them, \qty{9}{cm} apart, are the floors, each with a lump of plasticine. A thread from the top floor runs over a pencil to a bag of known mass; a sheet of mm paper behind the tower gives the shifts $x_1$, $x_2$ and $x_3$ in a photo. (b) The same from above. The columns sway in the plane of the floors, and the phone films the tower from the front at 240 frames per second, after a tap on one floor; a program follows a mark on each floor from frame to frame.
:::

::: lab lab:eig-tower (The three modes of a tower of rulers) {kind=home kit=phone}
*Goal.* Measure the stiffness of each storey and the mass of each floor of a tower of three floors, and compute its three mode frequencies. Then measure the three frequencies on video, and decide whether they agree.

*Kit.* Five plastic rulers of \qty{30}{cm}: two thin, flexible ones, about \qty{1.5}{mm} thick, for the columns, and three stiff ones for the floors. About \qty{600}{g} of plasticine, a heavy book about \qty{3}{cm} thick and \qty{20}{cm} wide, strong tape, rubber bands, a thread, a pencil, a plastic bag, a sheet of mm paper and the kitchen scale. A phone that films in slow motion at 240 frames per second, on a stand, and the free program Tracker on a computer.

*Steps.*

1. Lay the book flat on a table. Stand a thin ruler upright against each of two opposite edges, the spine and the front edge. Turn the broad faces of both rulers towards the side the tower will sway to, so that they bend in that one plane only. Fix \qty{3}{cm} of the foot of each to the book with strong tape, and put rubber bands round the book and both feet.
2. Tape the three floor rulers across the columns at the heights 9, 18 and \qty{27}{cm} above the top of the book. Each floor stands on edge in the plane of the sway. Weigh three lumps of plasticine of \qty{190}{g}, and press one onto the middle of each floor. Weigh each floor with its plasticine before you tape it on, or weigh a spare ruler and add.
3. Tape the mm paper upright behind the tower, and draw a thin mark on the end of each floor.
4. Tape the pencil to a stack of books, level with the top floor. Tie the thread to the middle of the top floor, lead it sideways over the pencil, and hang the bag from it. Put water in the bag to 100, 200, 300, 400 and \qty{500}{g} on the scale. For each load, take a photo square to the paper from about \qty{1}{m}, and read the shift of each mark from the photo to \qty{0.1}{mm}. Check that each mark comes back to its place without the load.
5. Take the thread off. Start the slow-motion video, tap floor 1 sideways with a fingertip, and film for at least \qty{4}{s}. Do the same with a tap on floor 2 and on floor 3.
6. In Tracker, set the frame rate to 240 frames per second, because a slow-motion file often plays at 30. Follow the mark on each floor, and export the three positions against time.
7. Slide the book to and fro on the table by hand, faster and faster. The tower swings hard near three rates, once for each mode; watch the shape at each.

A floor moves the floors next to it only through the columns, so the tower has the matrix $\mathsf{K}$ of @eq:eig-tower with one $k$ for each storey. Keep the shifts below about \qty{2}{cm}, a twentieth of the height of a storey, so that the columns stay linear.

::: safety
A loaded tower can tip or tear loose from the book. Build it on a clear table, away from the edge where people walk, and keep faces and glass out of its way. Do not bend a ruler more than a few centimetres; a plastic ruler that breaks leaves sharp edges. Tap the floors with a fingertip, not a tool.
:::
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They come from a tower with the storeys 812, 790 and \qty{805}{N/m}, the floors 201, 199 and \qty{202}{g}, and columns of \qty{0.4}{g/cm}, so \qty{7.2}{g} a storey. Each photo reading has a random error of \qty{0.15}{mm}, and each video position \qty{0.05}{mm}. The program of @fig:eig-lab-spectrum makes them with a fixed seed; use your own numbers.

*The stiffness.* The pull $F$ on the top floor passes down through each storey, so storey $i$ shifts by $d_i = F/k_i$: $d_1 = x_1$, $d_2 = x_2 - x_1$ and $d_3 = x_3 - x_2$. The photos give the floor shifts, in mm:

| Load (g) | $F$ (N) | $x_1$ | $x_2$ | $x_3$ |
| --- | --- | --- | --- | --- |
| 100 | 0.981 | 1.2 | 2.2 | 3.8 |
| 200 | 1.962 | 2.8 | 4.9 | 7.0 |
| 300 | 2.943 | 3.6 | 7.4 | 11.2 |
| 400 | 3.924 | 4.9 | 9.9 | 14.9 |
| 500 | 4.905 | 6.1 | 12.2 | 18.2 |

For each storey, fit a line $d = F/k$ through the origin by least squares (@fig:eig-lab-static). The slope is $\sum F d / \sum F^2$, and its error comes from the scatter of the five points about the line. This gives $k_1 = \qty{797(16)}{N/m}$, $k_2 = \qty{804(20)}{N/m}$ and $k_3 = \qty{803(24)}{N/m}$. The three agree within their errors, as they should for storeys built the same way.

::: figure fig:eig-lab-static {fig=f3-11-lab-static width=0.7}
Simulated readings of @lab:eig-tower: the shift $d_i$ of each storey against the pull $F$ on the top floor, with the lines through the origin fitted by least squares. Their slopes give $k_1 = \qty{797(16)}{N/m}$, $k_2 = \qty{804(20)}{N/m}$ and $k_3 = \qty{803(24)}{N/m}$.
:::

*The model.* The floors weigh 201, 199 and \qty{202}{g}. Put the masses into $\mathsf{M}$ and the three $k$ into $\mathsf{K}$, as in @eq:eig-tower but with $k_1 + k_2$, $k_2 + k_3$ and $k_3$ on the diagonal. Then find the eigenvalues of @eq:eig-mass-weighted with `examples/F3/towermodes`. The model frequencies are 4.471, 12.52 and \qty{18.17}{Hz}. Their uncertainties, 0.032, 0.12 and \qty{0.17}{Hz}, come from solving again 2000 times with each $k$ and each mass drawn within its error. A stiffness error of \qty{2}{\%} gives a frequency error of about \qty{1}{\%}, because $f$ goes as $\sqrt{k}$.

*The frequencies.* Each video gives three positions against time; @fig:eig-lab-spectrum (a) shows the top floor after the tap on floor 1. Its spectrum, by the fast Fourier transform with a Hann window, has three peaks (@fig:eig-lab-spectrum (b)). A record of \qty{4}{s} has bins \qty{0.25}{Hz} apart, which is too coarse. So pad the record with zeros to 16 times its length. Then put a parabola through the three highest points of the log of each peak. This places the peak within a small part of a bin. Read each mode on the floor where its peak is highest. The three taps give, in hertz:

| Tap on | $f_1$ | $f_2$ | $f_3$ |
| --- | --- | --- | --- |
| floor 1 | 4.424 | 12.376 | 17.840 |
| floor 2 | 4.421 | 12.367 | 17.809 |
| floor 3 | 4.422 | 12.381 | 17.822 |
| mean | 4.422 | 12.374 | 17.824 |

The errors of the means, the standard deviations over $\sqrt{3}$, are 0.001, 0.004 and \qty{0.009}{Hz}, far below those of the model.

::: figure fig:eig-lab-spectrum {fig=f3-11-lab-spectrum width=1}
Simulated readings of @lab:eig-tower. (a) The shift of the top floor in the first \qty{2}{s} after a tap on floor 1: a slow sway of about \qty{4.4}{Hz} with faster wiggles on it. (b) Its spectrum, on a log scale, with the three peaks at 4.42, 12.38 and \qty{17.82}{Hz}. (c) The measured means less the model frequencies, as a percentage of the model, with the error bars of the model: the model from the static pull (open circles) and the model with the mass of the columns (dots).
:::

*The comparison.* The measured frequencies are lower than the model by 0.049, 0.150 and \qty{0.347}{Hz}, that is by 1.1, 1.2 and \qty{1.9}{\%}, or by 1.5, 1.3 and 2.1 uncertainties. One such gap could be chance, but all three are low: the model leaves something out. The ratios are closer. The measured $f_2/f_1 = 2.798$ and $f_3/f_1 = 4.031$ lie 0.1 and 1.4 uncertainties from the 2.801(20) and 4.065(25) of the model. That is a hint. An error common to all the floors, such as a mass too small by the same factor on each, cancels in a ratio.

*The mass of the columns.* The model puts all the mass in the floors, but the columns weigh \qty{7.2}{g} a storey. Put half of each storey on the floor above it and half on the floor below: 7.2, 7.2 and \qty{3.6}{g} more on floors 1, 2 and 3. The model frequencies fall to 4.413, 12.343 and \qty{17.869}{Hz}, and the gaps become $+0.20$, $+0.26$ and \qty{-0.25}{\%}, each a quarter of an uncertainty (@fig:eig-lab-spectrum (c)). In this simulation the true tower has its column mass in these lumps, so the agreement is built in. A real column spreads its mass along its length, and the lumps are only a first model of it.

*Check.* By @sec:eig-checks the sum of the eigenvalues $\omega^2$ is the trace of $\mathsf{M}^{-1}\mathsf{K}$, $(k_1 + k_2)/m_1 + (k_2 + k_3)/m_2 + k_3/m_3$. The measured $\omega = 2\pi f$ give $\sum \omega^2 = \qty{19359}{s^{-2}}$. The trace is \qty{20016}{s^{-2}} with the floors only, \qty{3.4}{\%} more, and \qty{19389}{s^{-2}} with the columns, \qty{0.2}{\%} more. The trace tests the model without solving the cubic.

*The result.* The three modes of the tower are at 4.422(1), 12.374(4) and \qty{17.824(9)}{Hz}. The model with the stiffness from the static pull and the masses of the floors and columns gives 4.413(32), 12.34(12) and \qty{17.87(17)}{Hz}. They agree within a third of an uncertainty.

*What the lab shows.* A static pull and a kitchen scale give you a matrix. In these readings its eigenvalues predict all three frequencies of the moving tower to \qty{0.3}{\%}. This is the second half of the milestone of the volume. You measure a matrix on a tower at rest, and its eigenvalues give the three frequencies that you see on video. The test is limited by the stiffness, not by the video, so more loads or a finer ruler give a sharper test. @exr:eig-lab-predict, @exr:eig-lab-ratios and @exr:eig-lab-shape take the lab further.
