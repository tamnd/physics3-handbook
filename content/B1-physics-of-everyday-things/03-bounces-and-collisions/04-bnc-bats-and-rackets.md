---
title: Bats and rackets
---

Hit a ball with a bat near the end of the barrel and your hands sting. Hit it too near the handle and the bat jolts in your grip. Somewhere between the two the hit feels soft, and the ball flies well. Players call this region the sweet spot. Physics finds more than one special point on a bat, and the sweet spot lies near them.

## The centre of percussion

Hold a rod loosely at one end, so that it can turn about your hand, and let a ball hit it at the distance $q$ from your hand. The ball gives the rod the impulse $J$, at right angles to the rod. Your hand may have to give an impulse $J_\mathrm{P}$ too, to keep the end of the rod in place. Let the rod have the mass $m$, its centre of mass at the distance $d$ from the hand, and the moment of inertia $I_\mathrm{P}$ about the hand.

::: derivation der:bnc-percussion (The impulse at the hand)
Immediately after the hit the rod turns about the hand at the angular speed $\omega$, and its centre of mass moves at $d\omega$. The impulse of the ball about the hand gives the angular momentum: $I_\mathrm{P}\,\omega = Jq$. The two impulses together give the momentum of the centre of mass, by @eq:impulse-momentum: $m d \omega = J + J_\mathrm{P}$. Put in $\omega$:
$$ J_\mathrm{P} = J\left(\frac{m d q}{I_\mathrm{P}} - 1\right) . $$ {#eq:bnc-hand-impulse}
:::

The impulse at the hand is zero at one point:
$$ q_\mathrm{c} = \frac{I_\mathrm{P}}{m d} . $$ {#eq:bnc-percussion}
This point is the **centre of percussion** of the rod for that hand position. A ball that hits there makes the rod turn about the hand with no push or pull on the hand. A ball that hits nearer to the hand, $q < q_\mathrm{c}$, gives $J_\mathrm{P}$ opposite to $J$: the hand must hold the handle back. A ball that hits beyond the centre of percussion gives $J_\mathrm{P}$ in the direction of $J$: the handle tries to move backward, and the hand must push it forward. @fig:bnc-percussion shows the impulse at the hand against the point of the hit.

The centre of percussion depends on where the rod is held. If you move your hand, $d$ and $I_\mathrm{P}$ change, and the point moves. The pair of points has a symmetric rule. By @eq:parallel-axis, $I_\mathrm{P} = I_\mathrm{cm} + md^2$, so $q_\mathrm{c} - d = I_\mathrm{cm}/(md)$: the distances of the hand and of the centre of percussion from the centre of mass, on opposite sides of it, multiply to $I_\mathrm{cm}/m$.

::: example ex:bnc-rod-percussion (The centre of percussion of a rod)
A uniform rod of length $L = \qty{0.90}{m}$ is held at one end. Where is its centre of percussion? What impulse must the hand give if the ball hits at the middle of the rod, and if it hits at the far end?

*Estimate.* The centre of percussion must lie beyond the centre of mass, since a hit at the centre of mass pushes the whole rod forward, hand and all. A guess is somewhere between $L/2$ and $L$.

*Solution.* By @eq:i-rod-centre and @eq:parallel-axis, $I_\mathrm{P} = \frac{1}{12}mL^2 + m(L/2)^2 = \frac13 mL^2$, and $d = L/2$. So by @eq:bnc-percussion
$$ q_\mathrm{c} = \frac{\frac13 mL^2}{m\,L/2} = \frac23 L = \qty{0.60}{m} . $$
@eq:bnc-hand-impulse becomes $J_\mathrm{P} = J\,(3q/(2L) - 1)$. A hit at the middle, $q = L/2$, gives $J_\mathrm{P} = -0.25\,J$. A hit at the far end, $q = L$, gives $J_\mathrm{P} = +0.5\,J$.

*Check.* A hit at the hand, $q = 0$, gives $J_\mathrm{P} = -J$: the hand takes the whole impulse, as it must. The answer $2L/3$ does not depend on the mass of the rod.
:::

::: figure fig:bnc-percussion {fig=b1-03-percussion width=0.8 interactive=bnc-sweet-spot}
The impulse at the hand, $J_\mathrm{P}/J$, against the point of the hit, $q/L$, for a uniform rod held at one end, from @eq:bnc-hand-impulse. The line crosses zero at the centre of percussion, $q = 2L/3$. Left of it the hand must hold the rod back; right of it the hand must push the rod forward, and the handle pushes back on the hand. In the moving figure, sliders set the point of the hit and the place of the hand. The impulse at the hand, the centre of percussion and the vibration of the rod change with them.
:::

## How fast the ball leaves

During a hit the ball is in contact with the bat for about a millisecond. In that time the bat behaves almost as a free body, and the hands have little effect on the ball [@cross1998]. So we can treat the bat as free and ask how heavy it seems to the ball at the point of the hit. An impulse $J$ at the distance $s$ from the centre of mass changes the speed of the centre by $J/m$, and the angular speed by $Js/I_\mathrm{cm}$. The point of the hit moves by $J/m + Js^2/I_\mathrm{cm}$. The bat acts on the ball as a point body of the effective mass
$$ m_\mathrm{eff} = \frac{m}{1 + m s^2/I_\mathrm{cm}} . $$ {#eq:bnc-effective-mass}
At the centre of mass, $s = 0$, the ball meets the whole mass of the bat. Further out the bat turns more easily, and it seems lighter. A ball that hits a bat at rest leaves fastest from a hit at the centre of mass. A swung bat moves faster further out, and this pulls the point of the fastest ball out along the barrel. For a real swing the best point lies between the centre of mass and the end.

## The vibration of a bat

A bat is not rigid. A hit makes it bend and vibrate, and the vibrations take energy that the ball does not get back. The bat vibrates in modes, as a string does (M2, @sec:stw-string-modes), but a bar that bends has its own set of modes. In the first mode of a uniform bar with free ends, the two ends move one way and the middle moves the other way, while two points stay still. These points are the nodes of the mode, at $0.224$ of the length from each end [@fletcher1998].

::: figure fig:bnc-bat-mode {fig=b1-03-bat-mode width=0.9}
The shape of the first bending mode of a uniform bar with free ends, drawn far larger than it is. The two nodes, at $0.224L$ from each end, stay still. A ball that hits at a node does not start this mode.
:::

A ball that hits at a node of a mode does not start that mode, because it pushes on a point that does not move in it. So a hit at the node of the first mode leaves the least energy in vibration and gives the least sting in the hands. A real bat has a thick barrel and a thin handle, so its nodes are not exactly at $0.224L$. Cross hung a wooden bat of length $\qty{84}{cm}$ and mass $\qty{0.885}{kg}$ freely and found its first mode at $\qty{167}{Hz}$. The nodes were $\qty{17}{cm}$ from the end of the barrel and $\qty{16}{cm}$ from the end of the handle [@cross1998]. For a uniform bar of the same length, $0.224L$ is $\qty{18.8}{cm}$.

## The sweet spot

We now have three special points on a bat or a racket. The first is the centre of percussion, where the hand feels no jolt. The second is the node of the first mode, where the hand feels the least vibration. The third is the point where the ball leaves fastest. The **sweet spot** is the region of the bat or racket where a hit feels best and sends the ball well; it lies near these points. On a bat they lie close together in the barrel. For the bat of Cross, the centre of percussion for a hand at the node near the handle lies close to the node near the barrel. Players felt the sweet spot as a zone about $\qty{3}{cm}$ wide, from $15$ to $\qty{18}{cm}$ from the end of the barrel [@cross1998]. On a tennis racket the points are further apart, and Brody showed that each definition of the sweet spot gives its own point on the strings [@brody1981].

::: check chk:bnc-bats-and-rackets
1. A uniform rod of length $\qty{1.20}{m}$ is held at one end. Where is its centre of percussion?
2. A ball hits a bat held at the handle, between the hand and the centre of percussion. In which direction does the handle push on the hand?
3. Why does a hit at a node of the first mode give little sting?
:::
