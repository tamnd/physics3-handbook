---
title: The limit of a power station
---

A power station is a heat engine on a large scale. It takes heat from a hot body, turns part of it into work and gives the rest to a cold body. Chapter 6 of T1 set the limit on any such engine, $\eta \le 1 - T_\mathrm{c}/T_\mathrm{h}$ (T1, @eq:eng-limit). This section puts the temperatures of a real station into that limit. Then it asks which temperatures are the right ones, and why real stations reach only about 60 percent of the limit.

## Three temperatures

::: figure fig:pwp-plant {fig=b2-04-plant width=0.92}
A steam power station drawn as blocks, with the temperatures of a coal unit of the design study [@netl2019, pp. 25, 376]. With no loss of heat, the flame in the furnace would reach about $\qty{1890}{°C}$. The steam leaves the boiler at $\qty{566}{°C}$ and $\qty{16.5}{MPa}$. It condenses at about $\qty{38}{°C}$, and the cooling water enters at $\qty{15.6}{°C}$. The arrows show the heat in, the work out and the heat to the cooling water.
:::

@fig:pwp-plant draws the station as blocks. The fuel burns in a furnace. The hot gas boils water in the tubes of the boiler and heats the steam further. The steam drives a turbine and leaves it at a low pressure. In the condenser it turns back into water on tubes that carry cooling water. A pump pushes the water back into the boiler, and the loop starts again.

Three temperatures matter. The flame is the hottest. The steam is the hottest thing that does work, and its temperature is set by the steel of the tubes and the blades. The cooling water is the cold body. In a hot country a river may be near $\qty{30}{°C}$ in summer.

::: example ex:pwp-carnot (The limit for steam and a river)
A station makes steam at $\qty{565}{°C}$ and cools it with a river at $\qty{30}{°C}$. Find the largest share of the heat of the steam that any engine between these two temperatures could turn into work.

*Estimate.* In kelvins the temperatures are near 840 and 300. Their ratio is a little over one third, so the limit is a little under two thirds.

*Solution.* The temperatures are $T_\mathrm{h} = \qty{838.15}{K}$ and $T_\mathrm{c} = \qty{303.15}{K}$. By T1, @eq:eng-carnot,
$$ \eta_\mathrm{C} = 1 - \frac{\qty{303.15}{K}}{\qty{838.15}{K}} = 1 - 0.362 = 0.638 . $$
No engine between these temperatures can turn more than 63.8 percent of its heat into work.

*Check.* T1, @ex:eng-steam-limit found 0.646 for steam at $\qty{820}{K}$ and a river at $\qty{290}{K}$. Our river is warmer, and that costs more than the hotter steam gains.
:::

The station of @fig:pwp-opening turns only 38.6 percent of the heat of its coal into electricity. That is only about 60 percent of a limit like that of @ex:pwp-carnot. Where does the rest go? Part of the answer is that the limit uses the wrong hot temperature. The steam is not where the heat starts.

## The limit of the flame

The heat starts in the flame. Coal is mostly carbon. Burn carbon in just enough air and, if no heat escapes, the gas reaches about $\qty{2460}{K}$. The figure comes from the enthalpies of carbon dioxide and nitrogen in the JANAF tables [@chase1998], as @exr:pwp-flame shows. A furnace uses about 20 percent more air than it needs, so that all the fuel burns [@netl2019, p. 376]. The extra air must be heated too, and the flame then reaches about $\qty{2160}{K}$, near $\qty{1890}{°C}$.

An engine that took its heat at $\qty{2160}{K}$ and gave it to a river at $\qty{303.15}{K}$ could reach $1 - 303.15/2160 = 0.86$. That limit holds only for the first joule. The gas cools as it gives up its heat, so later joules leave it colder. Take a gas with a constant heat capacity that cools from $\qty{2160}{K}$ all the way down to the river. It gives its heat at the mean temperature
$$ \bar T = \frac{\qty{2160}{K} - \qty{303.15}{K}}{\ln(2160/303.15)} = \qty{946}{K} , $$
so at most $1 - 303.15/946 = 0.68$ of that heat can become work. @exr:pwp-flame derives this mean. Burning itself is the first loss. Once the energy of the fuel is heat in a gas, no engine can turn more than 0.68 of it into work.

