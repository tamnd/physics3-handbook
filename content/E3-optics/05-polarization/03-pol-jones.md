---
title: Jones vectors and matrices
---

Light in a screen, a camera or a microscope passes several polarizers, plates and layers in a row. Following the field angle by angle through such a chain soon gets long. In 1941 R. Clark Jones wrote each state as a pair of complex numbers and each element as a $2 \times 2$ matrix [@jones1941]. A chain of elements is then a product of matrices, as with the ray matrices of @sec:lns-matrices.

## The Jones vector

Write the two parts of @eq:pol-components as the real parts of complex waves:
$$ E_x = \mathrm{Re}\left[E_{0x}\,e^{i(\omega t - kz)}\right] , \qquad E_y = \mathrm{Re}\left[E_{0y}e^{i\delta}\,e^{i(\omega t - kz)}\right] . $$
The factor $e^{i(\omega t - kz)}$ is the same in both parts and says nothing about the state. What is left is the **Jones vector**
$$ \mathbf{J} = \begin{pmatrix} E_{0x} \\ E_{0y}\,e^{i\delta} \end{pmatrix} . $$ {#eq:pol-jones-vector}
Its two entries give the amplitudes and the phase difference, so they fix the state. The irradiance is proportional to $\lvert J_x \rvert^2 + \lvert J_y \rvert^2$. We usually scale $\mathbf{J}$ so that this sum is 1. A common factor $e^{i\varphi}$ in both entries moves the start of the clock and does not change the state.

| State | Jones vector |
| --- | --- |
| linear along $x$ | $(1,\ 0)$ |
| linear along $y$ | $(0,\ 1)$ |
| linear at the angle $\theta$ | $(\cos\theta,\ \sin\theta)$ |
| right circular | $(1,\ i)/\sqrt{2}$ |
| left circular | $(1,\ -i)/\sqrt{2}$ |
| elliptical | $(E_{0x},\ E_{0y}e^{i\delta})$ |

: Jones vectors in the convention of this book, written as rows to save space. Right circular light turns clockwise as the receiver sees it. {#tbl:pol-jones-vectors}

To read a state from its vector, look at the ratio $J_y/J_x = (E_{0y}/E_{0x})e^{i\delta}$. A real ratio means linear light. A ratio of $+i$ or $-i$ means circular light, right or left. Any other ratio means elliptical light, which is right if the ratio has a positive imaginary part.

The two circular states form a pair from which every other state can be made. For example, linear light is a sum of right and left circular light with equal amplitudes:
$$ \begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix} = \frac{e^{-i\theta}}{\sqrt{2}}\,\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ i \end{pmatrix} + \frac{e^{i\theta}}{\sqrt{2}}\,\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -i \end{pmatrix} . $$ {#eq:pol-linear-circular}
The phase between the two circular parts sets the direction of the line.

Many books, Hecht among them, write waves as $e^{i(kz - \omega t)}$ [@hecht2017]. Their Jones vector for the same light is the complex conjugate of ours, so they write right circular light as $(1,\ -i)/\sqrt{2}$. The light and its name do not change, only the sign of $i$. When you take a Jones vector from another book, first check how it writes the wave.

::: example ex:pol-read-jones (Reading a Jones vector)
Light has the Jones vector $\mathbf{J} = (1,\ 1 + i)/\sqrt{3}$. Describe its state.

*Estimate.* The ratio $J_y/J_x = 1 + i$ is not real and not $\pm i$, so the light is elliptical. Its imaginary part is positive, so it is right elliptical.

*Solution.* $1 + i = \sqrt{2}\,e^{i\pi/4}$, so $E_{0y}/E_{0x} = \sqrt{2}$ and $\delta = 45^\circ$. @eq:pol-tilt gives $\tan 2\psi = 2\sqrt{2}\cos 45^\circ/(1 - 2) = -2$. The major axis lies between the $x$ and $y$ axes, so $2\psi = 180^\circ - 63.4^\circ = 116.6^\circ$ and $\psi = 58.3^\circ$.

*Check.* The vector is scaled: $(1 + 2)/3 = 1$. The $y$ part is larger than the $x$ part, so the major axis should lie closer to $y$ than to $x$, and $58.3^\circ$ does.
:::

## The Jones matrix

A polarizer, a plate or a layer of liquid crystal acts on the two parts of the field in a linear way. Each part of the light that leaves is a sum of the two parts that came in, with complex weights. So the element has a **Jones matrix** $\mathsf{M}$ with
$$ \mathbf{J}_\mathrm{out} = \mathsf{M}\,\mathbf{J}_\mathrm{in} . $$ {#eq:pol-jones-matrix}
The irradiance behind the element is $I_\mathrm{out} = I_\mathrm{in}\,\lvert\mathbf{J}_\mathrm{out}\rvert^2/\lvert\mathbf{J}_\mathrm{in}\rvert^2$.

An ideal polarizer with its axis along $x$ keeps $J_x$ and removes $J_y$. With its axis along the unit vector $\mathbf{u} = (\cos\theta,\ \sin\theta)$, it keeps the part of the field along $\mathbf{u}$:
$$ \mathsf{P}(\theta) = \mathbf{u}\,\mathbf{u}^\mathsf{T} = \begin{pmatrix} \cos^2\theta & \cos\theta\sin\theta \\ \cos\theta\sin\theta & \sin^2\theta \end{pmatrix} . $$ {#eq:pol-polarizer-matrix}
For any $\mathbf{J}$, $\mathsf{P}(\theta)\,\mathbf{J} = \mathbf{u}\,(\mathbf{u}\cdot\mathbf{J})$, which is the projection of $\mathbf{J}$ on the axis (@fig:pol-jones-polarizer). For linear light at the angle $\varphi$, $\mathbf{u}\cdot\mathbf{J} = \cos(\theta - \varphi)$, and Malus's law follows. A second, equal polarizer changes nothing, and indeed $\mathsf{P}^2 = \mathsf{P}$.

::: figure fig:pol-jones-polarizer {fig=e3-05-jones-polarizer width=0.7}
A polarizer as a projection. The axis of the polarizer is the unit vector $\mathbf{u}$ at the angle $\theta$. Linear light $\mathbf{J}_\mathrm{in}$ at the angle $\varphi$ leaves as $\mathbf{J}_\mathrm{out} = \mathbf{u}\cos(\theta - \varphi)$, the projection of $\mathbf{J}_\mathrm{in}$ on the axis. The dashed line is at a right angle to the axis.
:::

A rotator turns linear light by the angle $\alpha$ and keeps its irradiance. A solution of sugar does this, and so does the twisted layer of an LCD pixel, to a good approximation. Its matrix is the rotation matrix
$$ \mathsf{R}(\alpha) = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix} . $$ {#eq:pol-rotator}
An element turned by the angle $\theta$ has the matrix $\mathsf{R}(\theta)\,\mathsf{M}\,\mathsf{R}(-\theta)$. Read it from right to left: turn the light back by $\theta$, apply the element in its own axes, and turn the light forward again. For a polarizer, $\mathsf{R}(\theta)\,\mathsf{P}(0)\,\mathsf{R}(-\theta)$ gives @eq:pol-polarizer-matrix.

A real sheet with its axis along $x$ passes the fractions $T_1$ and $T_2$ of the irradiance along $x$ and $y$. So it multiplies the two parts of the field by $\sqrt{T_1}$ and $\sqrt{T_2}$. Its matrix has $\sqrt{T_1}$ and $\sqrt{T_2}$ on the diagonal and zeros elsewhere.

## Chains of elements

Light that passes the elements $\mathsf{M}_1$, $\mathsf{M}_2$ and $\mathsf{M}_3$, in this order, leaves as
$$ \mathbf{J}_\mathrm{out} = \mathsf{M}_3\,\mathsf{M}_2\,\mathsf{M}_1\,\mathbf{J}_\mathrm{in} . $$ {#eq:pol-chain}
The first element stands on the right, next to the vector, as with ray matrices. The order matters, because matrices do not commute. Take linear light along $x$ and three ideal polarizers at $0^\circ$, $45^\circ$ and $90^\circ$. Then $\mathsf{P}(0)$ keeps $(1,\ 0)$, $\mathsf{P}(45^\circ)$ gives $\tfrac12(1,\ 1)$, and $\mathsf{P}(90^\circ)$ gives $\tfrac12(0,\ 1)$. A quarter of the irradiance passes, as in @ex:pol-three. Swap the last two sheets, and $\mathsf{P}(45^\circ)\,\mathsf{P}(90^\circ)\,\mathsf{P}(0)$ passes nothing, because $\mathsf{P}(90^\circ)\,\mathsf{P}(0)$ is zero.

The LCD pixel of @sec:pol-polarizers is a short chain. With no voltage the layer acts as $\mathsf{R}(90^\circ)$, and
$$ \mathsf{P}(90^\circ)\,\mathsf{R}(90^\circ)\,\mathsf{P}(0)\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \mathsf{P}(90^\circ)\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} , $$
so all the light passes. With the voltage on, the layer has the unit matrix, and $\mathsf{P}(90^\circ)\,\mathsf{P}(0) = 0$ stops the light.

A Jones vector describes light that is fully polarized. For unpolarized light, send two perpendicular linear states through the chain, one after the other, and add the two irradiances with the weight $\tfrac12$ each. The two states have no fixed phase between them, so their irradiances add and their fields do not. Partly polarized light needs four numbers, the Stokes parameters, which this book does not use.

::: check chk:pol-jones
1. Write the Jones vector of linear light at $-45^\circ$, and of left circular light.
2. Is the state $(1,\ -2i)/\sqrt{5}$ linear, circular or elliptical? Which way does it turn?
3. Find $\mathsf{P}(45^\circ)$, and show that it sends right circular light to linear light at $45^\circ$ with half the irradiance.
4. A rotator acts on right circular light. Show that $\mathsf{R}(\alpha)(1,\ i) = e^{-i\alpha}(1,\ i)$, and say what this means for the state.
:::
