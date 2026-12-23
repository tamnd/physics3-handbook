---
title: Estimation with physics
---

::: figure fig:phe-opening {fig=f1-11-opening width=1}
The tallest mountain of five bodies of the solar system, drawn to one scale of height, from base to peak. The blue band on the Earth is the sea, over the lower 6 km of Mauna Kea. Under each mountain is the gravity at the surface of its body. The widths are not to scale.
:::

Mount Everest stands 8.8 km above the sea, and Mauna Kea rises 10.2 km from the floor of the ocean. Olympus Mons on Mars rises about 22 km from its base. @fig:phe-opening puts the tallest mountains of five bodies side by side. The two tallest stand on Mars and Io, where gravity is less than half of ours. But the Moon has weaker gravity still, and its tallest mountain is lower than that of the Earth. Drops of water on a table show a limit of the same kind: small drops stay round, but large ones spread into flat puddles. Does gravity set the height of the tallest mountain, and why then does the Moon not have it?

Each answer comes from a balance of two effects, and each balance gives a size. A mountain is as high as its rock can carry. A drop is round while its surface tension is stronger than its weight. An atom is as small as quantum physics lets the electron be. In each case you write down the two effects, set them equal, and solve for the size. The result has the right order of magnitude, and often it is good to a factor of two. The physicist Victor Weisskopf found in this way the size of atoms, the energy of a solid and the height of mountains [@weisskopf1975].

This chapter puts the tools of the volume to work on real physics. You use the orders of magnitude of Chapter 2, the groups of Chapter 5 and the scaling laws of Chapter 7. The surface tension and the capillary length come from B1, and the uncertainty principle from Chapter 2. Math 3.0 gives inequalities and bounds, and power functions, in math3:N1.

## Goals

After this chapter you can:

- use the capillary length to say when surface tension or gravity wins, for drops, insects and puddles, and compute the Bond number;
- estimate the highest mountain on a planet from the strength of rock and the surface gravity, and test $h \propto 1/g$ on the planets;
- estimate the spacing of atoms, the density and the stiffness of a solid from the constants of physics, by Weisskopf's method;
- estimate the energy in food, a battery, a car and the Sun, and compare them on one ladder;
- weigh drops from a dropper and compare their mass with the estimate from the capillary length.

## Are you ready?

This chapter uses pressure, the force of surface tension and the uncertainty principle. Try the questions. If an answer is wrong, read @sec:oom-natural-scales again, and the chapter of B1 on water at small scales.

::: check chk:phe-ready
1. A column of water is 10 m high. Find the pressure at its base, above the pressure of the air, with $g = \qty{9.8}{m/s^2}$.
2. A soap film pulls on a wire 5 cm long with a force of 3 mN. The film has two surfaces. Find its surface tension.
3. An electron is held in a region of 0.1 nm. Find the order of magnitude of its momentum from $p \approx \hbar/r$.
:::

## Predict

A drop of water hangs from a dropper with a tip 2 mm wide and then falls. Guess its mass: about 0.5 mg, about 50 mg or about 5 g? @sec:phe-capillary gives the answer.
