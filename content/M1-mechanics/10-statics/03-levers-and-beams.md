---
title: Levers, beams and supports
---

Try to open a tin of paint with your fingers, and the lid does not move. Put the tip of a screwdriver under the lid and press the handle down, and a light push is enough. The screwdriver is a long body on one support, the rim of the tin. A plank across a stream, a diving board and your own forearm are also long bodies on one or two supports. For all of them the torque equation does most of the work. This section treats these cases, and ends with a case where the three equations are not enough.

## The law of the lever

The screwdriver is a **lever**, a rigid bar that turns about a fixed point, the [fulcrum]{.idx}. Push down on one end with the force $F_1$, at the distance $d_1$ from the fulcrum. The other end lifts a load with the force $F_2$ at the distance $d_2$. Take the torques about the fulcrum. The force of the fulcrum has no lever arm there. If the weight of the bar is small or acts at the fulcrum, two torques are left.

::: derivation der:lever-law (The law of the lever)
For a lever at rest, with the forces $F_1$ and $F_2$ at a right angle to the bar, the torque equation about the fulcrum is $F_1 d_1 - F_2 d_2 = 0$. So
$$ F_1 d_1 = F_2 d_2 , \qquad \frac{F_2}{F_1} = \frac{d_1}{d_2} . $$ {#eq:lever-law}
If the forces are not at a right angle to the bar, $d_1$ and $d_2$ are the lever arms, the distances from the fulcrum to the lines of the forces.
:::

The **law of the lever** is @eq:lever-law: the forces on a lever at rest are in the inverse ratio of their lever arms. A long arm on your side and a short arm on the side of the load give a large force on the load. But a lever does not give energy for free. When the bar turns by a small angle, your end moves $d_1/d_2$ times as far as the load. So the work $F_1 d_1\,\Delta\theta$ that you do equals the work $F_2 d_2\,\Delta\theta$ done on the load.

@fig:lever-law shows the three places of the fulcrum. In a [crowbar]{.idx} or a see-saw the fulcrum lies between the two forces. In a [wheelbarrow]{.idx} the load lies between the fulcrum at the axle and your hands, so you lift less than the load. In tweezers and in your forearm the effort lies between the fulcrum and the load, so the effort is larger than the load, and the load moves farther and faster than the effort.

::: figure fig:lever-law {fig=m1-10-lever-law width=1}
Three levers. (a) A crowbar: the fulcrum is between the effort $F_1$ and the load $F_2$. (b) A wheelbarrow: the load is between the fulcrum at the axle and the effort. (c) The forearm: the effort of the muscle is between the fulcrum at the elbow and the load in the hand. In each panel the lever arms are to one scale and the forces to another, and $F_1 d_1 = F_2 d_2$. Panels (b) and (c) use the numbers of the text.
:::

A wheelbarrow carries $\qty{60}{kg}$ of sand whose centre of gravity is $\qty{0.40}{m}$ in front of the axle, measured along the ground, and you hold the handles $\qty{1.30}{m}$ from the axle. Your hands lift $\qty{60}{kg} \times \const{g} \times \qty{0.40}{m}/\qty{1.30}{m} = \qty{181}{N}$, the weight of $\qty{18}{kg}$. The wheel carries the rest.

## A beam on two supports

A beam that rests on two supports has two unknown forces, both vertical when the loads are vertical. Two equations fix them: the torques about each support. Each torque equation has one unknown only, because the other support has no lever arm about the point.

::: example ex:beam-two-loads (A beam with two loads)
A uniform beam of a footbridge is $\qty{6.0}{m}$ long, has a mass of $\qty{120}{kg}$, and rests on two supports $A$ and $B$ at its ends. A cart of $\qty{200}{kg}$ stands $\qty{1.5}{m}$ from $A$, and a person of $\qty{80}{kg}$ stands $\qty{4.0}{m}$ from $A$, as in @fig:beam-two-loads. Find the forces of the supports.

*Estimate.* The total load is $\qty{400}{kg}$, about $\qty{3.9}{kN}$. The heavy cart is near $A$, so $A$ carries more than half.

*Solution.* Put $x$ along the beam from $A$. The torques about $A$, with counterclockwise positive, are
$$ F_B \times \qty{6.0}{m} - (120 \times 3.0 + 200 \times 1.5 + 80 \times 4.0)\,\mathrm{kg\,m} \times g = 0 , $$
so $F_B = \qty{163.3}{kg} \times \const{g} = \qty{1.60}{kN}$. The force equation gives $F_A = \qty{400}{kg} \times \const{g} - F_B = \qty{2.32}{kN}$.

*Check.* The torques about $B$: $-F_A \times \qty{6.0}{m} + (120 \times 3.0 + 200 \times 4.5 + 80 \times 2.0)\,\mathrm{kg\,m} \times g = (-13.93 + 13.93)\,\mathrm{kN\,m} = 0$.
:::

::: figure fig:beam-two-loads {fig=m1-10-beam-two-loads width=1}
(a) A beam on two supports at its ends, with a cart and a person on it. (b) Its free-body diagram: the weight of the beam at its middle, the two loads, and the forces $F_A$ and $F_B$ of the supports. The lengths of the arrows are to scale.
:::

The equations of @ex:beam-two-loads are linear in the unknowns, as are all the equations of statics when the geometry is fixed. With more bodies and more supports, they form a system of linear equations, which the methods of math3:A1, Chapter 2 solve.

Now let one load move. A plank of $\qty{4.0}{m}$ and $\qty{30}{kg}$ rests on two supports at $\qty{0.50}{m}$ and $\qty{3.00}{m}$ from its left end, so that $\qty{1.00}{m}$ of it sticks out on the right. A person of $\qty{60}{kg}$ walks along it. The torques about each support give each force as a linear function of the position $x$ of the person, as @fig:beam-two-supports shows. As the person walks past the right support, the force of the left support falls. It reaches zero at
$$ x = \qty{3.00}{m} + \frac{\qty{30}{kg}}{\qty{60}{kg}} \times \qty{1.00}{m} = \qty{3.50}{m} . $$
At this point the torques of the person and of the plank about the right support cancel. The weight of the plank acts at its middle, $\qty{1.00}{m}$ to the left of that support, and the person is $x - \qty{3.00}{m}$ to the right of it. Beyond that point the left support would have to pull down, and it cannot. The plank tips about the right support, and the person falls with it, $\qty{0.50}{m}$ before the end.

::: figure fig:beam-two-supports {fig=m1-10-beam-two-supports width=1 interactive=beam-two-supports}
A plank of $\qty{30}{kg}$ on two supports, with a person of $\qty{60}{kg}$ at the position $x$. (a) The plank, with the person at three positions. (b) The forces $F_A$ and $F_B$ of the supports against $x$. They are straight lines that add up to the constant $\qty{883}{N}$. $F_A$ reaches zero at $x = \qty{3.50}{m}$, where the plank starts to tip. On the site you drag the person along the plank and watch the two forces; past $\qty{3.50}{m}$ the plank tips.
:::

## The cantilever

A beam held at one end only is a [cantilever]{.idx}: a balcony, a shelf on a wall, a diving board. If a single support held the end at one point, the beam would turn about that point and fall. So a cantilever needs a holder that gives a torque too. A diving board does this with two supports close together: a bolt at the end, which pulls down, and a support a little farther out, which pushes up.

::: example ex:diving-board (The forces on a diving board)
A uniform diving board is $\qty{4.0}{m}$ long and has a mass of $\qty{30}{kg}$. A bolt holds its back end down, and a support $\qty{1.2}{m}$ from the back end holds it up. A diver of $\qty{60}{kg}$ stands at the front end, as in @fig:cantilever (a). Find the forces of the bolt and of the support.

*Solution.* Take the torques about the support, where the unknown upward force acts. The bolt is $\qty{1.2}{m}$ behind it, the middle of the board $\qty{0.8}{m}$ in front and the diver $\qty{2.8}{m}$ in front. Let $F_b$ be the downward force of the bolt:
$$ F_b \times \qty{1.2}{m} = (60 \times 2.8 + 30 \times 0.8)\,\mathrm{kg\,m} \times g , $$
so $F_b = \qty{160}{kg} \times \const{g} = \qty{1.57}{kN}$, down. The force equation gives the support: $F_s = F_b + \qty{90}{kg} \times \const{g} = \qty{250}{kg} \times \const{g} = \qty{2.45}{kN}$, up.

*Check.* The support carries $\qty{2.45}{kN}$, nearly three times the weight of the diver and the board, $\qty{0.88}{kN}$. This is the price of a short lever arm $\qty{1.2}{m}$ against a long one $\qty{2.8}{m}$.
:::

::: figure fig:cantilever {fig=m1-10-cantilever width=1}
(a) A diving board with a bolt at its back end and a support $\qty{1.2}{m}$ in front of it. The bolt pulls down with $\qty{1.57}{kN}$ and the support pushes up with $\qty{2.45}{kN}$. (b) A light beam built into a wall, with a load $W$ at its end, $\qty{1.8}{m}$ from the face of the wall, and $\qty{0.6}{m}$ of the beam inside the wall. The wall pushes up with $4W$ near its face and down with $3W$ on the inner end. Together these give an upward force $W$ and a torque that balances the torque of the load. The arrows are to scale in each panel.
:::

A beam built into a wall works the same way, as @fig:cantilever (b) shows. The wall pushes up near the outer face, and down on the end of the beam far inside. Together these forces give an upward force equal to the load and a torque that balances the torque of the load. The farther out the load, the larger this torque, and the harder the beam presses on the wall.

## The forearm

Hold a heavy bag with your [forearm]{.idx} level, and feel the front of your upper arm: the [biceps]{.idx} muscle is hard. Your forearm is a lever like (c) in @fig:lever-law, with the elbow as the fulcrum. The muscle pulls up on it a few centimetres from the elbow, and the load in the hand is far out. So the muscle must pull much harder than the weight of the load.

::: example ex:biceps (The force of the biceps)
You hold a load of $\qty{5.0}{kg}$ in your hand, with the forearm level and the upper arm vertical, as in @fig:forearm. Take typical values for an adult. The biceps pulls straight up at $\qty{4.0}{cm}$ from the joint of the elbow, and the load is $\qty{33}{cm}$ from the elbow. The forearm and the hand have a mass of $\qty{1.5}{kg}$, with their centre of gravity $\qty{17}{cm}$ from the elbow. Find the force of the biceps and the force of the upper arm on the forearm at the elbow.

*Estimate.* The lever arms are in the ratio $33/4.0 \approx 8$, so the muscle pulls with about eight times the weight of the load, $8 \times \qty{49}{N} \approx \qty{400}{N}$, plus a little for the forearm.

*Solution.* Take the torques about the elbow, where the unknown joint force acts:
$$ F_m \times \qty{0.040}{m} = \qty{5.0}{kg} \times \const{g} \times \qty{0.33}{m} + \qty{1.5}{kg} \times \const{g} \times \qty{0.17}{m} = \qty{16.19}{N m} + \qty{2.50}{N m} , $$
so $F_m = \qty{467}{N}$. The load by itself would need $\qty{405}{N}$, $8.25$ times its weight; the forearm adds $\qty{62}{N}$. The force equation gives the joint force: $F_e = F_m - (\qty{5.0}{kg} + \qty{1.5}{kg}) \times \const{g} = \qty{403}{N}$. It is positive, so with $F_e$ drawn downward in the diagram, the upper arm presses down on the forearm at the elbow with $\qty{403}{N}$.

*Check.* The torques about the point where the biceps acts: $F_e \times \qty{0.040}{m} = \qty{16.1}{N m}$, and the load and the forearm give $\qty{49.05}{N} \times \qty{0.29}{m} + \qty{14.72}{N} \times \qty{0.13}{m} = \qty{16.1}{N m}$ the other way.
:::

::: figure fig:forearm {fig=m1-10-forearm width=1}
(a) The bones of the arm, the biceps and a load in the hand, with the forearm level. (b) The free-body diagram of the forearm and the hand. The muscle pulls up with $F_m$ at $\qty{4.0}{cm}$ from the elbow, and the joint force $F_e$ acts at the elbow. The weight of the forearm acts at $\qty{17}{cm}$, and the weight of the load at $\qty{33}{cm}$. The arrows are to scale; the muscle force is more than nine times the weight of the load.
:::

A muscle that pulls near the joint is weak for holding a load, but it moves the hand eight times as far and as fast as it shortens. Animals that run or throw use this trade. The large joint force is one reason why the cartilage of the elbow and of the knee wears out with age.

## A frame of triangles

Look up at the roof of a railway station or at the arm of a crane, and you see straight bars that form triangles. Such a frame of straight members, joined at their ends, is a [truss]{.idx}. In a simple model each joint is a pin that cannot give a torque, and the loads act only at the joints. Then each member has forces only at its two ends. For the member to be at rest, these must be equal, opposite and along the member. So each member is in tension or in compression along its length. The equilibrium of each joint as a point then gives the forces in the members.

::: example ex:roof-truss (The forces in a roof truss)
Two rafters of a roof meet at the top at $30^\circ$ to the horizontal, and a level tie joins their lower ends, as in @fig:truss. The truss rests on two walls under its lower corners. A load of $\qty{2.0}{kN}$ acts at the top joint. Ignore the weight of the members. Find the force in each rafter and in the tie.

*Solution.* By symmetry each wall pushes up with $\qty{1.0}{kN}$. At the top joint three forces act: the load down, and the push of each rafter along it. Each rafter pushes up along its length with the force $F_C$, at $30^\circ$ to the horizontal. The horizontal parts cancel, and the vertical parts hold the load: $2F_C\sin 30^\circ - \qty{2.0}{kN} = 0$, so $F_C = \qty{2.0}{kN}/(2\sin 30^\circ) = \qty{2.0}{kN}$, a compression. At a lower corner the rafter pushes down and out along its length with $F_C$, the wall pushes up with $\qty{1.0}{kN}$, and the tie pulls inward with its tension $F_T$. The horizontal forces give $F_T = F_C\cos 30^\circ = \qty{2.0}{kN} \times \cos 30^\circ = \qty{1.73}{kN}$, and the vertical forces give $F_C\sin 30^\circ = \qty{1.0}{kN}$, which agrees with the force of the wall.

*Check.* A flatter roof needs larger forces: with $\sin\theta$ in the denominator, $F_C = \qty{1.0}{kN}/\sin\theta$ grows without bound as the angle $\theta$ goes to zero. The tie keeps the feet of the rafters from spreading and pushing the walls apart.
:::

::: figure fig:truss {fig=m1-10-truss width=1}
(a) A roof truss of two rafters and a tie, with a load at the top and the forces of the walls at the lower corners. (b) The forces on the top joint: the load and the pushes $F_C$ of the two rafters, which add to zero. (c) The forces on the left lower corner: the push $F_C$ of the rafter, the force of the wall and the pull $F_T$ of the tie. Each closed triangle of arrows is the sum zero, drawn to scale.
:::

## A table with four legs

A table with three legs stands firm on any floor, and its three leg forces follow from the three equations: the vertical forces, and the torques about two horizontal axes. A table with four legs often rocks, and even when it stands on all four, the equations do not fix the four forces. For a load $W$ at the centre of a square table, equal forces $W/4$ on each leg satisfy the three equations. So do $W/2$ on two opposite legs and nothing on the other two, as @fig:four-leg-table shows, and so does every mix of the two.

::: definition def:statically-indeterminate (Statically indeterminate)
A body is **statically indeterminate** when its supports give more unknown forces than the equations of equilibrium can fix.
:::

The forces of a statically indeterminate body are still fixed in nature, by something the rigid model leaves out: the small changes of shape. Each leg is a stiff spring, and its force is its stiffness times the amount by which it is squeezed. A leg that is a tenth of a millimetre shorter than the others carries less, and a floor that is not flat changes the share. To find the forces, you add the equations of the deformation, which Volume M7, Continuum Mechanics and Elasticity, gives. Engineers often prefer indeterminate structures, because if one support fails the others can carry the load.

::: figure fig:four-leg-table {fig=m1-10-four-leg-table width=1}
A square table with a load $W$ at its centre, seen from above, with the force of each leg. (a) Each leg carries $W/4$. (b) Two opposite legs carry $W/2$ each and the other two carry nothing. Both sets of forces satisfy all three equations of equilibrium. Only the small changes of shape of the legs and the floor decide between them.
:::

The model of a leg as a spring holds only for small changes of shape. @fig:stress-strain shows how a bar of steel responds when you pull on it. The force divided by the area of the bar is the stress, and the change of length divided by the length is the strain. At first the stress grows in proportion to the strain, as for a spring. Beyond the yield point the bar stretches without much more force and does not come back to its length. Engineers keep the stress in each member of a structure well below the yield point.

::: figure fig:stress-strain {fig=m1-10-stress-strain width=1}
A sketch of the stress against the strain for a bar of mild steel that you pull, with typical values. The first part is a straight line of slope $\qty{200}{GPa}$, the elastic part, where the bar comes back to its length. At the yield point, near $\qty{250}{MPa}$, the bar starts to flow; it then hardens to the largest stress, near $\qty{400}{MPa}$, narrows and breaks. The elastic part is so steep that it is drawn on a stretched scale in the small panel.
:::

::: check chk:levers-and-beams
1. A see-saw has its pivot at the middle. A child of $\qty{20}{kg}$ sits $\qty{1.5}{m}$ from the pivot. Where must a child of $\qty{30}{kg}$ sit to balance?
2. In @ex:biceps, what happens to the force of the biceps if you hold the load with the forearm at $30^\circ$ below the level, with the muscle still parallel to the upper arm? Answer without numbers.
3. In @fig:beam-two-supports, what is the force of each support when the person stands at the right support?
4. A shelf rests on three brackets. Is it statically determinate for vertical loads? Explain.
:::
