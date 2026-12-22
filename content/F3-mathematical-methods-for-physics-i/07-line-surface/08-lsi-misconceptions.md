---
title: Misconceptions
---

Seven wrong ideas about line and surface integrals are common, also among students who can compute them. Each one below comes with the evidence against it.

::: misconception mis:lsi-longer-more-work (A longer route needs more work against gravity)
The work of gravity on a walk is $-mg$ times the rise from the start to the end, on any route (@sec:lsi-conservative). The longer route has a smaller force along each step, and the product comes out the same. In @lab:lsi-two-routes the path is six times as long as the steps, and the two works of gravity agree to 0.3 percent (@fig:lsi-lab-results). On the model hill of @fig:lsi-opening the easy route is four times as long and gives the same \qty{-82.4}{kJ}. The long route does tire you more, but that is the work of your muscles, not the work of gravity.
:::

::: misconception mis:lsi-back-undoes (Going back undoes the work of every force)
For gravity, the way back gives the work of the way up with the opposite sign, and the sum is zero (@fig:lsi-misc-sign a). Friction always acts against the motion, so it takes energy on the way there and again on the way back (@sec:lsi-work). The box of @ex:lsi-friction loses \qty{294}{J} on the \qty{5.0}{m} to B and another \qty{294}{J} on the way back, \qty{-588}{J} in all (@fig:lsi-misc-sign b). The reversal of a path changes the sign of the line integral only when the force stays the same at each point.
:::

::: figure fig:lsi-misc-sign {fig=f3-07-misc-sign width=1}
Going back does not always undo the work. (a) A walker of \qty{60}{kg} on the steps of @lab:lsi-two-routes, \qty{24}{m} high: gravity does \qty{-14.1}{kJ} on the way up and \qty{14.1}{kJ} on the way down, and the sum is 0. (b) The box of @ex:lsi-friction, \qty{20}{kg} with $\mu = 0.30$, pushed \qty{5.0}{m} from A to B and back. The friction (accent arrows) turns round with the motion and does \qty{-294}{J} each way, \qty{-588}{J} in all.
:::

::: misconception mis:lsi-straight-lines (A loop of straight lines has no circulation)
The circulation measures how the field runs along the loop, not how the loop bends (@sec:lsi-circulation). In the shear flow of @exr:lsi-shear, the water flows straight along the bank, and the square loop has four straight sides. The top side, in the faster water, gives \qty{-0.80}{m^2/s}, and the other sides give zero, so the circulation is \qty{-0.80}{m^2/s}. A small paddle wheel in this flow turns, although no water goes round in a circle. The opposite also holds: the loop $C_2$ of @fig:lsi-wire-loops is curved, in a field that goes round the wire, and its circulation is zero.
:::

::: misconception mis:lsi-test-enough (A field that passes the test has a potential)
The test $\partial F_y/\partial x - \partial F_x/\partial y = 0$ of @sec:lsi-conservative is necessary for a potential. It is enough only on a region with no holes. The field round a wire (@ex:lsi-wire-test) passes the test at each point but the wire itself, and it still gives $2\pi$ round each loop that goes once round the wire. So it has no potential on the plane without the wire. On a region that does not go round the wire, as a half plane, it has a potential: the angle round the wire.
:::

::: misconception mis:lsi-flux-area (The flux through a surface is the field times its area)
The flux $FA$ holds only when the field is uniform and meets the surface face on (@sec:lsi-flux). For a flat surface at the angle $\theta$ the flux is $FA\cos\theta$, the field times the area that the flow sees (@fig:lsi-tilted-frame). A frame turned edge on lets no water through, whatever its area. The flux also has a sign, set by the choice of the normal (@fig:lsi-normal). An umbrella catches the most rain when its normal points into the rain as you see it (@ex:lsi-umbrella), not when it is level.
:::

::: misconception mis:lsi-zero-flux (Zero flux means no field on the surface)
A zero flux through a closed surface says that as much of the field goes in as goes out (@sec:lsi-curved). In @fig:lsi-closed-surfaces b the charge is outside the cube, and the field is not zero anywhere on it. The lines that meet the cube go in on one side and out on the other, and the total flux is 0. In the same way, a flat surface along a uniform field has zero flux with the field along all of it. To find the field on a surface you need more than its flux.
:::

::: misconception mis:lsi-more-fixes (More fixes give a better length of a track)
With noisy fixes, a shorter step gives a larger error of the length, by @eq:lsi-length-bias (@sec:lsi-paths-data). @fig:lsi-misc-fixes shows the mean of 20 simulated records of the walk up Núi Bà Đen, whose true points give \qty{2.98}{km}. With a fix every second the length is \qty{4.88}{km}, 64 percent too long. A fix every \qty{10}{s} gives \qty{3.15}{km}, every \qty{60}{s} \qty{3.00}{km}, and every \qty{300}{s} \qty{2.95}{km}, where the long steps start to cut the bends. The best spacing is long enough to hide the noise and short enough to follow the route.
:::

::: figure fig:lsi-misc-fixes {fig=f3-07-misc-fixes width=1}
More fixes give a longer track, not a better one. (a) The length of the track against the time $\Delta t$ between two fixes, on a log scale. The fixes (accent) are the mean of 20 simulated GPS records of the walk of @sec:lsi-paths-data, and the scatter of the 20 is smaller than the dots. The true points (ink) give \qty{2.98}{km} up to \qty{60}{s}, and less at \qty{300}{s}. (b) Two minutes of the walk: the true route (grey), the fixes every second (accent), which zigzag round it, and the fixes every \qty{30}{s} (ink), which follow it.
:::
