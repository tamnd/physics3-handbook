---
title: Misconceptions
---

You can compute a divergence and a curl without a mistake and still hold one of the six wrong ideas below. Each comes with the evidence against it.

::: misconception mis:dvc-curved-curl (A field with curved lines has a curl)
The lines of the vortex of @eq:dvc-vortex are circles, and its curl is zero at every point off the axis. A paddle wheel that the vortex carries round keeps its direction all the way (@fig:dvc-paddles b). The bend of the lines turns the wheel one way. The speed falls outward, and this turns the wheel back. In the vortex the two cancel (@fig:dvc-misc-two-parts a, @sec:dvc-examples). The magnetic field outside a wire is such a vortex, and it has no curl where no current flows (@ex:dvc-wire).
:::

::: misconception mis:dvc-straight-curl (A field with straight lines has no curl)
The honey of @ex:dvc-shear flows along straight lines, and its curl is \qty{-2.5}{s^{-1}} everywhere: a bead in it turns once in \qty{5.03}{s}. The current of the river of @ex:dvc-river runs straight too, and a wheel near its bank turns once in \qty{41.9}{s}. A wheel feels the difference of the speed across it, not the shape of the lines (@sec:dvc-turning, @fig:dvc-misc-two-parts c).
:::

::: misconception mis:dvc-weaker-div (A field that gets weaker has a negative divergence)
The divergence adds the change of each component along its own axis. A field can weaken along its arrows and spread to the sides, and the two changes can cancel. The sheet of water of @eq:dvc-sheet-source slows as $1/r$ away from the jet, and its divergence is zero (@fig:dvc-point-source b). On the axis of a magnet the field falls from \qty{0.80}{mT} at \qty{5.0}{cm} to \qty{0.10}{mT} at \qty{10}{cm}, and the term \qty{-0.048}{T/m} along the axis is cancelled by two terms of \qty{0.024}{T/m} across it (@ex:dvc-dipole). In @lab:dvc-magnet-map the field weakens along $x$ at \qty{15.6}{\mu T/cm}. The divergence is \qty{-2.0(14)}{\mu T/cm}, and the errors of the grid and of the readings explain it.
:::

::: misconception mis:dvc-zero-field (The divergence is zero where the field is zero)
The divergence depends on how the field changes round a point, not on its value at the point (@sec:dvc-sources). At the centre of the puff of gas of @ex:dvc-cloud the velocity $c\,\mathbf{r}$ is zero, and the divergence is $3c = \qty{1.5}{s^{-1}}$, the same as everywhere else in the puff. The reverse fails too: a uniform flow can be fast everywhere, and it has no divergence anywhere. The curl is no different. On the axis of a rigid rotation nothing moves, and the curl there is the same as everywhere else (@ex:dvc-rigid).
:::

::: misconception mis:dvc-turning-lines (The curl is the turning of the field lines)
The curl has two parts, and the bend of the lines is only one of them. At a point of a flow in a plane where the speed $v$ is not zero, take $x$ along the flow and $y$ across it, to the left. Let the line bend to the left with the radius $R$. Over the length $\mathrm{d}x$, the direction of the flow turns by $\mathrm{d}x/R$, so $v_y$ grows from zero as $v\,x/R$ and $\partial v_y/\partial x = v/R$. Across the line, $\partial v_x/\partial y$ is the change of the speed with the distance $n$ to the left. By @eq:dvc-curl-z,
$$ (\nabla \times \mathbf{v})_z = \frac{v}{R} - \frac{\partial v}{\partial n} , $$ {#eq:dvc-two-parts}
with $R$ negative for a line that bends to the right. In the vortex the two parts cancel, in a rigid rotation they add to $2\Omega$, and in a shear only the second is left (@sec:dvc-examples, @fig:dvc-misc-two-parts). So a flow with curved lines has no curl only if its speed grows toward the inside of the bend, at the rate $v/R$.
:::

::: figure fig:dvc-misc-two-parts {fig=f3-06-misc-two-parts width=1}
Three flows with three of their lines each, arrows as long as the speed and a paddle wheel on the middle line. (a) The vortex of @eq:dvc-vortex: $v/R$ and $-\partial v/\partial n$ cancel, and the wheel stays still. (b) A rigid rotation: the two parts are equal and add, and the wheel turns counterclockwise. (c) A shear along straight lines: only $-\partial v/\partial n$ is left, and the wheel turns clockwise.
:::

::: misconception mis:dvc-north-source (A magnet has a source at its north pole)
The lines of $\mathbf{B}$ leave the north end of a magnet, but they do not start there. They come through the magnet from its south end (@fig:dvc-dipole a). Put a small box round the north end. As many lines go in through its faces inside the magnet as come out through its faces outside (@fig:dvc-dipole b), and $\nabla \cdot \mathbf{B} = 0$ everywhere, inside the magnet too (@eq:dvc-div-b). Outside the magnet, @lab:dvc-magnet-map finds no divergence on its grid beyond the errors. The north pole is where the lines leave the magnet, not where they begin.
:::
