---
title: Ropes and tension
---

Ropes, cords, cables and strings pass a pull from one place to another. A rope hangs a lamp from a ceiling, lifts a bucket over a pulley and drags a box along a floor. This section finds the size of that pull, first along a rope at rest and then for bodies that the rope speeds up.

## The pull of a rope

A rope pulls because it is stretched. Under a load it gets a little longer, as a stiff spring would (@sec:spr-hooke), and it pulls back on whatever holds its ends. The pull of a stretched rope on a body at its end is the **tension** in the rope. Its symbol is $F_T$, and its unit is the newton. Each part of the rope also pulls on the parts next to it with the tension.

A rope can only pull. It cannot push: try to push a box with a rope, and the rope goes slack. The pull of a rope on a body points along the rope, away from the body. In a free-body diagram it starts at the point where the rope is tied. In @ex:trd-lamp, a cord holds up a lamp of \qty{12}{N} with a tension of \qty{12}{N}.

## The same at each point

Two people pull on the ends of a rope in a tug of war, each with \qty{200}{N}, and nobody moves. Cut the rope at three places and join each cut with a forcemeter, @fig:spr-tug. What do the three forcemeters read? Many people guess \qty{400}{N} for the middle one, or a larger reading near the stronger end. In fact all three read \qty{200}{N}.

::: figure fig:spr-tug {fig=s14-12-tug width=1}
A tug of war at rest. Each person pulls on an end of the rope. Three forcemeters sit in the rope: near the left end, in the middle and near the right end. Look at the three readings and at the pull on each hand.
:::

Look at one short piece of the rope. Two forces act on it along the rope: the pull of the part on its left and the pull of the part on its right. By the second law (@law:snd-second-law), the net force on the piece is its mass times its acceleration. A light rope has a tiny mass, so the net force on each piece is almost zero, and the two pulls are equal. This holds even when the rope speeds up, as long as its mass is small next to the bodies that it pulls.

So a light rope has the same tension at each point along its length [@ling2016, Section 5.6]. It pulls on the body at each end with this tension. In @fig:spr-tug the tension is \qty{200}{N}, and the rope pulls each person toward the middle with \qty{200}{N}. A heavy rope is different. A long rope that hangs down a cliff must hold up its own lower part, so its tension is largest at the top.

## A rope over a pulley

A pulley is a wheel with a groove for a rope, and it turns on an axle. A rope over a pulley changes the direction of its pull. A person who stands on the ground can pull down on one end of the rope, and the other end lifts a bucket, @fig:spr-pulley.

::: figure fig:spr-pulley {fig=s14-12-pulley width=1}
(a) A bucket of \qty{5.0}{kg} hangs at rest from a rope over a pulley, and a person holds the other end. (b) The free-body diagram of the bucket. (c) The free-body diagram of the pulley. Look at the two pulls of the rope on the pulley and at the pull of its support.
:::

The bucket hangs at rest, so the tension in the rope that holds it equals its weight, $mg = \qty{49}{N}$. A light smooth pulley turns the rope without a change in its tension. "Light" means that the pulley needs almost no force to start it turning, and "smooth" means that its axle has almost no friction. The person must then pull down with \qty{49}{N}, and the tension is \qty{49}{N} on both sides of the pulley.

What holds the pulley up? The pulley itself feels two pulls of the rope, each of \qty{49}{N}. When the two parts of the rope hang straight down, both pulls point down. The pulley is at rest, so its support must pull it up with \qty{98}{N}, twice the tension. A rope over a pulley does not pull twice as hard on the bucket, but its two parts pull on the pulley with twice the tension. Chapter 13 joins two bodies with a rope over a pulley, and uses these rules to find how fast they move.

## A rope that pulls a box

A rope also passes on a pull that speeds a body up. Then the tension comes from the second law, with a free-body diagram of the body, as in @sec:snd-method.

::: example ex:spr-box (A rope pulls a box)
A light rope pulls a box of \qty{5.0}{kg} along a smooth, level floor, and the rope is level. The box speeds up with the acceleration \qty{2.0}{m/s^2}, @fig:spr-box. Find the tension in the rope.

Inputs: $m = \qty{5.0}{kg}$, $a = \qty{2.0}{m/s^2}$, $g = \const{g}$. The floor is smooth, so there is no friction, and the air drag is too small to count.

Estimate: the rope gives a mass of \qty{5}{kg} an acceleration of \qty{2}{m/s^2}, so the force is about $5 \times 2$ newtons, near \qty{10}{N}.

Three forces act on the box: its weight $mg = \qty{49}{N}$ down, the normal force of the floor up, and the pull of the rope forward. The box does not move up or down, so the normal force equals the weight, \qty{49}{N}. The only force along the floor is the pull of the rope, so it is the net force. By @eq:snd-second-law,
$$ F_T = m a = \qty{5.0}{kg} \times \qty{2.0}{m/s^2} = \qty{10}{N} . $$