The steam takes less again. Steam at $\qty{838}{K}$ allows at most 0.638, even if it took all its heat at that temperature. Section 2 shows that a simple steam cycle takes its heat at a mean of only about $\qty{533}{K}$ (@eq:pwp-mean-temp). So the boiler loses a further part of what the hot gas could do. Its gas gives heat to steam that is far colder.

Chapter 8 of T1 measured that loss. Heat $Q$ that flows from a body at $T_1$ to a colder body at $T_2$ makes the entropy
$$ S_\mathrm{made} = \frac{Q}{T_2} - \frac{Q}{T_1} . $$
With a cold body at $T_0$ nearby, the work lost is $W_\mathrm{lost} = T_0 S_\mathrm{made}$ (T1, @eq:ent-lost-work). Take a joule that leaves the gas while it is still at $\qty{2160}{K}$ and flows to the steam at $\qty{838}{K}$. It makes
$$ S_\mathrm{made} = \frac{\qty{1}{J}}{\qty{838.15}{K}} - \frac{\qty{1}{J}}{\qty{2160}{K}} = \qty{7.30e-4}{J/K} , $$
and with a river at $\qty{303.15}{K}$ the work lost is $\qty{0.221}{J}$. A joule that leaves the gas later, when the gas is cooler, loses less. No later part of the plant can win back what is lost here.

## The limit of the metal

Why not make the steam as hot as the flame? Steel at high temperature and pressure slowly stretches and cracks. The tubes of a boiler and the blades of a turbine must last for decades, so the steam stays far below the flame.

The International Energy Agency sorts coal plants by their steam [@iea2012hele, p. 14]. Older subcritical plants reach up to 38 percent. Ultra-supercritical plants use steam up to $\qty{620}{°C}$ at 25 to 29 MPa and may reach 45 percent. For steam at 700 to $\qty{760}{°C}$ the steel is replaced by alloys of nickel, which cost far more. Such plants aim at over 50 percent. These shares count the heat of the coal without the heat of the water in the smoke.

Hotter steam raises the limit of @eq:eng-carnot, and real plants follow it up. But even at $\qty{620}{°C}$, steam is $\qty{1270}{K}$ colder than the flame. The metal, not the fuel, sets the hot temperature of a steam plant.

## An engine that must give power

The steam plant is still far below the Carnot limit of its own steam. T1 gave one reason. An engine that reaches the Carnot limit takes in heat across no difference of temperature, so it gives no power.

::: definition def:pwp-endoreversible (Endoreversible engine)
An endoreversible engine runs a reversible cycle inside. It takes in heat from the hot body and gives heat to the cold body across finite differences of temperature. The rates of these flows are in proportion to those differences. Its efficiency at the largest power is the **endoreversible efficiency**, the Curzon-Ahlborn efficiency of T1, @eq:eng-ca:
$$ \eta_\mathrm{CA} = 1 - \sqrt{\frac{T_\mathrm{c}}{T_\mathrm{h}}} . $$
:::

The square root is not a limit like the Carnot efficiency. An engine may run slower and do better. But a station is built to sell power, and it lands near this value.

::: example ex:pwp-endoreversible (The engine inside)
Take an endoreversible engine between steam at $\qty{838.15}{K}$ and a river at $\qty{303.15}{K}$. Both ends pass the same flow of heat for each kelvin of difference. At the largest power, the cycle inside works between $T_\mathrm{h}' = (T_\mathrm{h} + \sqrt{T_\mathrm{h} T_\mathrm{c}})/2$ and $T_\mathrm{c}' = (T_\mathrm{c} + \sqrt{T_\mathrm{h} T_\mathrm{c}})/2$. Find its efficiency and the two inside temperatures.

*Estimate.* The square root of $303/838$ is about 0.6, so the efficiency is about 0.4.

