---
title: Keeping warm and keeping cool
---

The cyclist of @sec:bdy-efficiency makes $\qty{633}{W}$ of heat, and a person at rest makes about $\qty{80}{W}$. Yet the core of the body stays near $\qty{37}{°C}$ in a cold wind and on a hot day. In this section we add up the ways in which heat leaves the body, and we find when each of them is enough.

## The heat balance

Heat leaves the skin in three ways: by convection to the air, by radiation to the walls and the sky, and by evaporation of water. Whatever heat does not leave stays in the body and warms it. Energy is conserved, so
$$ P_\mathrm{m} - P_\mathrm{mech} = P_\mathrm{conv} + P_\mathrm{rad} + P_\mathrm{evap} + P_\mathrm{store} , $$ {#eq:bdy-heat-balance}
where $P_\mathrm{m}$ is the metabolic power, $P_\mathrm{mech}$ the mechanical power on the outside (@eq:bdy-efficiency), and $P_\mathrm{conv}$, $P_\mathrm{rad}$ and $P_\mathrm{evap}$ are the heat flows out of the body. A flow is negative when heat goes into the body. $P_\mathrm{store}$ is the rate at which the body gains heat. It is positive when the body warms up and negative when it cools down.

A steady state has $P_\mathrm{store} = 0$: the body loses heat exactly as fast as it makes it. In this section we count the heat lost by breathing as a part of the convection and the evaporation, which is a model choice. We also leave out conduction to a chair or the floor, which is small for a standing person.

## Convection

Air that touches warm skin is heated, and it moves away, by its own lift or with the wind. The heat it carries is
$$ P_\mathrm{conv} = h_\mathrm{c} A (T_\mathrm{s} - T_\mathrm{a}) , $$ {#eq:bdy-convection}
where $A$ is the area of the skin, $T_\mathrm{s}$ the skin temperature, $T_\mathrm{a}$ the air temperature and $h_\mathrm{c}$ the convective heat transfer coefficient. The coefficient depends on the shape of the body and on how fast the air moves. It does not follow from a simple law, so we take it from measurements.

A study with a heated model of a person, a manikin of 16 parts, measured $h_\mathrm{c}$ in still air and in winds up to $\qty{5.0}{m/s}$, standing and seated, indoors [@dedear1997]. In still air the warm air rises along the body, and the study found $h_\mathrm{c} = \qty{3.4}{W/(m^2 K)}$ for a standing and $\qty{3.3}{W/(m^2 K)}$ for a seated manikin. In a wind the whole body gave
$$ \frac{h_\mathrm{c}}{\unit{W/(m^2 K)}} = 10.3 \left( \frac{v}{\unit{m/s}} \right)^{0.6} , $$
with $v$ the speed of the air. The formula holds for speeds up to $\qty{5.0}{m/s}$, for the air of a room; outdoors, gusts and turbulence can change it. @fig:bdy-hc-wind shows it. A wind of $\qty{1}{m/s}$ triples $h_\mathrm{c}$ from its value in still air, and a wind of $\qty{5}{m/s}$ makes it eight times larger.

::: figure fig:bdy-hc-wind {fig=b1-04-hc-wind width=0.8}
The convective heat transfer coefficient $h_\mathrm{c}$ of the whole body against the speed $v$ of the air, from the formula $10.3\,v^{0.6}$ measured on a manikin indoors [@dedear1997]. The dashed line is the value in still air for a standing manikin, $\qty{3.4}{W/(m^2 K)}$; the dotted line is the radiative coefficient $h_\mathrm{r} = \qty{4.5}{W/(m^2 K)}$. The dots mark $\qty{15.6}{W/(m^2 K)}$ at $\qty{2}{m/s}$ and $\qty{27.1}{W/(m^2 K)}$ at $\qty{5}{m/s}$.
:::

## Radiation

Skin radiates in the infrared like a nearly black body. Its emissivity does not depend on the wavelength and is $\varepsilon = 0.98 \pm 0.01$, for light and dark skin alike [@steketee1973]. The colour that we see is set by visible light, and it has no part in the heat radiation of the skin. The walls of a room radiate back to the skin. With the law of Stefan and Boltzmann (@eq:bbr-stefan), the net flow is
$$ P_\mathrm{rad} = \varepsilon \const{sigma} A_\mathrm{r} \left( T_\mathrm{s}^4 - T_\mathrm{w}^4 \right) , $$ {#eq:bdy-radiation}
where $T_\mathrm{w}$ is the temperature of the walls, both temperatures are in kelvins, and $A_\mathrm{r}$ is the radiating area. The formula assumes walls that are large and nearly black in the infrared, which holds for most rooms.

For skin at $\qty{33}{°C} = \qty{306.15}{K}$ and walls at $\qty{20}{°C} = \qty{293.15}{K}$, each square metre of radiating skin loses $0.98 \times \const{sigma} \times (306.15^4 - 293.15^4)\ \unit{K^4} = \qty{77.8}{W/m^2}$. That is more than the convection in still air, $\qty{3.4}{W/(m^2 K)} \times \qty{13}{K} = \qty{44.2}{W/m^2}$, so radiation matters at rest.

When $T_\mathrm{s}$ and $T_\mathrm{w}$ differ by a few kelvins only, we can write the radiation in the same form as the convection, $P_\mathrm{rad} = h_\mathrm{r} A_\mathrm{r} (T_\mathrm{s} - T_\mathrm{w})$, with the radiative coefficient
$$ h_\mathrm{r} = 4 \varepsilon \const{sigma} T^3 , $$ {#eq:bdy-radiation-linear}
where $T$ is the mean of the two temperatures in kelvins. The difference $T_\mathrm{s}^4 - T_\mathrm{w}^4$ is close to $4T^3 (T_\mathrm{s} - T_\mathrm{w})$ when the two temperatures are close. For our skin and walls $T = \qty{299.65}{K}$ and $h_\mathrm{r} = \qty{5.98}{W/(m^2 K)}$.

Not all of the skin sees the walls. The inner sides of the arms and the legs face other parts of the body, and the heat that they radiate comes back. The manikin study measured the radiation of the whole body as $h_\mathrm{r} = \qty{4.5}{W/(m^2 K)}$ per square metre of the whole skin area $A$ [@dedear1997]. So the radiating area is about $4.5/5.98 = 0.75$ of the skin area, a value that we derive from the two numbers. From now on we write the radiation as $h_\mathrm{r} A (T_\mathrm{s} - T_\mathrm{w})$ with $h_\mathrm{r} = \qty{4.5}{W/(m^2 K)}$.

## A body at rest in four kinds of weather

Take a model person of $\qty{70}{kg}$ and $\qty{175}{cm}$. The formula of Du Bois for the area of the skin [@dubois1916], $A = 0.007184\, m^{0.425} h^{0.725}$ with $m$ in kilograms, $h$ in centimetres and $A$ in square metres, gives $A = \qty{1.85}{m^2}$. At rest, at 1 MET, the person makes $P_\mathrm{m} = 1.162 \times 1 \times 70\ \unit{W} = \qty{81.3}{W}$ by @eq:bdy-met. About 24 percent of the heat of a resting person leaves by water that evaporates without visible sweat, through the skin and in the breath [@gagge1941], here $0.24 \times \qty{81.3}{W} = \qty{19.5}{W}$.

Let the person stand naked in still air, with the skin at $\qty{33}{°C}$ and the walls at the temperature of the air. Then $(h_\mathrm{c} + h_\mathrm{r})A = (3.4 + 4.5) \times 1.85\ \unit{W/K} = \qty{14.6}{W/K}$, and each kelvin between skin and air takes $\qty{14.6}{W}$ away. The table gives the four flows of @eq:bdy-heat-balance in four kinds of weather, and @fig:bdy-heat-balance shows them.

| Air | $P_\mathrm{conv}$ (W) | $P_\mathrm{rad}$ (W) | $P_\mathrm{evap}$ (W) | $P_\mathrm{store}$ (W) |
| --- | --- | --- | --- | --- |
| (a) $\qty{20}{°C}$ | 81.8 | 108.2 | 19.5 | $-128.2$ |
| (b) $\qty{29}{°C}$ | 25.2 | 33.3 | 19.5 | 3.3 |
| (c) $\qty{37}{°C}$, dry | $-25.2$ | $-33.3$ | 139.8 | 0 |
| (d) $\qty{37}{°C}$, humid | $-25.2$ | $-33.3$ | 0 | 139.8 |

In (a) the body loses $\qty{128.2}{W}$ more than it makes, and it cools. A real person in a room at $\qty{20}{°C}$ wears clothes, which keep the heat in, as we see below. A real skin also gets cooler and loses less, while our model keeps it at $\qty{33}{°C}$. In (b) the losses nearly match the production. The balance is exact where the dry loss $(h_\mathrm{c} + h_\mathrm{r}) A (T_\mathrm{s} - T_\mathrm{a})$ equals $\qty{81.3}{W} - \qty{19.5}{W} = \qty{61.8}{W}$, at $T_\mathrm{a} = \qty{33}{°C} - \qty{61.8}{W}/(\qty{14.6}{W/K}) = \qty{28.8}{°C}$. A naked person at rest is comfortable in still air near this temperature, warmer than most rooms.

In (c) the air and the walls are warmer than the skin, and convection and radiation bring $\qty{58.5}{W}$ of heat into the body. Evaporation must now remove all of $\qty{81.3}{W} + \qty{58.5}{W} = \qty{139.8}{W}$, and the body sweats. In (d) the air is so humid that no water evaporates from the skin, and the body stores $\qty{139.8}{W}$. Its temperature rises until the person leaves the heat or falls ill. All of these numbers are model values for one skin temperature and one person.

::: figure fig:bdy-heat-balance {fig=b1-04-heat-balance width=1 interactive=bdy-heat-balance}
The heat flows of a model person at rest (@eq:bdy-heat-balance): naked, standing in still air, skin at $\qty{33}{°C}$, walls at the temperature of the air, metabolic power $\qty{81.3}{W}$. Bars above zero are losses, bars below zero are gains. (a) Air at $\qty{20}{°C}$: the body cools at $\qty{128.2}{W}$. (b) Air at $\qty{29}{°C}$: nearly in balance. (c) Dry air at $\qty{37}{°C}$: evaporation takes $\qty{139.8}{W}$. (d) Humid air at $\qty{37}{°C}$: no evaporation, and the body stores $\qty{139.8}{W}$. The values are model values.
:::

## Sweat

When the air is warmer than the skin, convection and radiation bring heat in, and only one way out is left. **Evaporative cooling** is the cooling of a surface by the water that evaporates from it: each kilogram of water that turns into vapour takes its latent heat with it. The sweat rate needed to remove a heat flow $P_\mathrm{evap}$ is
$$ \dot m_\mathrm{sw} = \frac{P_\mathrm{evap}}{L_\mathrm{v}} , $$ {#eq:bdy-sweat}
where $L_\mathrm{v}$ is the latent heat of evaporation of water. At the temperature of the skin it is $\qty{2420.30}{kJ/kg}$ at $\qty{34}{°C}$ and $\qty{2417.92}{kJ/kg}$ at $\qty{35}{°C}$ [@lemmon2026]; we use $L_\mathrm{v} = \qty{2.42}{MJ/kg}$. The formula holds only for sweat that evaporates. Sweat that drips off the body takes almost no heat with it, so the body must make more sweat than @eq:bdy-sweat says.

::: example ex:bdy-cyclist-sweat (The sweat of a cyclist on a hot day)
The cyclist of @sec:bdy-efficiency pushes the pedals with $\qty{200}{W}$ at $\eta = 0.24$ and makes $\qty{633}{W}$ of heat. The air and the walls are at $\qty{35}{°C}$, and so is the skin. How much sweat must evaporate in an hour?

*Estimate.* About $\qty{600}{W}$ for an hour is about $\qty{2}{MJ}$, and each kilogram of sweat takes about $\qty{2.4}{MJ}$, so the answer is near $\qty{1}{kg}$.

*Solution.* Skin and surroundings have the same temperature, so $P_\mathrm{conv} = P_\mathrm{rad} = 0$. In a steady state all the heat leaves by evaporation, $P_\mathrm{evap} = \qty{633}{W}$. By @eq:bdy-sweat,
$$ \dot m_\mathrm{sw} = \frac{\qty{633}{W}}{\qty{2.42e6}{J/kg}} = \qty{2.616e-4}{kg/s} = \qty{0.942}{kg/h} , $$
if all the sweat evaporates.

*Check.* The answer is close to the estimate. In a ride of three hours the cyclist loses $\qty{2.8}{kg}$ of water, and more if some of it drips. This is why riders drink on a hot day.
:::

@fig:bdy-sweat-rate shows the evaporation needed at rest and on the bicycle, as a model. Below about $\qty{24}{°C}$ the moving air takes all the heat of the cyclist, and above $\qty{35}{°C}$ the air adds heat to it. At $\qty{40}{°C}$ the cyclist needs $\qty{1.38}{kg}$ of sweat each hour.

::: figure fig:bdy-sweat-rate {fig=b1-04-sweat-rate width=0.8}
The evaporation rate $\dot m_\mathrm{sw}$ needed in a steady state against the air temperature $T_\mathrm{a}$, by @eq:bdy-sweat with $L_\mathrm{v} = \qty{2.42}{MJ/kg}$. The model has the skin at $\qty{35}{°C}$ and the walls at the temperature of the air. At rest, $\qty{81.3}{W}$ in still air with $h_\mathrm{c} + h_\mathrm{r} = \qty{7.9}{W/(m^2 K)}$: sweat is needed above $\qty{29.4}{°C}$. The cyclist, $\qty{633}{W}$ of heat in a wind of $\qty{5}{m/s}$ with $h_\mathrm{c} + h_\mathrm{r} = \qty{31.6}{W/(m^2 K)}$: sweat is needed above $\qty{24.2}{°C}$, and $\qty{1.38}{kg/h}$ at $\qty{40}{°C}$. Both curves are model values.
:::

Evaporation also needs dry enough air. Water leaves the skin only while the water vapour in the air has a lower pressure than the saturation vapour pressure at the temperature of the skin. That pressure is $\qty{5.04}{kPa}$ at $\qty{33}{°C}$ and $\qty{5.63}{kPa}$ at $\qty{35}{°C}$ [@lemmon2026]. Saturated air at $\qty{36}{°C}$ has a vapour pressure of $\qty{5.95}{kPa}$, so air at $\qty{36}{°C}$ with a relative humidity above $5.04/5.95 = 0.85$ takes no water from skin at $\qty{33}{°C}$. The saturation vapour pressure rises with the temperature, so at $\qty{37}{°C}$, as in case (d) of @fig:bdy-heat-balance, a smaller relative humidity is enough. In hot and humid air the sweat drips and does not cool.

## Clothes

Clothes slow the flow of heat. They hold a layer of still air between the fibres, and still air conducts heat poorly. We describe a layer of clothes by its thermal resistance $R_\mathrm{cl}$, the temperature difference across it for each watt per square metre that flows through it. Heat that leaves the skin must cross the clothes and then the boundary of the air, where convection and radiation take it. The two resistances add, as for resistors in series:
$$ P = \frac{A (T_\mathrm{s} - T_\mathrm{a})}{R_\mathrm{cl} + 1/(h_\mathrm{c} + h_\mathrm{r})} , $$ {#eq:bdy-clothes}
where $P = P_\mathrm{conv} + P_\mathrm{rad}$ is the dry heat flow and the walls are at the temperature of the air. The formula assumes dry clothes that cover the whole skin, a steady state, and no wind through the fabric.

The unit of clothing is the clo. Gagge and his colleagues defined $1$ clo in 1941 as the insulation that keeps a resting, seated person comfortable in a room at $\qty{21}{°C}$ [@gagge1941]. In their room the air moved at $\qty{10}{cm/s}$, and the humidity was below 50 percent. In SI units, $\qty{1}{clo} = \qty{0.155}{m^2 K/W}$ [@iups2001].

We can check @eq:bdy-clothes against the numbers of Gagge. In his resting person 24 percent of the heat leaves by evaporation, and $\qty{38}{kcal}$ per hour and square metre, or $\qty{44.2}{W/m^2}$, crosses the clothes from skin at $\qty{33}{°C}$ to air at $\qty{21}{°C}$ [@gagge1941]. The whole resistance is $\qty{12}{K}/(\qty{44.2}{W/m^2}) = \qty{0.272}{m^2 K/W}$. The clothes take $\qty{0.155}{m^2 K/W}$, so the air takes $\qty{0.117}{m^2 K/W}$, which is $h_\mathrm{c} + h_\mathrm{r} = \qty{8.5}{W/(m^2 K)}$. The manikin values in still air add to $\qty{7.9}{W/(m^2 K)}$, close to it. @fig:bdy-clothes-layer shows how the temperature falls from the skin to the air.

::: figure fig:bdy-clothes-layer {fig=b1-04-clothes-layer width=0.8}
The temperature between the skin and the air for the person that defines $1$ clo [@gagge1941], against the thermal resistance counted from the skin. The heat flow of $\qty{44.2}{W/m^2}$ is the same in every layer, so the temperature falls along a straight line. It falls from $\qty{33}{°C}$ at the skin to $\qty{26.2}{°C}$ on the outside of the clothes ($\qty{0.155}{m^2 K/W}$), and to $\qty{21}{°C}$ in the air ($\qty{0.272}{m^2 K/W}$).
:::

::: example ex:bdy-winter-clothes (Clothes for a cold walk)
A person with skin area $\qty{1.85}{m^2}$ walks in air at $\qty{-5}{°C}$ against a wind of $\qty{2}{m/s}$. As a model value, $\qty{200}{W}$ of the heat of walking must leave as dry heat through the clothes; the rest leaves in the breath and by evaporation. The skin under the clothes is at $\qty{33}{°C}$. How many clo must the clothes have?

*Estimate.* The temperature difference is about $\qty{40}{K}$ and the flow about $\qty{100}{W}$ for each square metre, so the whole resistance is about $\qty{0.4}{m^2 K/W}$, near 2 clo.

*Solution.* With the manikin formula at $\qty{2}{m/s}$, $h_\mathrm{c} = 10.3 \times 2^{0.6}\ \unit{W/(m^2 K)} = \qty{15.61}{W/(m^2 K)}$, and $h_\mathrm{c} + h_\mathrm{r} = \qty{20.11}{W/(m^2 K)}$. The air takes $1/(\qty{20.11}{W/(m^2 K)}) = \qty{0.0497}{m^2 K/W}$. Solve @eq:bdy-clothes for the whole resistance:
$$ R_\mathrm{cl} + \frac{1}{h_\mathrm{c} + h_\mathrm{r}} = \frac{A (T_\mathrm{s} - T_\mathrm{a})}{P} = \frac{\qty{1.85}{m^2} \times \qty{38}{K}}{\qty{200}{W}} = \qty{0.3515}{m^2 K/W} . $$
So $R_\mathrm{cl} = \qty{0.3515}{m^2 K/W} - \qty{0.0497}{m^2 K/W} = \qty{0.3018}{m^2 K/W}$, or $0.3018/0.155 = 1.95$ clo.

*Check.* The air resistance is about a seventh of the whole, so the clothes do most of the work. The manikin formula was measured indoors; outdoors it is a model. The answer, about 2 clo, is twice the insulation of the clothes that define the clo.
:::

## Wind chill

On a cold, windy day the face and the hands have no clothes, and the wind raises $h_\mathrm{c}$. Weather services give the wind chill, a number in degrees Celsius that says how cold the wind feels on the face. Canada uses the formula below, and the United States uses the same formula in degrees Fahrenheit and miles per hour [@eccc2023windchill; @nws2001windchill]. Write $\theta = T_\mathrm{a}/\unit{°C}$ for the air temperature and $u = v_{10}/(\unit{km/h})$ for the wind speed at a height of $\qty{10}{m}$, both as pure numbers. The wind chill $T_\mathrm{wc}$ is
$$ \frac{T_\mathrm{wc}}{\unit{°C}} = 13.12 + 0.6215\,\theta - 11.37\,u^{0.16} + 0.3965\,\theta\,u^{0.16} . $$ {#eq:bdy-wind-chill}
The formula holds for $T_\mathrm{a} \le \qty{0}{°C}$ and $v_{10} \ge \qty{5}{km/h}$ [@eccc2023windchill]. For a lighter wind the Canadian service uses another formula, and above $\qty{0}{°C}$ the wind chill is not given.

At $\qty{-10}{°C}$ and a wind of $\qty{30}{km/h}$, $u^{0.16} = 30^{0.16} = 1.723$, and @eq:bdy-wind-chill gives $T_\mathrm{wc} = \qty{-19.5}{°C}$, or about $-20$. The Canadian service explains such a value: the face feels as cold as on a calm day at $\qty{-20}{°C}$ [@eccc2023windchill]. @fig:bdy-wind-chill shows the formula for four air temperatures.

::: figure fig:bdy-wind-chill {fig=b1-04-wind-chill width=0.8}
The wind chill $T_\mathrm{wc}$ against the wind speed $v_{10}$ at $\qty{10}{m}$ height, by @eq:bdy-wind-chill, for air at $0$, $-10$, $-20$ and $\qty{-30}{°C}$ [@eccc2023windchill]. The formula holds from $\qty{5}{km/h}$ and for air at or below $\qty{0}{°C}$. The dot marks $\qty{-19.5}{°C}$ at $\qty{-10}{°C}$ and $\qty{30}{km/h}$.
:::

The wind chill is not the temperature of anything. A wet towel, a car or a bottle of water in the wind cools faster, but never below the temperature of the air, unless water evaporates from it. The wind chill describes the rate of heat loss of bare skin, through the temperature of calm air that would give the same loss.

::: check chk:bdy-keeping-warm
1. Name the three ways in which heat leaves the skin, and say which of them still works when the air is warmer than the skin.
2. What does a fan do to the convective heat flow of @eq:bdy-convection in a room at $\qty{25}{°C}$, and in a room at $\qty{40}{°C}$?
3. Does a person with dark skin radiate more heat in the infrared than a person with light skin?
4. Why does sweat that drips off the body not cool it?
5. Why does a wet shirt keep you less warm than a dry one, if you think of @eq:bdy-clothes?
:::
