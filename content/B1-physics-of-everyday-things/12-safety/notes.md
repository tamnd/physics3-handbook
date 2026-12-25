---
title: Notes
---

## History

::: note {for=history}
**Versace and the head injury criterion.** In the 1960s the risk to a head in a crash was scored by the severity index of Charles Gadd. That index is the integral of the acceleration to the power 2.5 over the whole pulse. In 1971 John Versace reviewed that index at the Stapp Car Crash Conference. He proposed to look instead for the window of the pulse that does the most harm, with its mean acceleration to the power 2.5 [@versace1971]. That is the form of @eq:saf-hic that crash tests use today.

**Green and the time to brake.** In 2000 Marc Green reviewed the studies of the time from the sight of a danger to the touch of the brake. He found that what the driver expects changes the time by a factor of about two, from 0.7 to $\qty{1.5}{s}$ [@green2000].

**The European helmet test.** The European standard for bicycle helmets, EN 1078, was first published in 1997. It drops a helmet on a headform onto a flat anvil at $\qty{5.42}{m/s}$ and onto a kerb at $\qty{4.57}{m/s}$. It fails the helmet if the headform passes 250 $g$ [@en1078]. These are the numbers of @sec:saf-helmets.

**The helmet law in Viet Nam.** On 15 December 2007 Viet Nam made helmets compulsory for every rider and passenger of a motorbike. Passmore and colleagues compared three months before and after the law in 20 hospitals. Among the injured on the roads, the risk of a head injury fell by about $16\,\%$ and the risk of death by about $18\,\%$ [@passmore2010].
:::

## Sources and further reading

- **The crash test.** The report of NHTSA test 10146 gives the speeds, the crush of the car and the readings of the dummies [@mga2017camry]. It has photographs of the car before and after. The data sets `nhtsa-crash-pulse` and `nhtsa-occupant` hold the measured accelerations used in this chapter [@nhtsa10146].
- **Reaction times.** Green explains why reaction times from different studies disagree. He shows how expectation, the place of the danger and the age of the driver change them [@green2000].
- **Tyres and brakes.** Wong, *Theory of Ground Vehicles*, treats the friction of tyres on dry and wet roads and the braking of real vehicles [@wong2008].
- **Helmet foam.** Mills and Gilchrist study how the foam of a bicycle helmet crushes, and how thick it must be [@mills2003].
- **Do helmets work?** The Cochrane review of Liu and colleagues pools the studies of motorbike helmets and crashes [@liu2008].

## Model limits

- **The stopping distance.** @eq:saf-stopping takes a fixed reaction time and a constant deceleration from the first touch of the brake. Real brakes take a fraction of a second to build up. The friction of a tyre changes with the speed, the load and the water on the road. The values of $\mu$ are typical, not measured for one car.
- **The mean deceleration.** @eq:saf-mean-decel gives the mean over the distance, which is not the mean over the time and is less than the peak. In the Camry test the three numbers were 17.3, 21.9 and 42 $g$.
- **The spring front.** Real steel folds at a more even force than a spring, and part of the crush springs back. The spring model gets the time of the Camry crash right and the peak within a fifth, but not the shape of the pulse.
- **The person in the car.** The unbelted driver of @sec:saf-crumple-zones is a model with a gap of $\qty{0.5}{m}$ and a stop over $\qty{10}{cm}$. The belted chest is measured, but the split of the force between the belt and the airbag is not.
- **The liner.** The liner is modelled as a constant force or as a spring, and the head as a rigid mass on its own. A real head sits on a neck, the scalp is soft, and the foam stiffens near the end of its crush.
- **The head injury criterion.** @eq:saf-hic uses only the size of the linear acceleration of the head. A turn of the head does not enter it, and neither does the direction of the hit.

## Uses today

- **Speed limits.** Limits of $\qty{30}{km/h}$ near schools and homes come from two results of this chapter. The stopping distance grows as the square of the speed, and a slightly faster car still hits at high speed.
- **Two-second gaps.** The Highway Code of Great Britain asks drivers on fast roads to stay at least two seconds behind the car in front [@dft-highway-code].
- **Crash ratings.** Programmes of crash tests in many countries rate new cars from tests like NHTSA test 10146. They use the HIC and the chest readings of the dummies.
- **Anti-lock brakes.** They keep the wheels turning while the car brakes, so the tyre grips with static friction and the driver can still steer.
- **Helmets.** Bicycle and motorbike helmets both use a hard shell over a foam liner that crushes, tested by drops onto anvils.

## Talk about it

- Why does the Highway Code give a gap in seconds and not in metres?
- A friend says a heavy car needs longer to stop. When is that true, and when not?
- Why is a car with a stiff, strong front not the safest car to be in?
- A helmet that has been dropped onto a hard floor looks whole. Would you still use it?
- Why do crash tests use dummies with accelerometers instead of a number measured on the car?
- Why does the HIC use a power of 2.5 and not the peak by itself?

## Where it goes

A car, a body and a head are stopped by the same rule. The kinetic energy must be taken away by a force over a distance, so a longer distance means a smaller force. The reaction time and the friction of the road set the distance a car needs to stop. The crumple zone, the belt and the airbag set the distance over which a car and a body stop in a crash. The foam of a helmet sets the distance for a head. The head injury criterion turns the measured pulse into one number for the risk. The impulse and the work come from M1, where the crash pulse first appears in @lab:crash-pulse. The chapter on traffic in Volume B13 uses the reaction time and the gap between cars again, in its models of traffic jams.
