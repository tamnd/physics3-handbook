---
title: Conditions for one answer
---

An equation by itself does not predict a temperature. The diffusion equation has endless solutions: every straight line, every spreading bump of @sec:pde-diffusion, and every sum of them. The equation is a rule for how $u$ changes, and a rule needs a start and an edge to act on. This section asks which data fix one answer, and shows that they are enough.

## What happened first

The number of starting data follows from the derivatives in time. The diffusion equation has one derivative in time, so it needs one initial condition, the profile $u(x, 0)$ at the start. From it the equation gives the rate $\partial u/\partial t$ at every point, and so the next profile, and the one after. The wave equation has two derivatives in time. Like a mass on a spring, which needs a position and a velocity, a string needs its shape $u(x, 0)$ and its velocity $\partial u/\partial t(x, 0)$. The solution of d'Alembert (@eq:pde-dalembert) uses both. Laplace's equation has no time in it and needs no initial condition at all. Its only data are on the edge.

## What happens at the edge

At the edge there are three **kinds of boundary condition**, and @fig:pde-boundary-kinds draws one of each.

1. A value: $u$ is given on the edge, a Dirichlet condition. A face pressed against a large bath of ice water has $T = \qty{0}{°C}$, and a string tied at its ends has $u = 0$ there.
2. A flux: the slope $\partial u/\partial n$ along the outward normal is given, a Neumann condition. A heater film that delivers \qty{200}{W/m^2} into a face gives $-k\,\partial T/\partial n = \qty{-200}{W/m^2}$. An insulated face gives $\partial T/\partial n = 0$, and so does the free end of a string, held by a ring that slides on a smooth rod.
3. A mix of the two, a Robin condition. Newton's law of cooling (F3, Chapter 12) says that a face loses heat to the air in proportion to its excess temperature:
$$ -k\,\frac{\partial T}{\partial n} = h\,\bigl(T - T_\mathrm{a}\bigr) , $$ {#eq:pde-robin}
with the air at $T_\mathrm{a}$ and the heat transfer coefficient $h$ of T1, Chapter 5, in \unit{W/(m^2 K)}.

::: figure fig:pde-boundary-kinds {fig=f4-06-boundary-kinds width=1}
The three kinds of boundary condition at a face $x = 0$ (the vertical axis), with the body at $x > 0$. (a) A value: $u$ at the face is given (dot). (b) A flux: the slope at the face is given, here zero, as at an insulated face (dashed). (c) A mix: the tangent at the face (dashed) reaches the air level $u_\mathrm{a}$ at the distance $k/h$ outside the face.
:::

The mixed condition has a picture. Continue the tangent of the profile out of the face. By @eq:pde-robin its slope is $h/k$ times the excess $T - T_\mathrm{a}$, so the tangent reaches $T_\mathrm{a}$ at the distance $k/h$ beyond the face. Two limits recover the other kinds. As $h \to \infty$ the distance shrinks to zero, and the face takes the air temperature, a value condition. As $h \to 0$ the distance grows without end, and the tangent turns flat, an insulated face. Copper in still air has $k/h \approx \qty{401}{W/(m.K)}/\qty{10}{W/(m^2 K)} = \qty{40}{m}$. That is far more than the size of any copper part. So its faces act as if insulated, and the part stays nearly uniform as it cools.

## Only one answer

Can two different profiles obey the same equation and the same conditions? Suppose $u_1$ and $u_2$ both obey the diffusion equation on $0 \le x \le L$, with the same initial profile and the same values at both ends. Their difference $w = u_1 - u_2$ obeys the same equation, because it is linear. It starts at zero and is zero at both ends. Measure its size by the energy $E(t) = \tfrac{1}{2}\int_0^L w^2\,\mathrm{d}x$. Differentiate, use the equation and integrate by parts:
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = \int_0^L w\,\frac{\partial w}{\partial t}\,\mathrm{d}x = D\Bigl[w\,\frac{\partial w}{\partial x}\Bigr]_0^L - D\int_0^L \Bigl(\frac{\partial w}{\partial x}\Bigr)^2\,\mathrm{d}x . $$ {#eq:pde-energy}
The end term is zero, since $w = 0$ at both ends, and the last term cannot be positive. So $E$ never grows. It starts at zero and cannot be negative, so it stays zero, and $w = 0$ everywhere: $u_1 = u_2$. The end term also vanishes for two flux conditions, where $\partial w/\partial x = 0$. A mixed condition makes it $-(Dh/k)\,w^2$ at each end, which only helps.

@fig:pde-energy follows a difference that does not start at zero, as when two starting profiles differ a little. Its energy falls at all times. So a small error in the data stays small, and the same argument that gives one answer also gives a stable one.

::: figure fig:pde-energy {fig=f4-06-energy width=1}
The energy of a difference falls. (a) A difference $w$ that starts as a block of height $1$ on $0.3 < x/L < 0.7$, zero at both ends. It is drawn at the times $s = Dt/L^2 = 0$, $0.01$, $0.03$ and $0.1$. Its middle falls to $0.843$, $0.585$ and $0.279$. (b) Its energy $E = \tfrac{1}{2}\int w^2\,\mathrm{d}x$ as a share of the start (accent). It falls at every time, to $0.097$ at $s = 0.1$.
:::

The wave equation has its own energy, $E = \tfrac{1}{2}\int \bigl((\partial w/\partial t)^2 + c^2(\partial w/\partial x)^2\bigr)\,\mathrm{d}x$. With fixed or free ends it stays constant. A difference that starts with zero shape and zero velocity has $E = 0$ and keeps it, so $w = 0$. Both initial conditions enter $E$, which is why the wave equation needs both.

Laplace's equation follows the same lines without time. Let $u_1$ and $u_2$ obey it in a region and take the same values on its edge. Their difference $w$ is harmonic and zero on the edge. The divergence theorem gives
$$ \iint |\nabla w|^2\,\mathrm{d}A = \oint w\,\frac{\partial w}{\partial n}\,\mathrm{d}s - \iint w\,\nabla^2 w\,\mathrm{d}A = 0 . $$
So $\nabla w = 0$, and $w$ is a constant, zero on the edge, so zero everywhere. For the plate of @eq:pde-plate, which has no far edge, the condition that $T$ tends to \qty{20}{°C} far away takes the place of one.

## Too few conditions, or too many

A missing condition, or one too many, spoils the answer. Give the flux on the whole edge and nothing else, a pure Neumann problem. Then the argument above ends with $\nabla w = 0$, so $w$ is a constant, which need not be zero. The answer is fixed only up to a constant: $T$ and $T + \qty{5}{K}$ have the same fluxes. A steady state also needs the fluxes to balance. Integrate @eq:pde-laplace over the region, and the divergence theorem gives $\oint \partial u/\partial n\,\mathrm{d}s = 0$. If a plate takes in \qty{3}{W} and loses \qty{2}{W}, it warms without end and never reaches a steady state, as @exr:pde-neumann computes.

Too many conditions harm too. Give Laplace's equation in $x > 0$ both the value and the slope on the line $x = 0$, as for a wave. Take $u(0, y) = 0$ and $\partial u/\partial x(0, y) = \sin(ny)/n$. The solution is $u = \sin(ny)\sinh(nx)/n^2$. As $n$ grows the data shrink, but the answer at $x = 1$ swells. For $n = 20$ the slope on the line is at most $0.05$, while $u$ at $x = 1$ reaches $\sinh 20/400 = 6.0646 \times 10^5$.

## Well posed

Hadamard asked in 1902 which problems of this kind have a physical meaning [@hadamard1902], and his answer now carries his name. A problem is well posed when an answer exists, there is only one, and it depends continuously on the data. A small change in the data then makes a small change in the answer. A rod with an initial profile and one condition at each end passes all three tests. Chapter 7 builds its answer, and the energy argument gives the other two. The last example fails the third test.

Run the heat equation backwards to see another failure. Given the temperature of a rod now, find it a while ago. Forward in time each sine mode $\sin(n\pi x/L)$ decays as $e^{-n^2\pi^2 Dt/L^2}$, so backward it grows by the same factor, and fast modes grow fastest. In @fig:pde-backward the data are $\sin(\pi x/L) + 10^{-4}\sin(10\pi x/L)$, a ripple far below any measurement. Run back by $s = Dt/L^2 = 0.01$, the main mode grows by $1.1037$ and the ripple by $e^{\pi^2} = 19334$, to the amplitude $1.93$. The ripple then swamps the answer. For most data no earlier state exists at all, since a profile with a kink cannot come out of the smoothing of diffusion. The heat equation forgets its past, and the backward problem is ill posed.

::: figure fig:pde-backward {fig=f4-06-backward width=1}
The heat equation run backwards. (a) The data now, $\sin(\pi x/L) + 10^{-4}\sin(10\pi x/L)$ (accent); the ripple cannot be seen. (b) The profile back by $s = Dt/L^2 = 0.01$. Without the ripple it is the smooth hump $1.1037\sin(\pi x/L)$ (dashed). With it (accent), the ripple has grown $19334$ times to the amplitude $1.93$.
:::

::: check chk:pde-conditions
1. How many initial conditions do a cooling rod, a plucked string and a steady plate need?
2. One end of a hot rod is wrapped in thick foam. Which kind of boundary condition holds there, and what is its value?
3. A plate takes in \qty{2}{W} on one edge and loses \qty{2}{W} on another. Its edges have no other conditions. How many steady states does it have?
4. A brick face with $k = \qty{0.72}{W/(m.K)}$ meets still air with $h = \qty{8}{W/(m^2 K)}$. How far beyond the face does the tangent of the profile reach the air temperature?
:::
