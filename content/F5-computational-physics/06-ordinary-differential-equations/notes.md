---
title: Notes
---

## History

::: note {for=history}
The computation of 1757 and 1758 split the work among three people. Lalande and Nicole-Reine Lepaute computed the positions of Jupiter and Saturn, step by step, while Clairaut worked out their pull on the comet. Clairaut's book on the comet left out Lepaute's name, and Lalande later recorded her share. Grier [@grier2005] tells the story of the three, and of the human computers who did such work for two centuries after them.
:::

::: note {for=history}
Carl Runge took the slope at the middle of the step in 1895 [@runge1895]. Karl Heun added methods of order 3 in 1900. Wilhelm Kutta wrote down the conditions for order 4 in 1901, and found the method that is now called RK4 [@kutta1901]. Hairer, Nørsett and Wanner trace these steps, and the later theory of order conditions by trees due to John Butcher [@hairer1993].
:::

::: note {for=history}
The comet now called Encke was seen in 1786, 1795, 1805 and 1818. Johann Encke showed in 1819 that these were one comet with a period of 3.3 years. He also found that it came back early each time, and blamed a thin medium that resisted its motion. Whipple's icy nucleus of 1950 [@whipple1950] replaced the medium with jets of gas, which push the comet as a rocket. Marsden, Sekanina and Yeomans gave the jets the simple form that JPL still fits to the orbits of comets [@marsden1973].
:::

::: note {for=history}
John Dormand and Peter Prince published their pair of orders 4 and 5 in 1980 [@dormand1980]. It became the default method of many libraries, among them the solver `ode45` of MATLAB and `RK45` of SciPy. These codes also give values between the steps by interpolation. A long step then need not be cut to report a result at a given time.
:::

## Where it goes

The later sections of this chapter treat equations with two time scales far apart. They also follow Encke with the Sun and the planets against the data. Chapter 7 returns to the orbit with methods that keep the energy from drifting over millions of steps. Chapter 9 uses the integrators of this chapter to shoot at boundary conditions. Chapter 11 turns a partial differential equation into a large system of the form @eq:ode-system. Chapter 14 steps the motion of many atoms. The theorem of existence and uniqueness is proved in math3:N1, and the methods of this chapter with their errors and stability are treated in math3:C10.

## Other books

Hairer, Nørsett and Wanner [@hairer1993] is the standard work on Runge-Kutta methods, with their order conditions, error estimates and codes. Press and his coauthors [@press2007] give practical routines in their Chapter 17, with adaptive steps and the pair of Dormand and Prince. Newman [@newman2013] treats differential equations in his Chapter 8, with short programs in Python and an adaptive step by step doubling.
