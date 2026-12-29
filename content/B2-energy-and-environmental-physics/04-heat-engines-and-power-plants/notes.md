---
title: Notes
---

## History

::: note {for=history}
**A question about fire.** In 1824 Sadi Carnot asked how much work heat can give. He found that the most an engine can do depends only on the temperatures of the two bodies between which it works [@carnot1824]. He reasoned with caloric, a fluid of heat that does not exist, yet his result survives. Every limit of Section 1 starts from it.

**An engine at full power.** In 1975 Curzon and Ahlborn asked a different question. Heat must flow in and out of a real engine across differences of temperature. What efficiency does such an engine reach when it gives the most power? They found $1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ and compared it with three power stations [@curzon1975]. T1 uses their table, and @tbl:pwp-plants adds two newer designs.

**One standard for steam.** The International Association for the Properties of Water and Steam sets the standards for steam tables. In 1995 it adopted an equation of state of water for general and scientific use [@wagner2002]. The NIST tables of this chapter follow it [@lemmon2026].
:::

## Sources and further reading

- **The limits.** T1, Chapter 6, derives the Carnot efficiency and the Curzon-Ahlborn efficiency. Schroeder treats real engines, the steam engine among them, in a short section [@schroeder2000, Section 4.3].
- **Energy and engines.** Andrews and Jelley cover heat engines and power from fossil fuels in an undergraduate text on the physics of energy [@andrews2017].
- **A real coal plant.** The design study of the US National Energy Technology Laboratory gives the flows and losses of each plant [@netl2019]. It is free to read. The cases B11A and B12A are the subcritical and supercritical coal units of this chapter.
- **The steam of coal plants.** A short report of the International Energy Agency sorts coal plants by their steam and gives their efficiencies [@iea2012hele].
- **Steam tables.** The NIST Chemistry WebBook gives the properties of water on any isobar or isotherm [@lemmon2026]. The data set data/B2/steam-tables keeps the isobars and the states of saturation used here, with the program that fetches them.
- **Gases.** The JANAF tables give the enthalpy of the gases of a flame up to $\qty{6000}{K}$ [@chase1998].
- **Gas turbines and combined cycles.** The makers publish the output, the efficiency and the exhaust of each gas turbine, by itself and in a combined cycle [@omterra2026ogt5; @omterra2026hl]. They quote gross figures at standard conditions, as a rule on the lower heating value.
- **Plants hour by hour.** The Clean Air Markets Program Data of the US Environmental Protection Agency give the load and the fuel of every large fossil unit in the United States for each hour since 1995 [@epa2026campd]. The data set data/B2/campd-arizona keeps two weeks of two units, with the weather reports of Phoenix airport [@iem2026asos], and its README gives the addresses and the terms.

## Model limits

- **Ideal machines.** The pump, the turbine and the compressor of the ideal cycles make no entropy. The values of 85 and 90 percent for real machines are assumed, not taken from a plant.
- **Steady flow.** The cycles leave out the kinetic and potential energy of the fluid and the fall of pressure in the pipes.
- **Tables.** The states of the turbine exit and of the cycles with reheat come from tables of the WebBook. Values between the rows of an isobar are found by straight lines.
- **Constant heat capacity.** The Brayton cycle takes air with $\gamma = 1.4$ at every temperature. The heat capacity of real air rises with temperature (T1, @fig:cal-gas-heat-capacities), and the burnt gas is not air.
- **A closed loop.** A real gas turbine takes in fresh air and throws out its exhaust. The model replaces both by a flow of heat at constant pressure.
- **The flame.** The flame of Section 1 burns pure carbon with no loss of heat, and its gas does not break apart. Real coal holds hydrogen, water and ash, and a real flame loses heat to the walls while it burns. The mean temperature of $\qty{946}{K}$ takes the heat capacity of the gas as constant, but it grows with the temperature.
- **The endoreversible engine.** The model of Curzon and Ahlborn takes heat flows in proportion to the differences of temperature, and nothing else lost. It gives a fair guess for a plant, not a bound.
- **A fleet.** The ratios for Vietnam mix a heat without the water in the smoke with an electricity that includes the plants' own use.
- **The exhaust.** Section 4 takes the exhaust of the gas turbine as nitrogen. Real exhaust also holds oxygen, water and carbon dioxide, and its heat capacity is a little higher. The stack at $\qty{90}{°C}$ and the boiler with one pressure of @tbl:pwp-pressures are model values.
- **The cooling water.** The cooling of Section 5 sends the whole 48 percent of the design plant to the condenser, and the tower takes all its heat away by evaporation. A real tower also warms the air, and loses some water as drops. It also lets out some of its water on purpose, the blowdown, so that the salts left behind by the evaporation do not build up.
- **The worth of heat.** Section 5 counts heat by the work that a Carnot engine could get from it down to $\qty{288}{K}$. A town that needs heat at $\qty{70}{°C}$ does not care about the rest, and other counts are in use.
- **The lab.** The loads are gross, at the generator. The fuel of the coal unit comes from the flow and the carbon dioxide of the smoke in the stack, and its error may reach several percent. CAMPD does not say how the steam turbine of West Phoenix is shared between its units, and the efficiency suggests that CC5B carries part of it. The air is read at the airport, about $\qty{10}{km}$ away, not at the inlet of the machine. Two weeks of each unit do not show the whole year.

