---
title: "Lab: mapping equipotentials"
---

The map of @fig:pot-opening was computed. In this lab you measure one like it, with a plastic box of salt water, two tins, a 9 V battery and a [multimeter]{.idx}. A current flows through the water, so the charges are not at rest. But in a thin layer of salt water the current density is proportional to the field, and no charge piles up inside the water. So, if the layer has the same depth all over, the potential in the water obeys Laplace's equation, @eq:pot-laplace, as in empty space. The walls of the box carry no current, so the field lines run along them and the equipotentials meet them at right angles. @fig:pot-tray-setup shows the set-up and the potential that the model gives.

::: figure fig:pot-tray-setup {fig=e1-04-lab-tray width=1}
(a) The set-up seen from above. Two tins stand in a layer of salt water in a clear box on squared paper. They are joined to the terminals of a 9 V battery. The COM lead of the multimeter goes to the $-$ tin, and the probe touches the water. (b) The model: the potential of @fig:pot-opening along the centre line $y = \qty{10}{cm}$ (colour) and along the line $y = \qty{17.5}{cm}$, \qty{2.5}{cm} from the wall (dashed). The grey bands are the tins. Both lines pass \qty{4.5}{V} at the middle, $x = \qty{15}{cm}$. The model assumes that the tins hold the full \qty{9}{V} and \qty{0}{V}.
:::

::: lab lab:pot-tray-map (Mapping the equipotentials of a salt-water tray) {kind=home kit=maker}
*Kit.* A clear plastic box about $\qty{30}{cm} \times \qty{20}{cm}$, with a flat bottom. Water and a teaspoon of table salt. Two clean steel tins about \qty{5}{cm} across, such as small food tins with no paint on the outside. A 9 V battery with a clip, and two leads with crocodile clips. A multimeter on its range of 20 V DC. Two sheets of squared paper, a ruler and a pencil.

*Steps.*

1. Draw axes on the squared paper with the origin at a corner of the box, $x$ along the long side. Put the paper under the box. Stand the tins with their centres at $(7.5, 10)$ and $(22.5, 10)$, in centimetres, as in @fig:pot-tray-setup.
2. Pour in water to a depth of about \qty{1}{cm}, add the salt and stir. The depth must be the same all over, so the box must stand level.
3. Clip the leads of the battery to the tins, the $+$ terminal to the left tin. Clip the COM lead of the meter to the $-$ tin. Read the meter with the probe in the water right next to each tin. Call these readings $V_+$ and $V_-$.
4. Put the tip of the probe in the water at the points of the centre line $y = \qty{10}{cm}$, from $x = \qty{11}{cm}$ to $\qty{19}{cm}$ in steps of \qty{1}{cm}. Hold the probe upright and read the meter at each point.
5. Do the same on the line $y = \qty{17.5}{cm}$, from $x = \qty{1}{cm}$ to $\qty{29}{cm}$ in steps of \qty{2}{cm}.
6. Find the points where the meter reads \qty{2}{V}, \qty{3}{V}, and so on to \qty{7}{V}: move the probe until the reading is right. Read its place on the squared paper through the bottom of the box, and write it down. Find at least six points for each value, from wall to wall. Plot them on a second sheet of squared paper and join each set into a smooth curve.
7. At the end, read the meter again at the centre $(15, 10)$ and next to each tin. If the readings have drifted, note by how much.

::: safety
Use only a 9 V battery, never a mains adapter or a car battery. Do not let the two clips touch each other: that shorts the battery, and it gets hot. The cut rim of a tin can be sharp, so cover it with tape. Keep the salt to a teaspoon: more salt draws a larger current and drains the battery fast. At the tins the current splits a little water and salt into hydrogen and chlorine, so work by an open window, keep each run short, and disconnect the battery between runs. Pour the water away after the lab and do not drink it. Keep the battery, the clips and the salt water away from small children.
:::
:::

## The analysis

