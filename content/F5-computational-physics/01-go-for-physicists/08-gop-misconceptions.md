---
title: Misconceptions
---

Five wrong ideas about programs and their numbers turn up in student code, each with the evidence against it.

::: misconception mis:gop-ran (The program ran, so its numbers are right)
A program that compiles and runs has passed the checks of the compiler, which know nothing of physics. Version C of `Land` runs and prints 2.0146200 s for the drop of 20 m with the step 0.01 s. That is close to the exact 2.019620 s (@sec:gop-debugging). It lands early when the method lands late, and only a test showed it. The programs of the Mars Climate Orbiter ran for nine months (@fig:gop-opening).
:::

::: misconception mis:gop-smaller-step (A smaller step always gives a better answer)
A smaller step lowers the error of the method, but at a price, and only down to a floor. The error of Euler's method falls in proportion to the step, and the time of the run grows as its inverse. An error of 1 µs for the drop of 20 m costs about 1 million passes, and 1 ns about 1000 million (@sec:gop-debugging, @ex:gop-step-cost). Each step also adds a rounding error of the `float64`, and Chapter 2 shows that these errors win once the step is short enough. A method of higher order buys accuracy more cheaply than a shorter step.
:::

::: misconception mis:gop-passing-test (A test that passes shows that the code is right)
A test shows only that the cases it tries give answers within its tolerance (@sec:gop-tests). Version C passes `TestOrder`, `TestLand` and `TestLandTable`, and fails only the window and the exact numbers (@sec:gop-debugging). A suite needs tests of several kinds, each chosen to fail for a likely fault. A fault that no test can see stays in the code.
:::

::: misconception mis:gop-decimal (Floating-point numbers are exact for decimals like 0.1)
A `float64` stores a number as a whole number times a power of 2, and 0.1 is no such number. The nearest `float64` to it is 0.1000000000000000055511151231257827. Adding 0.1 ten times gives 0.9999999999999999, not 1. In the failures of version C (@sec:gop-debugging), the step $0.2 \times 0.37 \times 0.37$ of `TestBound` prints as `0.027379999999999998`, not 0.02738. The tests of this chapter compare numbers with a tolerance for this reason, and Chapter 2 shows where the digits run out.
:::

::: misconception mis:gop-units (Units are for people, not for programs)
A number without its unit is half a number, and a program that reads it has to guess the other half. The Mars Climate Orbiter was lost because one program wrote pound-force seconds and another read newton seconds (@fig:gop-opening). A defined type such as `NewtonSecond` lets the compiler refuse to add the two (@sec:gop-types-functions). A header such as `t_s,y_m,v_m_per_s` keeps the units with the numbers in a file (@sec:gop-packages-output).
:::