## Uses today

- **Steam tables.** Every design of a boiler, a turbine or a condenser starts from the same tables of water as @tbl:pwp-states.
- **Coal plants.** A new coal plant is judged by its steam. The International Energy Agency urges at least supercritical steam in every new unit of over $\qty{300}{MW}$, for the gain of @tbl:pwp-improve [@iea2012hele, p. 5].
- **Gas turbines.** Gas turbines run power stations, and the same Brayton cycle runs the engines of aircraft. Their makers quote the pressure ratio, the efficiency and the exhaust, as in @sec:pwp-brayton.
- **Plant data.** Operators and regulators track the efficiency of each unit from the fuel that it burns and the electricity that it sends out. Section 6 works with such data.
- **Heat rates.** Grid operators dispatch the plants by their cost, and the fuel line of each unit, its $H_0$ and its slope $b$, sets much of that cost.
- **District heating.** Towns in cold countries heat their homes with the heat of plants of combined heat and power, sent through pipes of hot water.

## Talk about it

1. A friend says that the cooling tower of a power station wastes about half of its fuel through bad design. Answer with @fig:pwp-opening and T1, @eq:eng-limit.
2. Discuss why the flame of a coal plant reaches about $\qty{2160}{K}$, yet the steam stays below $\qty{900}{K}$.
3. The Curzon-Ahlborn efficiency is lower than the Carnot efficiency. Discuss why a company that sells electricity may prefer to run near the first.
4. Discuss why the Rankine cycle squeezes water as a liquid, and what would happen if the pump took in wet steam.
5. Discuss why the efficiency of the ideal Brayton cycle does not depend on the hottest temperature, yet makers of gas turbines push that temperature up.
6. Two plants quote 38 percent and 40 percent. Discuss what you must know before you call one better.
7. A friend says that a combined cycle is only a gas turbine with a boiler, so it cannot beat the Carnot limit of its steam. Answer with @sec:pwp-combined.
8. Discuss why a river plant may have to cut its output in a hot summer, when the grid needs it most.
9. The lab finds that the coal unit runs below half load each morning. Discuss what this costs, and who pays for it.

Show a friend: blow up a bicycle tyre with a hand pump and feel the end of the pump. Explain why it warms, and what this says about the compressor of a gas turbine.

## Where it goes

A steam plant is held below the Carnot limit of its steam by the low mean temperature at which it takes in heat. A gas turbine takes in heat far hotter but throws out its exhaust at about $\qty{600}{°C}$. The combined cycle joins the two and reaches 60 percent and more. Every plant still gives the rest of its heat to a river, the sea or the air, and real plants lose more at part load and in hot weather. Chapter 5 turns the engine round: a heat pump moves heat from cold to hot with work, and gives more heat than the electricity it uses. Chapter 9 takes up a plant whose heat comes from nuclear fuel, with the same steam cycle, and Chapter 10 asks how the grid matches the output of all these plants to the demand.
