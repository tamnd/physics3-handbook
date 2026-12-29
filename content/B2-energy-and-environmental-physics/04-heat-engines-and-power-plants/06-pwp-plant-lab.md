---
title: "Lab: two power plants hour by hour"
---

The plants of this chapter so far ran at their design point, with steady load and air at a standard temperature. Real plants follow the demand of the grid. They run at part load for hours each day, and in Arizona the air reaches $\qty{45}{°C}$ in summer. In this lab you take the hourly records of two real units, one burning coal and one a combined cycle. You find how their efficiency changes with the load and with the heat of the air.

::: lab lab:pwp-plants-hourly (Two power plants hour by hour) {kind=data data=campd-arizona}
*Goal.* Find the efficiency of a coal unit and of a combined-cycle unit in each hour of two weeks. Find how it falls at part load, and explain the fall with a straight line through the fuel and the output. Then find how the output and the efficiency of the combined cycle change with the temperature of the air.

*Kit.* A computer with a spreadsheet or Python.

*Data.* Every large power plant in the United States that burns fossil fuel reports its fuel and its output each hour to the Environmental Protection Agency, which publishes them as the Clean Air Markets Program Data [@epa2026campd]. The two files of `data/B2/campd-arizona/extract/` hold the full hours of two units in Arizona in 2025:

- `springerville-1-2025.csv`, unit 1 of the Springerville Generating Station, a coal unit of about $\qty{400}{MW}$, for 30 July to 12 August, 336 hours;
- `west-phoenix-cc5b-2025.csv`, unit CC5B of the West Phoenix Power Plant, one gas turbine of a combined-cycle block, for 21 to 27 January and 6 to 12 June, 329 hours.

Each row gives the start of the hour in local time, the gross load $P$ in MW and the heat of the fuel burnt in the hour, $H$, in GJ. The heat counts the water in the smoke as condensed, the higher heating value of Section 1. For West Phoenix the last column is the temperature of the air at Phoenix airport, about $\qty{10}{km}$ away, from its routine report in that hour [@iem2026asos]. One hour has no report.

*Analysis.*

