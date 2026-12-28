---
title: Notes
---

## History

::: note {for=history}
The computation of 1757 and 1758 split the work among three people. Lalande and Nicole-Reine Lepaute computed the positions of Jupiter and Saturn, step by step, while Clairaut worked out their pull on the comet. Clairaut's book on the comet left out Lepaute's name, and Lalande later recorded her share. Grier [@grier2005] tells the story of the three, and of the human computers who did such work for two centuries after them.
:::

::: note {for=history}
Carl Runge took the slope at the middle of the step in 1895 [@runge1895]. Karl Heun added methods with two and three slopes, of orders 2 and 3, in 1900 [@heun1900]. Wilhelm Kutta wrote down the conditions for order 4 in 1901, and found the method that is now called RK4 [@kutta1901]. Hairer, Nørsett and Wanner trace these steps, and the later theory of order conditions by trees due to John Butcher [@hairer1993].
:::

::: note {for=history}
The comet now called Encke was seen in 1786, 1795, 1805 and 1818. Johann Encke showed in 1819 that these were one comet with a period of 3.3 years. He also found that it came back early each time, and blamed a thin medium that resisted its motion. Whipple's icy nucleus of 1950 [@whipple1950] replaced the medium with jets of gas, which push the comet as a rocket. Marsden, Sekanina and Yeomans gave the jets the simple form that JPL still fits to the orbits of comets [@marsden1973].
:::

::: note {for=history}
John Dormand and Peter Prince published their pair of orders 4 and 5 in 1980 [@dormand1980]. It became the default method of many libraries, among them the solver `ode45` of MATLAB and `RK45` of SciPy. These codes also give values between the steps by interpolation. A long step then need not be cut to report a result at a given time.
:::

::: note {for=history}
Charles Curtiss and Joseph Hirschfelder met stiff equations in the kinetics of chemical reactions, and named them in 1952 [@curtiss1952]. They took the slope at the end of the step, and built the backward differentiation formulas from it. In 1963 Germund Dahlquist defined A-stability [@dahlquist1963]. He proved that no explicit multistep method has it, and that an A-stable multistep method has order at most 2. The codes for stiff systems that followed grew from these ideas. Hairer and Wanner tell the story [@hairer1996].
:::

## Where it goes

Stiff equations come back in Chapter 11. The heat equation on a fine grid has modes that decay faster as the grid gets finer. Implicit steps let it run with steps set by accuracy. Chapter 7 returns to the orbit with methods that keep the energy from drifting over millions of steps. Chapter 9 uses the integrators of this chapter to shoot at boundary conditions. Chapter 11 turns a partial differential equation into a large system of the form @eq:ode-system, and solves the linear systems of its implicit steps. Chapter 14 steps the motion of many atoms. The theorem of existence and uniqueness is proved in math3:N1, and the methods of this chapter with their errors and stability are treated in math3:C10.

## Other books

Hairer, Nørsett and Wanner [@hairer1993] is the standard work on Runge-Kutta methods, with their order conditions, error estimates and codes. Press and his coauthors [@press2007] give practical routines in their Chapter 17, with adaptive steps and the pair of Dormand and Prince. Hairer and Wanner [@hairer1996], the second volume of the same work, treat stiff equations, stability regions and implicit methods. Newman [@newman2013] treats differential equations in his Chapter 8, with short programs in Python and an adaptive step by step doubling.
