---
title: Notes
---

## History

::: note {for=history}
**A lecture on size.** Archibald Vivian Hill shared the Nobel Prize in physiology or medicine of 1922 for his work on the heat and the work of muscles. In 1949 he gave a lecture at the Royal Institution in London on the sizes of animals, printed in 1950 [@hill1950]. He argued that similar animals of different sizes should jump to about the same height and run at about the same top speed. His reason was that each kilogram of muscle gives about the same work in one contraction. @sec:jmp-scaling follows his argument for the jump.

**The flop.** In the 1960s most high jumpers went over the bar face down, in the straddle. Dick Fosbury, an American student, went over head first and on his back instead. He won the high jump of the 1968 Olympic Games in Mexico City in this style, and within a few years most high jumpers used it. @fig:jmp-fosbury shows why the arch helps.
:::

## Sources and further reading

- **The standing jump.** Linthorne gives a clear account of the force record of a standing jump, the impulse, the take-off speed and the errors of the flight time, written for students of physics [@linthorne2001b]. The model record of @fig:jmp-opening has the shape of his records.
- **The power of a jump.** Sayers and his colleagues give the fit of @eq:jmp-sayers and compare it with older equations for the peak power from the height of a jump [@sayers1999]. Read their paper for the group of people that the fit holds for.
- **Running fast.** Weyand and his colleagues measured the forces, the contact times and the swing times of 33 runners, from slow to fast, at the top speed of each [@weyand2000]. Their later paper compares running with hopping on one leg at top speed, and gives the data of @sec:jmp-running [@weyand2010].
- **Legs as springs.** Blickhan worked out the spring-mass model for running and hopping [@blickhan1989]. McMahon and Cheng found how the leg stiffness and the vertical stiffness change with the speed [@mcmahon1990]. Morin and his colleagues give the method of @eq:jmp-fmax and @eq:jmp-drop and test it against a force plate [@morin2005].
- **Size and the jump.** Hill's lecture is short and has almost no mathematics [@hill1950]. McMahon and Bonner wrote a book on the rules of size in living things [@mcmahon1983]. Bennet-Clark and Lucey measured the jump of the rabbit flea and found its elastic store [@bennetclark1967]. Bennet-Clark did the same for the locust [@bennetclark1975], and Burrows measured the froghopper [@burrows2003]. Burrows gives a short history of the study of the flea jump [@burrows2009]. The world records come from the record book of the world body of athletics [@hymans2015].
- **The lab.** Staacks and his colleagues describe the app phyphox and how it reads the sensors of a phone [@staacks2018].

## Model limits

- **The flight time.** @eq:jmp-height-flight needs the centre of mass at the same height at take-off and at landing, and no work by the air. A landing with bent knees breaks the first condition and gives a height that is too large.
- **The fit of Sayers.** @eq:jmp-sayers is a fit to 108 young adults, not a law of physics. It holds for people like those in the study, with the height from the jump-and-reach test, and it gives the peak power, not the mean power.
- **The step balance.** @eq:jmp-step-force needs a steady speed on level ground, with each step like the last. The model runner of @mod:jmp-runner also keeps the contact length $L_\mathrm{c}$ and the swing time $t_\mathrm{sw}$ fixed. Real runners change $L_\mathrm{c}$ with the speed, so the model overstates the rise of the force.
- **The spring leg.** The spring-mass model has a massless linear spring with no losses. A real leg loses energy in each contact, and the muscles must give it back. The half period $\pi\sqrt{m/k}$ is the contact time only when the peak force is many times the weight. For a hop or a run, @eq:jmp-contact-exact is needed. The method of @eq:jmp-fmax and @eq:jmp-drop needs a contact that is symmetric and close to a half sine.
- **Size.** @eq:jmp-height-size assumes the same work $w$ per kilogram of muscle and the same muscle fraction $\phi$ at all sizes, and no air. It fails at the small end, where the air takes a large part of the height and muscles cannot give the power of a push that short. It also fails at the large end, where the stress in the bones limits the force.

## Uses today

- **Jump tests.** Coaches and doctors of sport measure jumps on force plates, on contact mats and with phones. A drop in the height of a standing jump from one week to the next can show that an athlete is tired or not yet healed after an injury.
- **Running blades.** Runners who have lost a leg below the knee can run on a blade of carbon fibre. The blade acts as the spring of @sec:jmp-legs-as-springs, and its stiffness is chosen for the mass of the runner and the speed.
- **Shoes and tracks.** Makers of running shoes and of tracks measure how the shoe or the surface stores and gives back energy in each contact.
- **Robots that run.** Legged robots that hop and run often use springs in their legs and a controller built on the spring-mass model.

## Talk about it

1. A friend says that a basketball player who can jump high must also be a fast sprinter. Which quantities of this chapter would you measure to test this claim?
2. A runner on the Moon has the same legs and the same swing time as on the Earth. Would the top speed be larger or smaller? Which parts of @eq:jmp-top-speed change, and which conditions of @mod:jmp-runner might fail?
3. A cat jumps onto a table far above its head, but a person cannot jump onto a roof. What does @eq:jmp-height-size predict for the two? Which quantity of the model must be larger for the cat?

Show a friend: let your friend jump on the spot as high as they can, with a phone in a pouch at the waist and phyphox running. Show the record and point out the still part, the dip, the push and the flight, as in @fig:jmp-opening.

## Where it goes

The spring of @sec:jmp-legs-as-springs comes back in chapter 3, where a ball squashes on the ground and springs back. There the spring has a damper, and the energy lost in the contact sets how high the ball bounces. Chapter 4 asks where the work of the muscles comes from: the food, the oxygen and the heat that the body must lose when it runs. M2 treats the mass on a spring in full, and its half period $\pi\sqrt{m/k}$ is the time of a contact in this chapter. The step balance of @eq:jmp-step-force uses only the impulse, so it holds for any runner and any hopper, from a person to a kangaroo.