1. In one hour a load of $\qty{1}{MW}$ sends out $\qty{1}{MW} \times \qty{3600}{s} = \qty{3.6}{GJ}$. So the efficiency of each hour is
$$ \eta = \frac{3.6\,P}{H} , $$ {#eq:pwp-lab-eta}
with $P$ in MW and $H$ in GJ. Compute it for each hour of both units.
2. Plot the load of each unit against the time. Then plot $\eta$ against $P$ for both units on one graph.
3. Plot $H$ against $P$ for each unit. Fit a straight line,
$$ H = H_0 + b\,P , $$ {#eq:pwp-fuel-line}
by least squares. Use all the hours of the coal unit. For West Phoenix leave out the five hours under $\qty{150}{MW}$; the results say why. Here $H_0$ is in GJ and $b$ in GJ/(MW h).
4. Put @eq:pwp-fuel-line into @eq:pwp-lab-eta. Find the efficiency that the line gives at half load and at full load, and compare it with the dots.
5. For West Phoenix, keep the hours with $P$ of at least $\qty{250}{MW}$, where the unit runs near its top. Plot $P$ and $\eta$ against the temperature of the air, and fit a line to each.

*Results.* Against the time, the coal unit swings each day. It runs lowest in the morning, near $\qty{170}{MW}$ from 8:00 to 10:00, and highest in the evening, near $\qty{390}{MW}$ at 19:00, as the output of the solar plants of the region falls and homes still run their air conditioners. The combined cycle runs near its top of about $\qty{259}{MW}$ for most of its hours. @fig:pwp-lab-load shows the efficiency of each hour against the load.

::: figure fig:pwp-lab-load {fig=b2-04-lab-load width=1}
The efficiency of each hour against the gross load, by @eq:pwp-lab-eta. Left: Springerville 1, a coal unit, 336 hours from 30 July to 12 August 2025. Right: West Phoenix CC5B, a combined-cycle unit, 329 hours of 21 to 27 January and 6 to 12 June 2025. The curves come from the straight lines of @fig:pwp-lab-fuel. The open dots are the five hours of the combined cycle under $\qty{150}{MW}$, left out of its line. The data are the hourly reports of the units [@epa2026campd].
:::

The efficiency of the coal unit rises from about 0.345 at its lowest load, near $\qty{155}{MW}$, to 0.38 near full load. That of the combined cycle rises from 0.45 near $\qty{180}{MW}$ to 0.465 near the top. Five hours of the combined cycle lie apart, under $\qty{150}{MW}$ and at 0.27 to 0.38. They are not steady part load. One is the first full hour after a stop: the unit shut down at about 2:45 on 12 June, started again after 8:00 and made $\qty{131}{MW}$ from 9:00. The other four are sudden drops. On 21 January the load fell from $\qty{234}{MW}$ to $\qty{105}{MW}$ and came back to $\qty{224}{MW}$ within four hours, and on 25 January it fell for one hour from $\qty{244}{MW}$ to $\qty{145}{MW}$.

@fig:pwp-lab-fuel shows why. Against the load, the fuel of each hour lies close to a straight line. The fits give

| Unit | $H_0$ (GJ) | $b$ (GJ/(MW h)) | $3.6/b$ | $\eta$ of the line at half load | $\eta$ of the line at full load |
| --- | --- | --- | --- | --- | --- |
| Springerville 1, coal | 212 | 8.90 | 0.405 | 0.361 | 0.382 |
| West Phoenix CC5B, combined cycle | 165 | 7.10 | 0.507 | 0.430 | 0.465 |

: The straight lines @eq:pwp-fuel-line through the fuel and the load of the two units: all 336 hours of the coal unit, and the 324 hours of the combined cycle at $\qty{150}{MW}$ or more. Full load is taken as $\qty{397}{MW}$ for the coal unit and $\qty{259}{MW}$ for the combined cycle, the loads that 2 percent of the hours exceed. {#tbl:pwp-lab-fits}

::: figure fig:pwp-lab-fuel {fig=b2-04-lab-fuel width=1}
The heat of the fuel burnt in each hour against the gross load, for the two units of @fig:pwp-lab-load. The lines are the fits of @tbl:pwp-lab-fits, dashed below the loads of the data. Where a line meets zero load, it gives the fuel that keeps the unit hot and turning, $H_0$. The open dots are the five hours of the combined cycle left out of its line.
:::

The line does not pass through zero. Even at no load a unit must keep its boiler hot, turn its machines against friction and run its pumps and fans. That costs the fuel $H_0$ each hour, $\qty{212}{GJ}$ or $\qty{59}{MW}$ of fuel for the coal unit. Each further megawatt hour costs $b$ more. So the efficiency is
$$ \eta = \frac{3.6\,P}{H_0 + b\,P} , $$
which rises with the load toward $3.6/b$. At half load the fixed part is a larger share of the fuel, and the efficiency is lower. For the coal unit the line gives $3.6 \times 397/(212 + 8.90 \times 397) = 0.382$ at full load. At half load it gives $3.6 \times 198.5/(212 + 8.90 \times 198.5) = 0.361$. The fixed part of the combined cycle is a larger share of its fuel, 8 percent at full load against 6 percent for the coal unit, so it loses more: its line falls from 0.465 at full load to 0.430 at half load. Its half load, $\qty{130}{MW}$, lies below its lowest steady hour, $\qty{161}{MW}$, so 0.430 is what the line gives there, not what was seen.

The five hours left out lie $\qty{130}{GJ}$ to $\qty{480}{GJ}$ above the line of the others. With them in, the line of the combined cycle becomes $H_0 = \qty{277}{GJ}$ and $b = \qty{6.64}{GJ/(MW h)}$. Five hours of 329 then lift $H_0$ by two thirds, and the efficiency that the line gives at half load drops to 0.410. A few hours far from the line can move a fit by least squares a long way.

@fig:pwp-lab-temp shows the 131 hours of West Phoenix at $\qty{250}{MW}$ or more. The fits give
$$ P = \qty{259.2}{MW} - \qty{0.200}{MW/K} \times T , \qquad \eta = 0.4672 - \qty{1.6e-4}{K^{-1}} \times T , $$
with $T$ the temperature of the air in °C. In the hours kept, the output falls by $\qty{0.200}{MW}$ for each kelvin of the air, $\qty{7}{MW}$ or 3 percent from $\qty{5}{°C}$ to $\qty{40}{°C}$. The efficiency falls only from 0.466 to 0.461. The highest hour of each day was $\qty{259}{MW}$ on average in January and $\qty{255}{MW}$ in June.

::: figure fig:pwp-lab-temp {fig=b2-04-lab-temp width=0.9}
The gross load (top) and the efficiency (bottom) of West Phoenix CC5B against the temperature of the air at Phoenix airport, for the 131 hours at $\qty{250}{MW}$ or more. The cold dots are from January and the hot ones from June 2025. The lines are the fits of the text. The data are the reports of the unit [@epa2026campd] and of the airport [@iem2026asos].
:::

*Model.* A gas turbine takes in a fixed volume of air each second. Hot air is less dense, so a smaller mass flows through, and the machine gives less work. Hot air also leaves the compressor hotter, so for the same hottest temperature the burner adds less heat. Section 3 showed that the compressor then takes a larger share of the work of the turbine. The steam cycle loses too, since its condenser runs warmer on a hot day.

If only the density counted, the mass of air would fall by 13 percent from $\qty{5}{°C}$ to $\qty{46}{°C}$, in the ratio $278.15/319.15$, and the work with it. The fit shows only 3 percent. Three things can hide the loss. On cool days the output is held at a cap near $\qty{259}{MW}$, set by the machines or by the operator, so the unit does not show what more it could give. The cut at $\qty{250}{MW}$ keeps only the hot hours in which the unit still reached $\qty{250}{MW}$, and leaves out those in which it could not: the fit gives exactly $\qty{250.0}{MW}$ at $\qty{46}{°C}$. Last, many gas turbines in hot places cool the air at their inlet with a spray of water, and the records do not say whether this one does. So the line describes the hours kept, not the bare machine.

Compare the units at full load with the limits. The coal unit reaches 0.38 and the combined cycle 0.47 against the higher heating value. Pipeline gas is mostly methane. From the enthalpies of formation, its higher heating value is 1.11 times its lower value [@chase1998]. So against the lower value the combined cycle reaches $0.465 \times 1.11 = 0.52$, well below the 0.61 of the plant of @ex:pwp-combined. Both are gross: the pumps and fans of the plant take a few percent more. Both units lie far below the Carnot limits of Sections 1 and 4.

The records have their own errors. For the gas unit the heat of the fuel comes from a flow meter on the gas. For the coal unit it comes from the flow and the carbon dioxide of the smoke, measured in the stack. The load is measured at the generator. A unit that changes its load in an hour stores or gives back heat in its boiler, so a single hour may lie above or below the line. On the morning of 6 August the coal unit climbed from $\qty{153}{MW}$ at 9:00 to $\qty{405}{MW}$ at 13:00. Its hour at 10:00 lies $\qty{270}{GJ}$ above the line, at 0.31, and its hour at 13:00 lies $\qty{510}{GJ}$ below it, at 0.44, the highest of its two weeks.

*Questions.* Find $H_0$ and $b$ for both units, and compare them with @tbl:pwp-lab-fits. Find how many hours the coal unit spent below half load, and the fuel that it would have saved if it had made the same electricity at full load. Fit $P$ against $T$ again with all hours above $\qty{245}{MW}$, and explain why the slope changes. Find the efficiency of the combined cycle at $\qty{45}{°C}$ from the fit, and say why the line may not hold there.
:::

The lab gives two numbers that the exercises use. The coal unit needs $\qty{212}{GJ}$ of fuel each hour plus $\qty{8.90}{GJ}$ for each megawatt hour. In the hours kept, the output of the combined cycle falls by $\qty{0.200}{MW}$ for each kelvin of the air.
