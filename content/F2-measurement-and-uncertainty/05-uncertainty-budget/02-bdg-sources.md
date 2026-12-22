---
title: Finding the sources
---

A budget can only hold the sources that you thought of. The GUM lists the usual ones: an incomplete definition of the measurand and the way you realise it, the conditions of the surroundings, the reading of an instrument by a person, and its resolution. It adds the values of standards and constants, the approximations of the method, and the scatter of repeated readings [@jcgm2008gum]. To check that none is missing, draw them.

## The cause-and-effect diagram

A cause-and-effect diagram has the result at the head of a spine, and one branch for each family of causes (@fig:bdg-fishbone). Its shape gives it its other name, the fishbone diagram. Five families cover most measurements:

- *the instrument*: its resolution, its calibration or its class, its clock;
- *the method*: the model and its approximations, the way the readings are taken;
- *the object*: what is measured, and how well it fits the model;
- *the surroundings*: the temperature, the air, vibration, light;
- *the person*: the reading of scales, the choice of where to set a mark.

On each branch, write every cause that you can name, then ask of each one how large it could be. For the phone pendulum the diagram has eighteen causes.

::: figure fig:bdg-fishbone {fig=f2-05-fishbone width=1}
A cause-and-effect diagram of the phone pendulum. The spine ends at $g$. Five branches carry the causes. The instrument: the class of the tape, the reading of the tape, the clock, the sampling of the gyroscope. The method: the amplitude, the size of the phone, the air, the pivot, the damping. The object: the centre of mass, the shape of the phone, the mass of the thread, the stretch of the thread. The surroundings: the temperature of the tape, draughts, the tides. The person: the reading of the ends of the thread, the release of the swing.
:::

## Four ways to deal with a source

Every cause on the diagram ends in one of four places.

*It enters the model.* The amplitude, the size of the phone and the air change $g$ by parts in 1000, so they are inputs of @eq:bdg-pendulum-model. Others enter as terms of the uncertainty of an input: the class and the reading of the tape belong to $u(\ell)$, and the clock and the sampling to $u(T)$.

*The method removes it.* The weight of the phone stretches the thread, but if you read $\ell$ while the phone hangs, the stretch is in the reading. A thread tied round a hook pivots somewhere on the curve of the hook; a thread pinched under a heavy book at a sharp edge pivots at the edge.

*It is evaluated and found small.* The thread of the lab has a mass near 0.07 g, against 190 g for the phone in its bag. Including it would lower $g$ by 0.0007 m/s², a twenty-eighth of the final combined uncertainty of @sec:bdg-pendulum-lab. A steel tape 5 K warmer than 20 °C reads $\ell$ short by 0.006 percent, which moves $g$ by 0.0005 m/s². Damping by the air lengthens the period by about a part in $10^6$, and the tides change $g$ by up to about 3 parts in $10^7$.

*It cannot be evaluated yet.* A phone that twists on its thread, or swings in an ellipse, changes the period by an amount that this chapter cannot compute. Such a source is a reason to change the method, not to leave it out. Release the phone from rest in one plane, watch the swing, and start again if it twists.

How small is small? Squares add (@sec:bdg-combining), so a term a fifth of the combined standard uncertainty raises it by 2 percent, and a term a tenth of it by 0.5 percent. A source shown to be below a tenth of $u_\mathrm{c}$ can stay out of the model. Its number goes into the record, so that a reader can check the choice. The thread and the tape temperature pass this test; the tides pass it by a factor of more than 500.

The list on the diagram is never complete. A budget states what was considered, so that a missing source can be found later. The history of the constants, in Chapter 12, is largely a history of sources that nobody had drawn.

::: check chk:bdg-sources
1. Sort the causes "the clock of the phone", "the position of the centre of mass" and "the release of the swing" into the five families of @fig:bdg-fishbone.
2. Why does the stretch of the thread not need an input of its own in @eq:bdg-pendulum-model?
3. A source changes a result by a quarter of its combined standard uncertainty. By what percentage does including it raise $u_\mathrm{c}$?
:::
