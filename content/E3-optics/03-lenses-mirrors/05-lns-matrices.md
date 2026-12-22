---
title: Ray matrices
---

The lens of a phone camera has five or six elements, and a microscope objective has more. Each element needs @eq:lns-surface twice, and we must follow each intermediate image with its sign. Is there a way to keep this bookkeeping short? In the paraxial approximation every step is linear in the height and the angle of the ray. So each step is a matrix of two rows and two columns, and a whole system is the product of these matrices.

## A ray as a column of two numbers

At a plane across the axis, a ray has a height $h$ and an angle $\alpha$ from the axis. In this section $\alpha$ is positive when the ray rises from left to right. Write the two numbers as a column. A gap, a surface or a lens turns the column at the plane $1$ into the column at the plane $2$:
$$ \begin{pmatrix} h_2 \\ \alpha_2 \end{pmatrix} = \begin{pmatrix} M_{11} & M_{12} \\ M_{21} & M_{22} \end{pmatrix} \begin{pmatrix} h_1 \\ \alpha_1 \end{pmatrix} . $$ {#eq:lns-ray-matrix}
The matrix $\mathsf{M}$ is the **ray transfer matrix** of the part between the two planes. It holds only in the paraxial approximation, where $\alpha$ replaces $\sin\alpha$ and $\tan\alpha$, so the new height and angle are linear in the old ones.

## The gap and the thin lens

In a gap of length $d$, a ray goes in a straight line. Its angle stays the same, and its height grows by $d\tan\alpha \approx d\alpha$. So
$$ \mathsf{T}(d) = \begin{pmatrix} 1 & d \\ 0 & 1 \end{pmatrix} . $$ {#eq:lns-gap}
A thin lens does the opposite: the height stays the same, and the angle changes. A ray parallel to the axis at the height $h$ goes through $F'$, so it leaves with the angle $-h/f$. A ray through the centre, with $h = 0$, goes on without a turn. A ray at the height $h$ with the angle $\alpha_1$ is the sum of these two cases, so it leaves with $\alpha_2 = \alpha_1 - h/f$:
$$ \mathsf{L}(f) = \begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix} . $$ {#eq:lns-lens-matrix}
@fig:lns-matrices shows both steps.

::: figure fig:lns-matrices {fig=e3-03-matrices width=1}
(a) A gap of length $d$. The ray keeps its angle $\alpha$, and its height grows from $h_1$ to $h_2 = h_1 + d\alpha$. (b) A thin lens of focal length $f$. The ray keeps its height $h$, and its angle drops from $\alpha_1$ to $\alpha_2 = \alpha_1 - h/f$. A ray parallel to the axis leaves towards $F'$.
:::

A curved surface between two media changes the angle too. @eq:lns-surface-focus shows that a ray parallel to the axis at the height $h$ leaves towards the focus at $n_2R/(n_2 - n_1)$. A ray at the centre of the surface obeys Snell's law in the form $n_1\alpha_1 = n_2\alpha_2$. Together these give
$$ \mathsf{S} = \begin{pmatrix} 1 & 0 \\ -\dfrac{n_2 - n_1}{n_2 R} & \dfrac{n_1}{n_2} \end{pmatrix} . $$ {#eq:lns-surface-matrix}
The determinant of $\mathsf{S}$ is $n_1/n_2$, and that of a gap or a thin lens is 1. The determinant of a product is the product of the determinants. So a system that starts and ends in air has a matrix with determinant 1, however many surfaces lie between.

## A system and its focal length

In which order do the matrices go? Light meets the parts of a system in order, so their matrices multiply from right to left. For a lens and then a gap, the matrix is $\mathsf{T}(d)\,\mathsf{L}(f)$, not $\mathsf{L}(f)\,\mathsf{T}(d)$. Two parts in the wrong order give the wrong result, because matrices do not commute.

Send a ray parallel to the axis into a system, with $\alpha_1 = 0$. It leaves with $\alpha_2 = M_{21}h_1$. A thin lens with the focal length $f$ would give $\alpha_2 = -h_1/f$. So the whole system acts as one thin lens with the effective focal length
$$ \frac{1}{f} = -M_{21} . $$ {#eq:lns-system-focal}

The matrix also gives the thin lens equation. Take an object at the distance $s_\mathrm{o}$ in front of a thin lens and a screen at $s_\mathrm{i}$ behind it. The matrix from the object to the screen is
$$ \mathsf{T}(s_\mathrm{i})\,\mathsf{L}(f)\,\mathsf{T}(s_\mathrm{o}) = \begin{pmatrix} 1 - s_\mathrm{i}/f & s_\mathrm{o} + s_\mathrm{i} - s_\mathrm{o}s_\mathrm{i}/f \\ -1/f & 1 - s_\mathrm{o}/f \end{pmatrix} . $$
The screen shows an image when all rays from one point of the object meet at one point, whatever their angle. That holds when $M_{12} = 0$. Divide $s_\mathrm{o} + s_\mathrm{i} - s_\mathrm{o}s_\mathrm{i}/f = 0$ by $s_\mathrm{o}s_\mathrm{i}$, and @eq:lns-thin-lens follows. Then $h_2 = M_{11}h_1$, so $M_{11} = 1 - s_\mathrm{i}/f = -s_\mathrm{i}/s_\mathrm{o}$ is the magnification of @eq:lns-magnification.

## Two lenses at a distance

Lenses in contact add their powers, but what does a gap between them do? Two thin lenses with the focal lengths $f_1$ and $f_2$ stand at the distance $d$. Their matrix is $\mathsf{L}(f_2)\,\mathsf{T}(d)\,\mathsf{L}(f_1)$:
$$ \begin{pmatrix} 1 - d/f_1 & d \\ -1/f_1 - 1/f_2 + d/(f_1 f_2) & 1 - d/f_2 \end{pmatrix} . $$
By @eq:lns-system-focal the effective focal length of the pair is
$$ \frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2} - \frac{d}{f_1 f_2} . $$ {#eq:lns-two-lenses}
For $d = 0$ the powers add, as in @eq:lns-contact. Two converging lenses at a distance are weaker than in contact, because the second lens meets the rays nearer the axis.

::: example ex:lns-two-lenses (Two lenses \qty{20}{mm} apart)
Two thin lenses, each with $f = \qty{50}{mm}$, stand \qty{20}{mm} apart. Find the effective focal length of the pair, and where parallel light comes to a focus.

*Estimate.* In contact the pair would have $f = \qty{25}{mm}$. The gap makes it weaker, so $f$ is a little longer, about \qty{30}{mm}.

*Solution.* @eq:lns-two-lenses gives $1/f = 1/50 + 1/50 - 20/2500 = \qty{0.032}{mm^{-1}}$, so $f = \qty{31.25}{mm}$. A ray parallel to the axis at the height $h$ leaves the second lens at the height $M_{11}h = (1 - 20/50)h = 0.60h$, with the angle $-h/f$. It reaches the axis after a further $0.60f = \qty{18.75}{mm}$. So the focus lies \qty{18.75}{mm} behind the second lens.

*Check.* Trace the ray lens by lens. Without the second lens, the first would focus at \qty{50}{mm}, so for the second lens this point is a virtual object at $s_\mathrm{o} = -\qty{30}{mm}$. Then $1/s_\mathrm{i} = 1/50 + 1/30$, and $s_\mathrm{i} = \qty{18.75}{mm}$, as before.
:::

## The principal planes

The focus of @ex:lns-two-lenses lies \qty{18.75}{mm} behind the second lens, but the effective focal length is \qty{31.25}{mm}. Where is the distance $f$ measured from? Extend the ray that enters parallel to the axis, and extend the ray that leaves towards $F'$. They cross in a plane at the distance $f$ in front of $F'$ (@fig:lns-two-lenses). This plane is the second principal plane $H'$. Rays that enter from $F$ and leave parallel define the first principal plane $H$ in the same way. The two **principal planes** are the planes from which a thick lens or a system acts as one thin lens. The thin lens equation then holds with $s_\mathrm{o}$ measured from $H$ and $s_\mathrm{i}$ from $H'$.

For the two lenses, the same steps as in @ex:lns-two-lenses place the principal planes at
$$ \overline{L_1H} = \frac{f\,d}{f_2} , \qquad \overline{L_2H'} = -\frac{f\,d}{f_1} , $$ {#eq:lns-principal-planes}
where a positive distance points to the right. For the pair of @ex:lns-two-lenses, $H$ lies \qty{12.5}{mm} behind the first lens, and $H'$ lies \qty{12.5}{mm} in front of the second. So $H'$ is \qty{7.5}{mm} behind the first lens, to the left of $H$. The two planes can change places, and they can lie outside the glass.

::: figure fig:lns-two-lenses {fig=e3-03-two-lenses width=1}
Two thin lenses $L_1$ and $L_2$, each with $f = \qty{50}{mm}$, \qty{20}{mm} apart. A ray parallel to the axis bends at both lenses and meets the axis at $F'$, \qty{18.75}{mm} behind $L_2$. The ray that enters, extended forward, and the ray that leaves, extended back (dashed), cross in the principal plane $H'$, \qty{31.25}{mm} in front of $F'$. The first principal plane $H$ lies \qty{12.5}{mm} behind $L_1$.
:::

The glass ball of @ex:lns-ball is a thick lens of this kind. Its two surfaces and the glass between them give a matrix with $-1/M_{21} = nD/\big(4(n - 1)\big) = \qty{7.31}{mm}$. The ball is symmetric, so both principal planes pass through its centre. That is why its focus, \qty{2.31}{mm} behind the glass, lies $f$ from the centre. In a long telephoto lens the plane $H'$ lies in front of the whole lens, so the lens is shorter than its focal length.

::: check chk:lns-matrices
1. Write the matrix of a gap of \qty{30}{mm} and that of a lens with $f = -\qty{100}{mm}$.
2. A ray at the height \qty{2}{mm} and the angle $0.01$ meets a lens with $f = \qty{50}{mm}$. Find its height and its angle at the back of the lens.
3. Why must the matrices of a system be multiplied from right to left?
4. Two lenses with $f = \qty{100}{mm}$ stand \qty{100}{mm} apart. Find the effective focal length.
5. Which entry of the matrix from an object to a screen is zero when the screen shows a sharp image?
:::