The readings $V_+$ and $V_-$ next to the tins are not \qty{9}{V} and \qty{0}{V}. A tin and the salt water meet at a thin layer where chemistry takes place, and the current loses some volts in that layer. The size of each drop depends on the metal, the salt and the current, so the lab measures it: the readings next to the tins give it. The water outside the layers still obeys Laplace's equation, with $V_+$ and $V_-$ in place of \qty{9}{V} and \qty{0}{V}.

Start with the line $x = \qty{15}{cm}$. Reflect the set-up in this line. The two tins change places, so the potential at each point becomes $V_+ + V_- - V$. A point on the line stays where it is, so there $V = V_+ + V_- - V$, and $V = (V_+ + V_-)/2$ at every point of the line. Your readings there check the set-up. The check also shows whether the box stands level. Where the layer of water is thicker, the current flows more easily, so the reading at the centre moves away from $(V_+ + V_-)/2$ (@fig:pot-tray-tilt).

::: figure fig:pot-tray-tilt {fig=e1-04-lab-tilt width=0.95}
The model of @fig:pot-tray-setup in a box that does not stand level. In a layer of water whose depth changes from place to place, the potential does not obey Laplace's equation, because the current flows more easily where the layer is thicker. (a) The change in $V$ when the layer is \qty{0.8}{cm} thick at the left wall and \qty{1.2}{cm} at the right, along the centre line (colour) and along $y = \qty{17.5}{cm}$ (dashed). The shallow side near the $+$ tin has the larger resistance, so more of the \qty{9}{V} is lost there. (b) The reading at the centre against $\Delta d$, the depth at the right wall minus the depth at the left wall. Each millimetre of $\Delta d$ moves the reading by about \qty{0.05}{V}, so \qty{4}{mm} uses up the \qty{0.2}{V} that the analysis allows (grey band).
:::

To compare the other readings with the model, scale each reading $V$ with
$$ V_\text{scaled} = \qty{9}{V}\times\frac{V - V_-}{V_+ - V_-} . $$
On the centre line the model of @fig:pot-tray-setup gives \qty{5.25}{V} at $x = \qty{14}{cm}$ and \qty{3.75}{V} at $x = \qty{16}{cm}$. The field at the centre is the drop over the distance, @eq:pot-gradient:
$$ E \approx \frac{\qty{5.25}{V} - \qty{3.75}{V}}{\qty{2.0}{cm}} = \qty{0.75}{V/cm} . $$
The field near the tins is larger, and on the line near the wall it is smaller. The model gives $V = 7.86$, $6.69$, $4.50$, $2.31$ and $1.14$, in volts, at $x = 5$, $10$, $15$, $20$ and $25$, in centimetres, along $y = \qty{17.5}{cm}$.

Compare your curves with @fig:pot-opening, after you scale their values. Each equipotential should meet the walls at a right angle. The curves near the tins should be close to circles round them, and the points that read $(V_+ + V_-)/2$ should lie on the straight line $x = \qty{15}{cm}$.

## The uncertainty

The probe tip is about \qty{1}{mm} across, and you place it within about \qty{2}{mm} of the point you mean. Near the centre the field is \qty{0.75}{V/cm}, so a \qty{2}{mm} error in place gives about \qty{0.15}{V}. Near a tin, where the field is larger, it gives more. The meter itself reads to \qty{0.01}{V}, so the place of the probe sets the error, not the meter.

The readings also drift. The layers at the tins change as the current runs, and the battery runs down. The second reading at the centre in step 7 shows the size of the drift. If the scaled values agree with the model within \qty{0.2}{V} or so, the model of a uniform layer that obeys Laplace's equation works for your tray. @exr:pot-tray-lab works through a set of readings.

::: check chk:pot-tray-map
1. Why does the line $x = \qty{15}{cm}$ read half the voltage between the tins, at every $y$?
2. Two readings on the centre line, \qty{1.0}{cm} apart, differ by \qty{0.80}{V}. What is the field between the points?
3. Why must the equipotentials meet the walls of the box at right angles?
:::
