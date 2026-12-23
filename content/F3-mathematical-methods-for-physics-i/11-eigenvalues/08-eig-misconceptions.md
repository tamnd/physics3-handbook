---
title: Misconceptions
---

The tower, the carts and the carbon dioxide molecule of this chapter are enough to test all six of these ideas. Try them on each idea before you read the text below it.

::: misconception mis:eig-real (Every matrix has real eigenvalues)
The eigenvalues are the roots of the characteristic polynomial, and a real polynomial can have complex roots. A turn by $30^\circ$ has the eigenvalues $\mathrm{e}^{\pm i\pi/6}$ by @eq:eig-rotation: no real direction stays on its line. Symmetric matrices are safe, because their eigenvalues are always real (@sec:eig-symmetric). The matrices $\mathsf{K}$ and $\mathsf{M}$ of springs and masses are symmetric, so their $\omega^2$ are real, and positive when every motion stretches a spring.
:::

::: misconception mis:eig-length (An eigenvector has a fixed length)
If $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, then $\mathsf{A}(c\mathbf{v}) = \lambda(c\mathbf{v})$ for any number $c$ other than zero. An eigenvector fixes a line, not a length or even a sign. In @ex:eig-tower of @sec:eig-tower the shapes are scaled so that the largest entry is 1. A program scales them to length 1, and gives $(0.328, 0.591, 0.737)$ for the first mode, the same shape. In the tower the length is the size of the swing, and the start sets it.
:::

::: misconception mis:eig-one-frequency (A system has one natural frequency)
A single mass on a spring has one. A system of $n$ masses that move along one line has $n$ modes, and in general $n$ different frequencies. The tower of three floors has three, 4.42, 12.37 and \qty{17.82}{Hz} in @lab:eig-tower, and you see all three peaks in the spectrum of its top floor (@fig:eig-lab-spectrum). A bridge or a building has a great many, and an engineer checks the lowest few against the shaking by the wind and the ground.
:::

::: misconception mis:eig-start (The modes of a system depend on how you start it)
The frequencies and the shapes of the modes are those of $\mathsf{K}$ and $\mathsf{M}$, and a start cannot change them. The start sets only how much of each mode is present, as for start C of the carts in @eq:eig-start-c. In @lab:eig-tower three taps on three floors give peaks at the same three frequencies, within \qty{0.06}{Hz}, with different heights (@fig:eig-misc-starts). Compare a tap on floor 3 with a tap on floor 1. It puts 2.2 times as much of mode 1 into the swing of the top floor, and half as much of mode 3.
:::

::: figure fig:eig-misc-starts {fig=f3-11-misc-starts width=0.8}
Simulated readings of @lab:eig-tower: the spectrum of the top floor after a tap on floor 1, on floor 2 and on floor 3, on a log scale. The three peaks stand at the same frequencies, 4.42, 12.37 and \qty{17.82}{Hz} (dashed lines), in all three; only their heights change with the floor that is tapped.
:::

::: misconception mis:eig-one-part (A mode is a motion of one part only)
In a mode the whole system moves at one frequency, its parts in step or in opposite step. A part is at rest only where the shape has a zero, like the carbon atom in the symmetric stretch of CO$_2$. The lowest mode of the tower of @sec:eig-tower has the shape $(0.445, 0.802, 1)$. The top floor swings most, but floor 1 moves too, almost half as far. Mode 3 has $(0.802, -1, 0.445)$: the middle floor swings most, against the other two. A start that moves one floor only, with the others at their places, is a mix of all three modes.
:::

::: misconception mis:eig-zero (A zero eigenvalue means a mistake)
A zero eigenvalue of $\mathsf{K}$ means a motion that stretches no spring. For a molecule in free space this is right: the shift $(1, 1, 1)$ of CO$_2$ moves the whole molecule, and nothing pulls it back (@sec:eig-molecules). A zero mode is a free motion, a slide or a turn of the whole. It is a mistake only when the system is held. The tower is clamped at its base, so a zero eigenvalue there would mean that a storey was left out of $\mathsf{K}$.
:::
