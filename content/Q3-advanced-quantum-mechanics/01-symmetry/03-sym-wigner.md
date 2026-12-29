---
title: Wigner's theorem
---

You have two kinds of operators that keep every probability. Perhaps there is a third kind, something wild that is neither linear nor antilinear. The first test does not forbid it. It asks only for the sizes of the brackets, and it says nothing about sums. Eugene Wigner answered the question in his book of 1931 on groups and atomic spectra [@wigner1931]. There is no third kind.

## The statement

First remember a freedom that you know from Q2. The lists $\lvert\psi\rangle$ and $e^{i\delta}\lvert\psi\rangle$ describe the same state, and no experiment tells them apart. So a change of states fixes the new list only up to such a factor. We may choose the factor of each new list as we like. The theorem says that there is a good choice.

::: theorem thm:sym-wigner (Wigner's theorem) {lean="none: Mathlib has unitary operators and antilinear maps, but not this theorem"}
Let a change of all states of a system keep every probability $|\langle\phi\vert\psi\rangle|^2$. Then the factors of the new lists can be chosen so that one operator does the whole change. This operator is either unitary or antiunitary. It is fixed up to one common factor $e^{i\delta}$.
:::

This is **Wigner's theorem**. (The trivial system with only one state is left out, because there the two kinds are the same.) Note how little goes in: only numbers that a counter can show. And note how much comes out. You may add states before the change or after it, and the result is the same. So the linear rules of quantum mechanics survive every change that passes the first test.

## Two states: turn the ball or mirror it

For a system with two states you can *see* the proof. The system may be a spin, a photon or an ammonia molecule. Each of its states is a point on the ball of directions (@fig:spn-ball).

::: derivation der:sym-wigner-two (The proof on the ball)
Two states along the directions $\mathbf{n}$ and $\mathbf{m}$ have the probability $\cos^2\frac{\vartheta}{2}$, where $\vartheta$ is the angle between them (@eq:spn-two-directions). If every probability stays, every angle stays.

*Where do the axes go?* The directions $x$, $y$ and $z$ are at right angles to each other. So their images are at right angles too. Call them $x'$, $y'$ and $z'$.

*Where does any other point go?* A direction is fixed by its three angles to the axes. Its image has the same three angles to $x'$, $y'$ and $z'$. So the images of the three axes fix the image of every point.

*Two cases.* Hold up three fingers for $x'$, $y'$ and $z'$. They fit either your right hand, like the old axes, or your left hand. In the first case you can bring the old axes to the new ones by a turn, and @eq:spn-turn gives a unitary operator for it. In the second case use $\hat{K}$ first. It makes $(a^*, b^*)$ of $(a, b)$, so it changes the sign of $\phi$ in @eq:spn-n-state. On the ball this is a mirror that takes $y$ to $-y$ and leaves $x$ and $z$ as they are. After it the axes are left-handed, and a turn does the rest. The whole change is $\hat{U}\hat{K}$, an antiunitary operator.
:::

So for two states the theorem becomes a sentence about a ball, @fig:sym-ball. A change that keeps all angles is a turn, or it is a mirror followed by a turn. Turns are unitary, and mirrors are antiunitary.

::: figure fig:sym-ball {fig=q3-01-ball width=1 interactive=sym-maps}
Two states on the ball of directions, and the three axes. (a) Before the change. (b) After a turn. (c) After a mirror that exchanges $y$ and $-y$. The angle between the two states is $60°$ in all three pictures, so their probability is 0.75. In (a) and (b) the axes $x$, $y$, $z$ are right-handed, and in (c) they are left-handed. In the moving figure you choose the change and move one of the states.
:::

::: example ex:sym-opposite (A device that reverses every spin)
You want a device that turns every spin into its opposite: $\lvert{+\mathbf{n}}\rangle$ into $\lvert{-\mathbf{n}}\rangle$, for each direction $\mathbf{n}$, also when nobody knows $\mathbf{n}$. Can you build it?

*The first test.* Two opposite directions have the same angle between them as the old ones. So the change keeps every probability.

*The kind.* The images of $x$, $y$ and $z$ are $-x$, $-y$ and $-z$. A half turn around $z$ brings $-x$ and $-y$ back, but it leaves $-z$ as it is. No turn can do the rest. The three images are left-handed, so the operator is antiunitary.

*The operator.* Put a star on the list, and then turn by $180°$ around $y$:
$$ (a, b) \;\to\; (a^*, b^*) \;\to\; (-b^*, a^*) . $$ {#eq:sym-opposite}
The bracket of the old list with the new one is $-a^*b^* + b^*a^* = 0$. The new state excludes the old one, so it is the opposite one.

*The device.* A device acts with a unitary operator, and this one is antiunitary. You cannot build it.

*Read it.* A half turn around $y$ reverses the spins along $x$ and $z$. It leaves those along $y$ as they are. (Try it in the moving figure of @fig:sym-ball.) You can reverse any spin whose direction you know. A device for all of them does not exist, however clever you are.
:::

## Any number of states

Now let the system have three states, or infinitely many. The picture of the ball is lost, but only for the whole system. Any *two* states that exclude each other, together with all their sums, form a system with two states. It has a ball of its own. On this ball the change is a turn or a mirror.

So the only question is whether all these balls agree. Could the change turn one of them and mirror another? Take three states with the images of the basis chosen in the best way, so that all real lists stay as they are. Suppose that the pair 1 and 2 is turned, and the pair 1 and 3 is mirrored. Then in the list $(1, i, i)$ the second $i$ would stay, and the third one would become $-i$. Now look at the probability to find this state as $(0, 1, 1)$. Before the change the bracket is proportional to $i + i = 2i$. Afterwards it is $i - i = 0$. A probability has changed, and this is forbidden. So one mirror means mirrors everywhere, and one turn means turns everywhere.

This is the idea, not the full proof. The step "chosen in the best way" needs some care. Valentine Bargmann wrote down all steps for any number of states [@bargmann1964].

## Which of the two?

Suppose you want to know of which kind a given change is. For shifts and turns there is a quick answer. You can do half of the shift, and then the other half. So the operator is something done twice. Two unitary operators in a row are unitary, and two antiunitary ones in a row are unitary too. So the operator of a shift or a turn is unitary in any case. The same holds for every change that you can cut into two equal halves.

This quick answer does not work for changes without halves. There is no half of a mirror. Then you must look at one relation that contains the number $i$. An antiunitary operator turns this $i$ into $-i$, and the relation tells you whether nature allows it. You will do this for the mirror of space in Section 5.

::: check chk:sym-wigner
1. A change takes $x$ to $y$, $y$ to $x$ and leaves $z$ as it is on the ball of directions. Is its operator unitary or antiunitary?
2. Another change takes $x$ to $y$, $y$ to $z$ and $z$ to $x$. Which kind is it? Which turn could do it?
3. A turn by $360°$ changes no state. Its operator for a spin one half is $-1$. Does this contradict the theorem?
:::
