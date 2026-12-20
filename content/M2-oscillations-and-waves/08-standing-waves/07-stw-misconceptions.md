---
title: Misconceptions
---

Each block below states a common [wrong idea]{.idx key="misconceptions!about standing waves"}, says why it seems right, and gives the physics that replaces it.

::: misconception mis:stw-no-energy (A standing wave does not move, so it holds no energy)
*The idea.* A travelling wave carries energy along the string, but a standing wave stays in its place. Its shape does not run anywhere, so it has no energy, or none that can do anything.

*Why it seems right.* No crest moves along the string, and no energy flows past any point on the mean. The word "standing" also suggests that nothing happens.

*The physics.* Every point between two nodes moves, and a moving string has kinetic energy and a bent string has potential energy. @der:stw-energy-loop of @sec:stw-energy shows that each quarter wavelength holds the constant energy $\mu\omega^2A^2\lambda/4$. The energy does move, but only to and fro: from the antinodes to the nodes and back, twice in each period, as @fig:stw-standing-energy shows. What is zero is the mean flow of energy past a point. The energy of a mode of a string is @eq:stw-mode-energy. A guitar string holds a few millijoules after a pluck, and the body turns it into sound (@ex:stw-pluck-energy).
:::

::: misconception mis:stw-nodes-held (The nodes of a string are points that something holds still)
*The idea.* A node does not move because it is held, as the two ends of the string are held. Something at the node pins the string down.

*Why it seems right.* The ends of a string are nodes, and they are held. A node in the middle looks the same as an end, and the string around it swings as if it hung from it.

*The physics.* Nothing holds a node in the middle. The two travelling waves of @eq:stw-standing cancel there at every time, so the string does not move there. The pull of the string on the two sides of a node has the same size and opposite directions, so the net force on the string at the node is zero. A node belongs to one mode only. A plucked string moves in many modes at once, and no point between the ends stays still, as @fig:stw-pluck-motion shows. A finger can make a node, as for a natural harmonic in @sec:stw-frets. It then stops every mode that would move at the finger, as @fig:stw-natural shows.
:::

::: misconception mis:stw-tube-same-note (A closed tube and an open tube of the same length give the same note)
*The idea.* The note of a tube depends on its length. Two tubes of the same length give the same note, whether the end is open or closed.

*Why it seems right.* For a string the length does set the note, and both ends of a string are alike. A tube looks the same whether or not its end is closed.

*The physics.* The end sets the kind of node. An open end is an antinode of the displacement, and a closed end is a node of it. So the open tube holds half wavelengths, by @eq:stw-open-tube, and the closed tube holds odd quarter wavelengths, by @eq:stw-closed-tube. The closed tube is an octave lower and has only the odd harmonics. @fig:stw-flute-clarinet compares a flute and a [clarinet]{.idx} of the same length. In @lab:stw-string-tube the water closes the tube. The first loud length is a quarter wavelength less the end correction, not a half wavelength.
:::

::: misconception mis:stw-body-harmonics (The harmonics of a guitar string are made by the body of the guitar)
*The idea.* A string gives one pure frequency. The wooden body of the guitar resonates at other frequencies, and these are the harmonics that we hear.

*Why it seems right.* A bare string is quiet, and most of the sound comes from the body. Two guitars with the same strings sound different, so the body seems to make the tone.

*The physics.* The harmonics are modes of the string itself. A string with fixed ends has the frequencies $f_n = nf_1$ of @eq:stw-string-frequencies, and a pluck starts many of them, with the amplitudes of @eq:stw-pluck-coefficients. The pickup of an electric guitar senses only the string, and it still gives the harmonics. The cord of @lab:stw-string-tube has no body at all, and it swings in six modes at $f_n = nf_1$. The body radiates the modes of the string. It radiates some better than others, so it changes the shares of the harmonics, but it does not make them.
:::

::: misconception mis:stw-gibbs-vanishes (Enough terms of a Fourier series remove the overshoot at a jump)
*The idea.* A Fourier series converges, so with enough terms its [partial sum]{.idx key="Fourier series!partial sum"} matches the shape everywhere. The overshoot near a jump is an error that more terms make as small as you like.

*Why it seems right.* Away from the jump the partial sums do settle on the shape, and the error at each fixed point does go to zero. More terms usually mean a better sum.

*The physics.* Near a jump the partial sum overshoots by about 9 percent of the jump, for any number of terms. As @fig:stw-gibbs-zoom shows, more terms make the overshoot narrower and move it closer to the jump, but not lower. This is the Gibbs phenomenon of @sec:stw-gibbs. The series still converges at each point, because the peak moves past every fixed point. The [mean square error]{.idx key="error!mean square"} also goes to zero, because the overshoot gets narrow. A shape with no jump, such as a pluck, has no overshoot (@sec:stw-convergence).
:::
