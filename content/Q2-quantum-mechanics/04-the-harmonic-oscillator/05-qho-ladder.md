---
title: Up and down a ladder
---

The series gave us equal steps at the end of a long calculation. There is a shorter way, and it starts from the steps themselves. Two small instructions lift a state by one step or lower it by one step. From them you get all levels and all states again, almost without solving an equation. In the next section the same two instructions give mean values in a few lines.

## A difference of squares, almost

Multiply @eq:qho-unitless by $-\frac12$ and sort it. The energy on a spring, in units of $\hbar\omega$, comes from
$$ \tfrac12\Bigl(\xi^2 - \frac{\mathrm{d}^2}{\mathrm{d}\xi^2}\Bigr)\,\psi = \varepsilon\,\psi . $$
In the bracket stands a difference of two squares. For numbers you know what to do: $a^2 - b^2 = (a - b)(a + b)$. Does it work here too?

These are not numbers. They are operators, instructions for what to do with a function, like the operator $\hat{p}$ of @eq:wfn-p-operator. $\xi$ says "multiply by $\xi$", and $\mathrm{d}/\mathrm{d}\xi$ says "take the derivative". A product means: do the right one first, then the left one. With instructions the order can matter. First socks and then shoes is not the same as first shoes and then socks. Test it with the product rule:
$$ \frac{\mathrm{d}}{\mathrm{d}\xi}\bigl(\xi\psi\bigr) = \psi + \xi\,\frac{\mathrm{d}\psi}{\mathrm{d}\xi} . $$
The two orders differ by $\psi$ itself. So the product of the two brackets has one term more than for numbers:
$$ \Bigl(\xi - \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr)\Bigl(\xi + \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr)\psi = \xi^2\psi + \xi\psi' - (\xi\psi)' - \psi'' = \xi^2\psi - \psi'' - \psi . $$
We give the two brackets names, and put a factor in front that makes the later formulas short:
$$ \hat{a} = \frac{1}{\sqrt2}\Bigl(\xi + \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr) , \qquad \hat{a}^\dagger = \frac{1}{\sqrt2}\Bigl(\xi - \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr) . $$ {#eq:qho-ladder}
These are the **ladder operators**. The second one is read "a dagger". By the last calculation $\hat{a}^\dagger\hat{a}\,\psi$ is $\frac12(\xi^2\psi - \psi'' - \psi)$. In the other order the last sign is a plus. So
$$ \hat{a}\,\hat{a}^\dagger - \hat{a}^\dagger\,\hat{a} = 1 . $$ {#eq:qho-order}
Everything in this section follows from this one line.

Now write $\hat{H}$ for the whole left side of @eq:qho-tise, the operator of the energy. Then the Schrödinger equation is $\hat{H}\psi = E\psi$, and
$$ \hat{H} = \hbar\omega\,\bigl(\hat{a}^\dagger\hat{a} + \tfrac12\bigr) . $$ {#eq:qho-hamiltonian}
Here is the $\frac12$ again. This time it is the price for the wrong order of two instructions.

## One step up

Take any state $\psi$ with the energy $E$. We do not ask how it looks. Let $\hat{a}^\dagger$ act on it. What is the energy of the result?

::: derivation der:qho-step (The energy grows by one step)
Let $\hat{H}$ act on $\hat{a}^\dagger\psi$. By @eq:qho-hamiltonian
$$ \hat{H}\,\hat{a}^\dagger\psi = \hbar\omega\,\bigl(\hat{a}^\dagger\,\hat{a}\,\hat{a}^\dagger + \tfrac12\hat{a}^\dagger\bigr)\,\psi . $$
In the middle stands $\hat{a}\,\hat{a}^\dagger$. By @eq:qho-order this is $\hat{a}^\dagger\hat{a} + 1$. Then an $\hat{a}^\dagger$ stands at the left of each term:
$$ \hat{H}\,\hat{a}^\dagger\psi = \hat{a}^\dagger\,\hbar\omega\,\bigl(\hat{a}^\dagger\hat{a} + \tfrac12 + 1\bigr)\,\psi = \hat{a}^\dagger\,\bigl(\hat{H} + \hbar\omega\bigr)\,\psi = (E + \hbar\omega)\,\hat{a}^\dagger\psi . $$
For $\hat{a}$ the same steps give $-1$ in place of $+1$.
:::

So
$$ \hat{H}\,\bigl(\hat{a}^\dagger\psi\bigr) = (E + \hbar\omega)\,\hat{a}^\dagger\psi , \qquad \hat{H}\,\bigl(\hat{a}\psi\bigr) = (E - \hbar\omega)\,\hat{a}\psi . $$ {#eq:qho-step}
If $\psi$ solves the Schrödinger equation, $\hat{a}^\dagger\psi$ solves it too, one step higher. $\hat{a}\psi$ solves it one step lower. The states stand on a ladder, @fig:qho-ladder. The distance of the rungs is $\hbar\omega$ everywhere, because nothing in the calculation asks on which rung you stand.

::: figure fig:qho-ladder {fig=q2-04-ladder width=1 interactive=qho-ladder}
The ladder. (a) $\hat{a}^\dagger$ makes each state into the next higher one, and $\hat{a}$ makes it into the next lower one. The numbers are the factors of @eq:qho-roots. Below the lowest state there is nothing. (b) How the step works for $n = 1$: the function $\xi\psi_1$ (dashed), the derivative $\psi_1'$ (dotted) and their difference (solid), which is $\sqrt2$ times $\hat{a}^\dagger\psi_1$. It has two nodes, one more than $\psi_1$. In the moving figure, choose another state, and turn the step up slowly into a step down.
:::

## The lowest rung

Start on any rung and go down. Each step takes away $\hbar\omega$. After enough steps the energy would be below $\frac12\hbar\omega$, and by @eq:qho-floor no state is there. So the ladder must have an end. But $\hat{a}\psi$ always solves the equation, whatever $\psi$ is. There is one way out: on the lowest rung the result is zero everywhere,
$$ \hat{a}\,\psi_0 = 0 . $$ {#eq:qho-bottom}
Zero is no state. It says that there is no wave at all.

@eq:qho-bottom is a simple equation, $\psi_0' = -\xi\,\psi_0$. Its only solution is $e^{-\xi^2/2}$, with any factor in front. This is our Gaussian. Its energy follows from @eq:qho-hamiltonian without any calculation. The first term gives zero, and $\frac12\hbar\omega$ is left.

Could a second ladder stand beside this one, with rungs in between? It would have a lowest rung too, and on it @eq:qho-bottom would hold. But this equation has only one solution. So both ladders start from the same state, and they are one. We have found all levels again, $E_n = (n + \frac12)\hbar\omega$, and nothing is missing.

## How large is the new wave?

$\hat{a}^\dagger\psi_n$ has the shape of $\psi_{n+1}$, but not its height. To find the factor we need the norm of the new wave.

::: derivation der:qho-roots (The factor of a step)
Let $f$ and $g$ be real functions that go to zero far out. Integration by parts gives $\int fg'\,\mathrm{d}\xi = -\int f'g\,\mathrm{d}\xi$. So a derivative can go over to the other function and pays with a minus sign. In @eq:qho-ladder this turns $\hat{a}$ into $\hat{a}^\dagger$:
$$ \int(\hat{a}f)\,g\,\mathrm{d}\xi = \int f\,(\hat{a}^\dagger g)\,\mathrm{d}\xi . $$
Now take $f = \psi_n$ and $g = \hat{a}\psi_n$. The energy of $\psi_n$ is $(n + \frac12)\hbar\omega$, so @eq:qho-hamiltonian says $\hat{a}^\dagger\hat{a}\,\psi_n = n\,\psi_n$. Then
$$ \int(\hat{a}\psi_n)^2\,\mathrm{d}x = \int\psi_n\,\hat{a}^\dagger\hat{a}\,\psi_n\,\mathrm{d}x = n . $$
In the same way the norm of $\hat{a}^\dagger\psi_n$ comes from $\hat{a}\,\hat{a}^\dagger = \hat{a}^\dagger\hat{a} + 1$, and it is $n + 1$.
:::

The norm grows as the square of the height, so
$$ \hat{a}\,\psi_n = \sqrt n\;\psi_{n-1} , \qquad \hat{a}^\dagger\,\psi_n = \sqrt{n + 1}\;\psi_{n+1} . $$ {#eq:qho-roots}
The larger number of the two states stands under the root, for the way up and for the way down. On the way we have met a counter: $\hat{a}^\dagger\hat{a}$ applied to $\psi_n$ gives $n$, the number of steps that the particle has taken.

::: example ex:qho-climb (Two steps from the bottom)
Start with $\psi_0 \propto e^{-\xi^2/2}$ and climb. The derivative of $\psi_0$ is $-\xi\psi_0$, so
$$ \psi_1 = \hat{a}^\dagger\psi_0 = \frac{1}{\sqrt2}\,(\xi + \xi)\,\psi_0 = \sqrt2\,\xi\,\psi_0 . $$
One more step. The derivative of $\xi\psi_0$ is $(1 - \xi^2)\,\psi_0$, so
$$ \hat{a}^\dagger\psi_1 = \xi^2\psi_0 - (1 - \xi^2)\,\psi_0 = (2\xi^2 - 1)\,\psi_0 . $$
By @eq:qho-roots this is $\sqrt2\,\psi_2$. The result agrees with @tbl:qho-hermite and @eq:qho-states, the norm included. We did not compute a single integral.
:::

In this way you reach every state from the lowest one. Each of the $n$ steps brings a root, and together they are $\sqrt{n!}$:
$$ \psi_n = \frac{1}{\sqrt{n!}}\,\bigl(\hat{a}^\dagger\bigr)^n\,\psi_0 . $$ {#eq:qho-all}
This is the one line that we promised for the norm in @eq:qho-states. Each step turns the highest power $\xi^n$ into $\frac{2}{\sqrt2}\,\xi^{n+1}$. So $\psi_n$ starts with $2^{n/2}\,\xi^n/\sqrt{n!}$, and $H_n$ with $2^n\xi^n$. The factor between them is $1/\sqrt{2^n\,n!}$.

The ladder will come back. The oscillators of light have one too, and there one step up means one photon more.

::: check chk:qho-ladder
1. What does $\hat{a}^\dagger\hat{a}$ do to $\psi_5$, and what does $\hat{a}\,\hat{a}^\dagger$ do to it?
2. A friend finds a wave with the energy $2\hbar\omega$ on a spring. Use the ladder to show him that he has made a mistake.
3. Apply $\hat{a}$ to $\psi_1 = \sqrt2\,\xi\,\psi_0$ by hand. Do you get what @eq:qho-roots says?
:::