*Solution.* By @def:pwp-endoreversible, $\eta_\mathrm{CA} = 1 - \sqrt{0.3617} = 1 - 0.6014 = 0.399$. The mean $\sqrt{T_\mathrm{h} T_\mathrm{c}} = \qty{504.07}{K}$, so
$$ T_\mathrm{h}' = \frac{\qty{838.15}{K} + \qty{504.07}{K}}{2} = \qty{671}{K} , \qquad T_\mathrm{c}' = \frac{\qty{303.15}{K} + \qty{504.07}{K}}{2} = \qty{404}{K} . $$

*Check.* A Carnot cycle between the inside temperatures gives $1 - 403.6/671.1 = 0.399$, the same. The cycle is reversible, and the losses sit in the two flows of heat across $\qty{167}{K}$ and $\qty{100}{K}$.
:::

## Real plants against the limits

| Plant | Steam | Cold side | $\eta_\mathrm{C}$ | $\eta_\mathrm{CA}$ | Net efficiency |
| --- | --- | --- | --- | --- | --- |
| West Thurrock, England (1970s) | $\qty{565}{°C}$ | $\qty{25}{°C}$ | 0.644 | 0.404 | 0.36 |
| Subcritical design, 16.5 MPa | $\qty{566}{°C}$ | $\qty{15.6}{°C}$ | 0.656 | 0.413 | 0.386 (0.401) |
| Supercritical design, 24.1 MPa | $\qty{593}{°C}$ | $\qty{15.6}{°C}$ | 0.667 | 0.423 | 0.403 (0.418) |

: Three coal plants against the limits of T1, @eq:eng-carnot and @eq:eng-ca. West Thurrock is from T1, @tbl:eng-ca [@curzon1975]. The two designs are the cases B11A and B12A of the US National Energy Technology Laboratory, with cooling water at $\qty{15.6}{°C}$ [@netl2019, pp. 25, 369, 376, 419, 426]. Their net efficiency counts the heat of the coal with the water in the smoke condensed; in brackets, without it. {#tbl:pwp-plants}

::: figure fig:pwp-limits {fig=b2-04-limits width=0.81}
The Carnot efficiency and the endoreversible efficiency against the temperature of the steam, for a cold side at $\qty{15.6}{°C}$. The dots are the three plants of @tbl:pwp-plants; the cold side of West Thurrock was at $\qty{25}{°C}$. The square marks the ultra-supercritical plants of the International Energy Agency, up to 45 percent with steam up to $\qty{620}{°C}$. The bar marks its aim of over 50 percent with steam at 700 to $\qty{760}{°C}$. Both count the heat of the coal without the heat of the water in the smoke [@iea2012hele, p. 14].
:::

@tbl:pwp-plants and @fig:pwp-limits compare three coal plants with the two limits. Each lies far below its Carnot limit and a little below its endoreversible efficiency. The designs of 2019 do only a little better than the plant of the 1970s. Their steam is not much hotter, and the steam sets the limit.

The table gives two efficiencies for each design. The smoke of a coal plant carries water from the fuel as vapour. If that water condensed, it would give up its latent heat. The higher heating value counts that heat as part of the fuel, and the lower heating value does not. The plant uses the same coal either way, but the share looks larger against the lower value. The US design study uses the higher value. The International Energy Agency notes that European and its own figures most often use the lower one [@iea2012hele, p. 9]. Always ask which value a quoted efficiency uses.

The model of Curzon and Ahlborn is crude. Real plants lose work in many places, and the next section finds them one by one. Yet the two limits frame every steam plant. The Carnot efficiency of the steam is the ceiling, and the square root is a fair guess of where a plant built for power lands.

::: check chk:pwp-carnot-limit
1. Find the Carnot efficiency of an engine between steam at $\qty{600}{°C}$ and a river at $\qty{30}{°C}$.
2. Why is the flame of a coal plant not used as the hot temperature of its steam cycle?
3. Find the Curzon-Ahlborn efficiency for the temperatures of question 1.
4. A plant quotes 40 percent against the lower heating value of its coal. Is its share against the higher heating value larger or smaller?
:::
