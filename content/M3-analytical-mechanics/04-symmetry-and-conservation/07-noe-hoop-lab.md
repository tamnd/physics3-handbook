---
title: "Lab: a bead on a turning hoop"
---

@sec:noe-energy found that the bead on a turning hoop keeps its energy function $h$ while its energy changes. The places where it can rest follow from the same Lagrangian. Above the rate $\Omega_\mathrm{c} = \sqrt{g/R}$ the bottom stops being a hollow, and the bead moves out to $\cos\theta_\mathrm{b} = g/(R\Omega^2)$, as @sec:lag-turning-hoop found. This lab tests that fork with a coat hanger, a drill and a phone.

::: figure fig:noe-lab-setup {fig=m3-04-lab-setup width=1}
The set-up, not to scale. (a) As the phone sees it: a wire hoop held by its shank in a drill, inside a clear box, with a bead on the wire. (b) From above: the phone films from a distance $D$, level with the centre of the hoop. The bead is in the plane square to the camera only when the hoop faces it.
:::

## What the phone sees

The hoop turns, so the camera sees it face on twice in each turn and edge on twice. The height of the bead does not depend on the turn. Its distance from the axis, seen from the side, swings between $R\sin\theta$ and zero. So read the height, not the distance across, and read it in a frame where the hoop faces the camera.

The frame matters because of perspective. At other moments the bead is nearer to the camera or farther from it than the axis, by up to $R\sin\theta$. A nearer bead looks larger, so its depth below the centre looks larger too. For $\theta = 60^\circ$ on a hoop of \qty{0.12}{m}, the bead sits \qty{0.060}{m} below the centre and up to \qty{0.104}{m} out of the plane of the axis. With the phone at $D = \qty{1.0}{m}$, a frame with the bead at its nearest shows the depth 1.12 times too large, and the angle comes out as $56^\circ$. At its farthest it comes out as $63^\circ$. At \qty{0.60}{m} the errors grow to $53^\circ$ and $65^\circ$.

In a frame where the hoop faces the camera, the bead is in the same plane as the axis and the wire. The hoop is then its own scale: its diameter in the picture is $2R$, in the plane of the motion. The phone must be level with the centre of the hoop. From above or below, the circle looks squashed into an ellipse, and heights shrink.

## The rate and friction

The rate comes from the film too. A flag of tape on the shank passes the camera once a turn. At \qty{12}{rad/s} a turn takes \qty{0.52}{s}, or 15.7 frames at 30 frames a second. Count the frames for ten turns, about 157 frames, and the error of one frame is under 1 percent.

A real bead feels friction, and friction lets it rest away from the hollow. At rest on the turning hoop, gravity and the turning together push it along the wire towards the bottom with $m(g\sin\theta - R\Omega^2\sin\theta\cos\theta)$, which is zero at the hollow. The wire presses on it with $m(g\cos\theta + R\Omega^2\sin^2\theta)$. Friction can hold it against that push up to $\mu$ times the press. With $\mu = 0.1$ and $\Omega = \qty{10}{rad/s}$, the bead can rest anywhere from the bottom to $48^\circ$, though the hollow is at $35^\circ$. At \qty{12}{rad/s} it can rest between $46^\circ$ and $63^\circ$, around the hollow at $55^\circ$, or below $8^\circ$. So tap the box gently after each change of rate. The taps shake the bead loose, and it settles closer to the bottom of the hollow.

::: lab lab:noe-turning-hoop (A bead on a turning hoop) {kind=home kit=extras}
*Goal.* Film a bead on a hoop turned by a drill, read its angle of rest at several rates, and test $\cos\theta_\mathrm{b} = g/(R\Omega^2)$ and the fork at $\Omega_\mathrm{c}$.

*Kit.* A wire coat hanger and pliers. A light plastic bead that slides freely on the wire. A cordless drill with a trigger that sets the speed. A clear plastic storage box. Tape. A phone on a stand, a ruler, and a computer with Tracker or a frame-by-frame player.

*Steps.*

1. Cut the hanger and bend it into a circle of radius about \qty{0.12}{m}, with a straight shank of \qty{5}{cm} at the top along a diameter. Thread the bead on before you close the circle at the shank.
2. Fix the shank in the chuck and clamp the drill pointing down, so that the hoop hangs inside the box with its lower half free. Mark the shank with a flag of tape.
3. Set the phone level with the centre of the hoop, about \qty{1}{m} away, square to the box. Measure the diameter of the hoop with the ruler.
4. Run the drill slowly, about one turn a second, and film for \qty{10}{s}. Then raise the rate in steps, up to about three turns a second. At each rate tap the box, wait, and film.
5. For each rate count the frames of ten turns of the flag, and find $\Omega$. Then pick frames where the hoop faces the camera. Read the depth $z$ of the bead below the centre, and the diameter of the hoop in the same frame, and find $\cos\theta = z/R$.
6. Plot $\cos\theta$ against $1/\Omega^2$. Draw the line of slope $g/R$ through the origin, and mark $\cos\theta = 1$ for the bead at the bottom.

::: safety
Close the box before you start the drill, and keep your fingers out of it while the hoop turns. Wear glasses: a bead or a loose end of wire can fly off. Start slowly.
:::
:::

## What to expect

::: figure fig:noe-fork {fig=m3-04-fork width=1}
The prediction for a hoop of radius \qty{0.12}{m}, computed. (a) The angle of rest against the rate. Below $\Omega_\mathrm{c} = \qty{9.04}{rad/s}$ the bead rests at the bottom; above it the angle rises along $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. The shaded band is where friction with $\mu = 0.1$ can hold it. (b) The same line as $\cos\theta$ against $1/\Omega^2$: a straight line of slope $g/R$ until it meets $\cos\theta = 1$.
:::

The points should follow the curve of @fig:noe-fork. At \qty{10}{rad/s} the angle is $35^\circ$, at \qty{12}{rad/s} it is $55^\circ$, at \qty{15}{rad/s} it is $69^\circ$, and at \qty{20}{rad/s} it is $78^\circ$. On the straight line of panel (b), a line through your points gives $g/R$. With the measured $R$ it gives $g$, and a 2 percent error in $\Omega$ makes a 4 percent error in it.

The fork is the hardest part to see. Near $\Omega_\mathrm{c}$ the hollow is shallow and wide, and the band of friction is widest. The bead leaves the bottom late as the rate rises, and comes back late as it falls. If your points form a smooth bend instead of a sharp corner, friction is the reason, not the theory.

::: check chk:noe-lab
1. Why does the lab read the height of the bead and not its distance from the axis?
2. The phone is \qty{0.60}{m} from the hoop. A frame with the bead at its nearest gives $53^\circ$ for a true $60^\circ$. Will the error be larger or smaller with the phone at \qty{2}{m}?
3. At \qty{8}{rad/s} the bead sits at $15^\circ$. Does this disprove the fork?
:::