Units: $\mathrm{kg} \times \mathrm{m/s^2}$ is the newton.

Check: the light rope has the same tension at each point, so it also pulls back on the hand with \qty{10}{N}. The tension is much smaller than the weight, because the rope pulls along a smooth floor and does not lift the box.
:::

::: figure fig:spr-box {fig=s14-12-box width=1}
(a) A hand pulls a box along a smooth, level floor with a light rope. (b) The free-body diagram of the box, with the forces to one scale. Look at which force is not balanced by a force in the opposite direction.
:::

## A lamp on two ropes

A lamp of \qty{12}{N} hung from one cord needs a tension of \qty{12}{N}. Hang the same lamp from two equal ropes that run up to two hooks, @fig:spr-lamp (a). Each rope now holds up half the weight, but the ropes slope, and the tension in each one is larger than half the weight. How much larger is it? A scale drawing finds it with no new mathematics.

The lamp is at rest, so the three forces on it add to zero: the weight and the pulls of the two ropes. Drawn head to tail, three forces that add to zero close a triangle, as the three pulls on the ring of @fig:inr-ring did. @fig:spr-lamp (b) shows the method.

::: example ex:spr-lamp (A lamp on two ropes)
A lamp of weight $F_g = \qty{12}{N}$ hangs at rest from two equal light ropes. Each rope is $L = \qty{0.50}{m}$ long. From the lamp it rises $h = \qty{0.30}{m}$ and runs \qty{0.40}{m} sideways to its hook. Find the tension in each rope with a scale drawing.

Inputs: $F_g = \qty{12}{N}$, $L = \qty{0.50}{m}$, $h = \qty{0.30}{m}$, and the run \qty{0.40}{m}.

Estimate: each rope holds half the weight, \qty{6}{N}, but it pulls on a slope, so its tension is more than \qty{6}{N}.

Choose a scale of \qty{1}{cm} for \qty{2}{N}. Draw the weight as an arrow \qty{6.0}{cm} long, straight down. From its tip, draw a line along the right-hand rope: \qty{3}{cm} up for each \qty{4}{cm} to the right. From the tail of the weight, draw a line parallel to the left-hand rope. The two lines meet, and they close the triangle. Measure the two new sides: each is \qty{5.0}{cm} long, so
$$ F_T = 5.0 \times \qty{2}{N} = \qty{10}{N} . $$

Units: the drawing turns centimetres into newtons by the scale.

Check: each pull, with its vertical and sideways parts, makes a triangle of the same shape as a rope with its rise and its run. The vertical part of each pull, $F_T h/L = \qty{6.0}{N}$, is half the weight, as it must be.
:::

::: figure fig:spr-lamp {fig=s14-12-lamp width=1}
(a) A lamp hangs from two equal ropes, each with its rise and its run. (b) The scale drawing on squared paper, one square of \qty{1}{cm} for \qty{2}{N}. The weight and the two pulls of the ropes, drawn head to tail, close a triangle. Compare the slope of each pull in (b) with the slope of its rope in (a).
:::

Each pull points along its own rope. So the pull with its two parts makes a triangle of the same shape as the rope with its rise and its run. As in @sec:frc-slope-parts, the ratio of matching sides is the same, so the vertical part of each pull is $F_T h / L$. The two ropes hold the weight between them, $2 F_T h/L = F_g$, and so
$$ F_T = \frac{F_g L}{2 h} . $$ {#eq:spr-two-ropes}

The flatter the ropes, the smaller $h$ and the larger the tension. If the same ropes rise only \qty{0.10}{m}, the tension grows to \qty{30}{N}, more than the weight of the lamp. A washing line pulled almost straight has a large tension for this reason. No pull can make it straight under a load, because then $h$ would be zero and the tension would have no limit.

::: check chk:spr-tension
1. Two dogs pull on the ends of a light rope, each with \qty{150}{N}, and the rope stays at rest. What does a forcemeter in the middle of the rope read?
2. A bag of \qty{2.0}{kg} hangs at rest from a light rope over a light smooth pulley, and you hold the other end. Both parts of the rope hang straight down. With what force do you pull, and with what force does the support pull up on the pulley?
3. A light rope pulls a trolley of \qty{4.0}{kg} along a smooth, level floor with the acceleration \qty{1.5}{m/s^2}. Find the tension.
4. A lamp of \qty{20}{N} hangs from two equal ropes. Each rope is \qty{1.0}{m} long and rises \qty{0.50}{m}. Find the tension in each rope.
5. Why can a rope pull on a box but not push it?
:::
