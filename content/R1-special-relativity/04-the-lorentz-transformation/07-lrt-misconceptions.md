---
title: Misconceptions
---

Six [wrong ideas about the Lorentz transformation and the addition of velocities]{.idx key="misconceptions!about the Lorentz transformation"} are common. Each one below comes with the evidence against it.

::: misconception mis:lrt-factors-cancel (Time and length change by the same factor, so speeds add as before)
A moving rod is short by $\gamma$, and a moving clock is slow by $\gamma$. So a speed, a distance over a time, might seem to keep its Galilean value. In @der:lrt-add of @sec:lrt-velocities the factors $\gamma$ do cancel. The difference comes from the lag of the clocks of the moving frame, the term $v\,\Delta x'/c^2$ in the time line. It puts $1 + u'v/c^2$ in the denominator of @eq:lrt-add. Two speeds of $0.6c$ make $0.882c$, not $1.2c$ (@ex:lrt-probe). Without the lag, light sent forward from a rocket would move faster than $c$.
:::

::: misconception mis:lrt-many-boosts (Enough boosts carry a body past the speed of light)
Each boost adds the same rapidity, and the rapidity grows without bound. The speed is $c\tanh\phi$, and $\tanh\phi$ stays below 1 for every finite $\phi$ (@sec:lrt-rapidity). Three boosts of $0.5c$ give $0.929c$, and ten boosts of $0.1c$ give $0.763c$. By @eq:lrt-add-limit the sum of two speeds below $c$ stays below $c$, however many times we add. The rocket of @ex:lrt-rocket-year keeps its acceleration at $g$ for as long as it likes, and its speed only nears $c$.
:::

::: misconception mis:lrt-broken-clocks (The transformation describes clocks and rods that go wrong)
The clocks and rulers of each frame work as they should, and each frame sets its clocks by the same rule of @sec:pst-synchronising. The transformation does not change any event. A lamp flashes or it does not, and two bodies collide or they miss. Both frames agree on that. The transformation only gives the same event the coordinates of another frame, as a turn of the axes gives a point new coordinates. The quantity $c^2t^2 - x^2$ of @eq:lrt-invariant is the same in both frames for that reason.
:::

::: misconception mis:lrt-dragged-ether (Fizeau's result shows that moving water drags the ether)
Fresnel explained the factor $1 - 1/n^2$ in 1818 with an ether that a moving body carries in part. Relativity gets the same factor from @eq:lrt-add, with light at $c/n$ in the frame of the water and no ether at all (@der:lrt-drag in @sec:lrt-fizeau-lab). The factor follows from the index of the water and the rule for adding velocities. It makes no reference to an ether. Fizeau's test with air at \qty{25}{m/s} showed no shift, and the same rule predicts none, since $f$ is only 0.0006 for air.
:::

::: misconception mis:lrt-rapidity-speed (Rapidity is a speed)
Rapidity has no unit, and it has no upper limit. At small speeds it equals the speed in units of $c$, and that likeness is the source of the idea. At $0.99c$ the rapidity is 2.647, and no body moves at $2.647c$. A rapidity adds when boosts follow each other along one line; a speed does not. To find the speed from a rapidity, take $c\tanh\phi$ (@sec:lrt-rapidity).
:::

::: misconception mis:lrt-inverse-form (The transformation back has a different form)
By the principle of relativity neither frame is special. So the rule from $S'$ to $S$ must have the same form as the rule from $S$ to $S'$. The frame $S$ moves at $-v$ along $S'$, so the rule back is @eq:lrt-boost with $-v$ in place of $v$ (@eq:lrt-inverse). The matrix check of @sec:lrt-matrix confirms it: $\Lambda(\beta)\Lambda(-\beta)$ is the unit matrix. The rule for velocities is the same, with @eq:lrt-add-inverse the inverse of @eq:lrt-add.
:::
