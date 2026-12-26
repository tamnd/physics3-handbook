---
title: Solutions
---

## Check yourself

::: answer chk:htr-ready
1. From the tea to the room, since heat goes from the hotter body to the colder one. No heat would flow if both had the same temperature.
2. $P = \qty{3.6e6}{J}/\qty{3600}{s} = \qty{1000}{W}$.
3. $Q = 0.25 \times 4186 \times 30 = \qty{31}{kJ}$.
4. In series $2 + 6 = \qty{8}{Ω}$. In parallel $1/(1/2 + 1/6) = \qty{1.5}{Ω}$.
5. Half an hour is three halvings, so $\tfrac12 \times \tfrac12 \times \tfrac12 = \tfrac18$ is left.
:::

::: answer chk:htr-conduction
1. With twice the thickness \qty{6}{W}. With twice the area \qty{24}{W}.
2. The layers of air at the two faces. The same heat flux density crosses every layer, so by @eq:htr-fourier the steepest fall belongs to the smallest $k$. Air conducts far worse than glass.
3. $\Phi = 1.4 \times 10 \times 10/0.20 = \qty{700}{W}$, and $R = \qty{10}{K}/\qty{700}{W} = \qty{0.0143}{K/W}$.
4. The resistance for the same area is the same when $d/k$ is the same. So $d = 0.20 \times 0.039/1.4 = \qty{0.0056}{m}$, less than \qty{6}{mm}.
5. The whole is \qty{0.4}{K/W}, so $\Phi = 20/0.4 = \qty{50}{W}$. The layers take $50 \times 0.1 = \qty{5}{K}$ and $50 \times 0.3 = \qty{15}{K}$.
:::

::: answer chk:htr-contact
1. Both have the same $b$, so the contact is halfway, at \qty{50}{°C}.
2. The tile has a much larger effusivity than the rug, which is full of air. So it pulls the skin closer to \qty{20}{°C}. A thermometer reads \qty{20}{°C} on both.
3. $b = \sqrt{1.4 \times 2300 \times 880} = \qty{1680}{J/(m^2 K s^{1/2})}$. Then $T_\mathrm{c} = (1180 \times 33 + 1680 \times 20)/(1180 + 1680) = \qty{25.4}{°C}$.
4. The time grows as the square of the depth, so it takes $9t$.
5. At the temperature of the skin, about \qty{33}{°C}. Then no heat flows into either.
:::

::: answer chk:htr-convection
1. The radiator warms the air near the floor. This air rises, meets the cold air that sinks from the window, and stirs the whole room. The air conditioner cools the air near the ceiling, which sinks and stirs the room too. The other way round, the warm air would stay at the ceiling and the cold air on the floor.
2. $\Phi = 8.0 \times 0.50 \times 40 = \qty{160}{W}$.
3. By $\delta = k/h$ it is $0.026/8.0 = \qty{3.3}{mm}$ before and $0.026/40 = \qty{0.65}{mm}$ after.
4. $C = 0.33 \times 4186 = \qty{1380}{J/K}$, so $\tau = 1380/(10 \times 0.030) = \qty{4600}{s}$, about 77 minutes.
5. It stays at \qty{10}{°C}. The wind raises $h$, but with no difference of temperature there is no heat flow.
:::

::: answer chk:htr-radiation
1. $1.1^4 = 1.46$, so by \qty{46}{\%}.
2. $\Phi = 0.92 \times \const{sigma} \times 1.5 \times (333.15^4 - 293.15^4) = \qty{386}{W}$.
3. The wall is warmer than your cheek is used to, and it radiates. The radiation crosses the gap and is absorbed by your skin at once.
4. The bright film absorbs little of the radiation of the body and sends out little to the cold outside. The foil also stops the wind and the vapour of the skin. It works only with some air between the foil and the skin.
5. The kettle is bright metal, and most of what the lens receives is the reflected radiation of the kitchen. Stick a piece of paper tape on it and read that.
:::

::: answer chk:htr-heat-equation
1. Neither. On a straight line $\partial^2T/\partial x^2 = 0$, so as much heat leaves each place as comes in.
2. Three times the thickness takes nine times the time, about 90 minutes.
3. $e^{-x/\ell} = 0.05$ at $x = \ell\ln 20 = 3.0 \times \qty{10}{cm} = \qty{30}{cm}$. Below that depth the day is hardly felt, and a burrow keeps nearly one temperature.
4. The stone. It must be warmed itself, so the heat of the afternoon comes through hours later, when the night is cool. The foam stores hardly any heat, and the inner side follows the outer one closely.
5. At $x/\ell = \pi/2$, where the cosine is zero for the first time. For the year that is \qty{3.0}{m} in dry soil.
:::

::: answer chk:htr-cup-lab
1. The loss through the wall depends on the temperature of the mug. At the same temperature both walls lose the same, and the difference of the rates is due only to evaporation.
2. With the lid from minute 20 to minute 50, so 30 minutes. The open mug passes the two temperatures near minutes 11 and 31, so it needs about 19 minutes.
3. Shorter. Half the water has little more than half the heat capacity of the full mug, while the surface shrinks by much less.
4. With the lid it goes to the temperature of the room. The open one ends a little below it, because the water goes on evaporating as long as the air is not saturated.
:::

## Exercises

::: answer exr:htr-box
(a) \qty{24}{W}. (b) \qty{2.1}{MJ}. (c) \qty{6.3}{kg}.
:::

::: solution exr:htr-box
(a) By @eq:htr-fourier, $\Phi = 0.027 \times 0.90 \times 30/0.030 = \qty{24.3}{W}$. (b) A day has \qty{86400}{s}, so $Q = 24.3 \times 86400 = \qty{2.10e6}{J}$. (c) $2.10 \times 10^6/(334 \times 10^3) = \qty{6.3}{kg}$. The air at the faces adds a little resistance that we left out, so somewhat less ice melts. Opening the lid costs more than the walls do.
:::

::: answer exr:htr-read-profile
(a) The middle layer. (b) \qty{5.6}{W/m^2}. (c) \qty{0.28}{W/(m.K)} on the left and \qty{0.14}{W/(m.K)} on the right.
:::

::: solution exr:htr-read-profile
(a) The figure gives differences of 2, 14 and \qty{4}{K}. The same flux crosses each layer, so the layer with the largest difference has the largest resistance: the middle one. (b) $q = 0.040 \times 14/0.10 = \qty{5.6}{W/m^2}$. (c) The conductivity is $k = qd/\Delta T$. That is $5.6 \times 0.10/2 = \qty{0.28}{W/(m.K)}$ for the left layer and $5.6 \times 0.10/4 = \qty{0.14}{W/(m.K)}$ for the right one.
:::

::: answer exr:htr-igloo
About \qty{-5}{°C}. The wall does not melt.
:::

::: solution exr:htr-igloo
For one square metre the resistances are \qty{0.13}{m^2 K/W} inside, $0.30/0.19 = \qty{1.58}{m^2 K/W}$ in the snow and \qty{0.04}{m^2 K/W} outside, together \qty{1.75}{m^2 K/W}. For \qty{14}{m^2} that is $1.75/14 = \qty{0.125}{K/W}$. In the steady state the \qty{200}{W} of the two people crosses the wall, so the inside is $200 \times 0.125 = \qty{25}{K}$ warmer than the outside, at about \qty{-5}{°C}. The inner face of the snow is about \qty{2}{K} colder still, well below the melting point. With a lamp or a stove the inner face would melt.
:::

::: answer exr:htr-bridge
(a) \qty{7.6}{W}. (b) \qty{12}{W}, through about a thousandth of the area. (c) The plastic puts a large resistance in series with the steel.
:::

::: solution exr:htr-bridge
(a) $\Phi = 0.038 \times 1.0 \times 20/0.10 = \qty{7.6}{W}$. (b) Five bolts have the area $5\pi \times (\qty{0.0080}{m})^2 = \qty{1.005e-3}{m^2}$, a thousandth of that of the wool. They pass $60.5 \times 1.005 \times 10^{-3} \times 20/0.10 = \qty{12.2}{W}$. The two ways are side by side, so the panel loses \qty{19.8}{W}, 2.6 times as much as the wool by itself. In a real wall the heat must first gather towards the bolts through the layers around them, so the loss is somewhat smaller. (c) The plastic lies in the way of the steel, in series. Its conductivity is hundreds of times smaller, so a few millimetres of it have a larger resistance than the whole bolt. Builders call such a bolt a *thermal bridge*.
:::

::: answer exr:htr-wind-window
(a) About \qty{16}{\%} and \qty{7}{\%}. (b) By less than \qty{1}{\%}. (c) Cold air that leaks in.
:::

::: solution exr:htr-wind-window
(a) The resistance of the outer layer falls from \qty{0.040}{m^2 K/W} to $1/60 = \qty{0.0167}{m^2 K/W}$. For the single pane the sum falls from \qty{0.1729}{m^2 K/W} to \qty{0.1495}{m^2 K/W}, so the loss grows by the factor $0.1729/0.1495 = 1.16$. For the double pane it falls from \qty{0.3457}{m^2 K/W} to \qty{0.3224}{m^2 K/W}, a factor of 1.07. (b) The brick, the wool and the two layers of air make \qty{3.107}{m^2 K/W}, and the sum falls to \qty{3.084}{m^2 K/W}. The loss grows by \qty{0.8}{\%}. The outer layer is a tiny part of the whole. (c) The wind presses cold air in through the gaps round windows and doors, and warm air leaves on the other side of the house. That loss does not go through the walls at all, so strips of foam in the gaps help more than thicker glass.
:::

::: answer exr:htr-floors
(a) Cork \qty{32}{°C}, oak \qty{29}{°C}, concrete \qty{25}{°C}. (b) All feel alike. (c) Concrete.
:::

::: solution exr:htr-floors
(a) The figure gives about \qty{32}{°C} for cork, \qty{29}{°C} for oak and \qty{25}{°C} for concrete, so cork feels the warmest and concrete the coldest. (b) At \qty{33}{°C} the floor has the temperature of the skin, so no heat flows and all three feel neutral. (c) The heat of the pipes has to cross the floor by conduction. Concrete has the largest $k$ of the three, about 36 times that of cork, so it needs the smallest difference of temperature. A thick cork floor over the pipes would keep the heat in the ground.
:::

::: answer exr:htr-sauna
(a) \qty{49}{°C}. (b) \qty{82}{°C}. (c) Of wood.
:::

::: solution exr:htr-sauna
(a) $T_\mathrm{c} = (1180 \times 33 + 470 \times 90)/(1180 + 470) = \qty{49}{°C}$, hot but bearable for a moment. The wood under you then cools, since it has only a thin warm layer to give. (b) $T_\mathrm{c} = (1180 \times 33 + 7490 \times 90)/(1180 + 7490) = \qty{82}{°C}$. (c) The steel brings the skin above \qty{60}{°C} at once, and the wood does not. So the handle is of wood, and nails are sunk below its surface.
:::

::: answer exr:htr-tongue
(a) \qty{-12.5}{°C} for steel and \qty{19}{°C} for oak. (b) It freezes on the steel and stays liquid on the wood. (c) The ice grips the pits of the metal and the bumps of the tongue, and it is stronger than the skin.
:::

::: solution exr:htr-tongue
(a) For steel $T_\mathrm{c} = (1180 \times 35 - 7490 \times 20)/(1180 + 7490) = \qty{-12.5}{°C}$. For oak $T_\mathrm{c} = (1180 \times 35 - 470 \times 20)/(1180 + 470) = \qty{19}{°C}$. (b) On the steel the surface goes far below \qty{0}{°C}, and the thin film of water freezes at once. On the oak it stays liquid. (c) The ice has grown into the small pits of the metal and between the bumps of the tongue, and it is stronger than the skin. Warm water brings heat faster than the steel can carry it away, and melts the film. The estimate leaves out the heat that the film gives up as it freezes, which slows the freezing a little.
:::

::: answer exr:htr-uptake-ratio
(a) See the solution. (b) About 3. (c) $Q/A \approx b_1 (T_1 - T_2)\sqrt{t}$.
:::

::: solution exr:htr-uptake-ratio
(a) By @eq:htr-uptake the finger loses about $b_1(T_1 - T_\mathrm{c})\sqrt{t}$ from each square metre. From @eq:htr-contact,
$$ T_1 - T_\mathrm{c} = \frac{(b_1 + b_2)T_1 - b_1T_1 - b_2T_2}{b_1 + b_2} = \frac{b_2\,(T_1 - T_2)}{b_1 + b_2} , $$
and the product is the formula. (b) The factor $b_1b_2/(b_1 + b_2)$ is $1180 \times 7490/8670 = 1019$ for steel and $1180 \times 470/1650 = 336$ for oak. The ratio is 3.0, not 88. (c) For large $b_2$ the factor becomes $b_1$. The surface of the skin then has the temperature of the metal. What limits the loss is how fast the finger itself can bring heat to its surface. No metal can take more.
:::

::: answer exr:htr-flask
(a) \qty{23.5}{h} and \qty{0.0495}{W/K}. (b) \qty{3.7}{W}. (c) \qty{47}{°C}. (d) By radiation across the vacuum, and by conduction through the stopper and the neck.
:::

::: solution exr:htr-flask
(a) The excess falls from \qty{75}{K} to \qty{45}{K} in \qty{12}{h}. By @eq:htr-cooling $\tau = \qty{12}{h}/\ln(75/45) = \qty{23.5}{h}$, or \qty{84600}{s}. With $C = \qty{4186}{J/K}$, @eq:htr-tau gives $hA = C/\tau = \qty{0.0495}{W/K}$. (b) $0.0495 \times 75 = \qty{3.7}{W}$. (c) Each 12 hours multiply the excess by $45/75 = 0.60$. After 24 hours it is $75 \times 0.60^2 = \qty{27}{K}$, so the water is at \qty{47}{°C}. (d) Radiation crosses the vacuum, and the makers give the walls a mirror finish to make it weak. Heat is also conducted through the stopper and up the thin steel of the neck, where the two walls meet.
:::

::: answer exr:htr-steel-ball
(a) \qty{126}{s}. (b) After \qty{281}{s}. (c) The difference inside is less than \qty{2}{\%} of that outside. (d) No.
:::

::: hint exr:htr-steel-ball
The volume of a ball is $\tfrac43\pi r^3$ and its surface $4\pi r^2$. For (c), the same flux density leaves the surface and arrives at it from inside. Compare $q = h\,\Delta T_\text{outside}$ with $q \approx k\,\Delta T_\text{inside}/r$.
:::

::: solution exr:htr-steel-ball
(a) The heat capacity is $C = \rho c \times \tfrac43\pi r^3$ and the surface is $A = 4\pi r^2$. So @eq:htr-tau gives
$$ \tau = \frac{\rho c \times \tfrac43\pi r^3}{h \times 4\pi r^2} = \frac{\rho c\, r}{3h} = \frac{7900 \times 477 \times 0.0050}{3 \times 50}\ \mathrm{s} = \qty{126}{s} . $$
(b) The excess falls from \qty{280}{K} to \qty{30}{K}, so $t = 125.6 \times \ln(280/30) = \qty{281}{s}$. (c) At the surface the flux density is $h\,\Delta T_\text{outside}$. Inside, over a distance of about $r$, it is about $k\,\Delta T_\text{inside}/r$. The two are equal, so
$$ \frac{\Delta T_\text{inside}}{\Delta T_\text{outside}} \approx \frac{hr}{k} = \frac{50 \times 0.0050}{14.9} = 0.017 . $$
The ball has nearly one temperature, and the law holds. (d) In the oil the ratio is $1000 \times 0.0050/14.9 = 0.34$. The surface is then much colder than the middle, so one temperature cannot describe the ball. The ratio $hr/k$ is a form of the Biot number of B1, Chapter 6.
:::

::: answer exr:htr-can
(a) About 60 minutes and 20 minutes. (b) About 87 and 29 minutes. (c) About 9 and \qty{26}{W/(m^2 K)}. (d) About 3 hours and 1 hour.
:::

::: solution exr:htr-can
(a) The excess starts at \qty{40}{K}, so half of it is left at \qty{40}{°C}. The curves pass \qty{40}{°C} after about 60 minutes in still air and about 20 minutes in front of the fan. (b) The excess halves in $\tau\ln 2$, so $\tau = 60/0.693 = 87$ minutes and $\tau = 20/0.693 = 29$ minutes. (c) $C = 0.33 \times 4186 = \qty{1380}{J/K}$. By @eq:htr-tau, $h = C/(A\tau)$. That gives $1380/(0.030 \times 87 \times 60) = \qty{8.8}{W/(m^2 K)}$ for still air and $1380/(0.030 \times 29 \times 60) = \qty{26}{W/(m^2 K)}$ for the fan. (d) At \qty{25}{°C} an excess of \qty{5}{K} is left, an eighth of \qty{40}{K}. That takes three halvings: 180 minutes, and 60 minutes.
:::

::: answer exr:htr-frost
(a) \qty{80}{W/m^2}. (b) Both are about \qty{44}{W/m^2}. (c) The roof above radiates like the air, at about \qty{3}{°C}. (d) The wind raises $h$.
:::

::: solution exr:htr-frost
(a) By @eq:htr-radiation $q = 0.90 \times \const{sigma} \times (276.15^4 - 255.15^4) = \qty{80}{W/m^2}$. (b) At \qty{-6}{°C} the roof radiates $0.90 \times \const{sigma} \times (267.15^4 - 255.15^4) = \qty{44}{W/m^2}$ net. The air gives it $5 \times 9 = \qty{45}{W/m^2}$. The two agree within a few percent, so the balance is close to this temperature. It lies below \qty{0}{°C}, and the vapour of the air settles on the metal as frost. (c) The roof above has the temperature of the air. It sends down as much as the car sends up, so the net flow at \qty{3}{°C} is zero and the car stays at \qty{3}{°C}. (d) With $h = \qty{30}{W/(m^2 K)}$ the air gives the roof six times as much for each kelvin. The balance then lies only about \qty{2}{K} below the air, still above freezing.
:::

::: answer exr:htr-ir-pan
(a) That of the steel. (b) 0.13. (c) \qty{88}{°C}, if the room stays the same. (d) The emissivity of bright metal is small and uncertain, so the reading would be too.
:::

::: solution exr:htr-ir-pan
(a) The bright steel cannot be at \qty{33}{°C} with water of \qty{88}{°C} behind it. It has a low emissivity, and the lens gets mostly reflected radiation of the kitchen. Water, wood and ice have $\varepsilon$ of 0.8 to 0.98, and their readings are close. (b) As in the lab,
$$ \varepsilon = 0.95 \times \frac{306.15^4 - 294.15^4}{361.15^4 - 294.15^4} = 0.13 . $$
(c) Now the device uses the true emissivity, and it shows the true \qty{88}{°C}. (d) With $\varepsilon = 0.13$ only an eighth of the signal comes from the pot. A scratch, a film of grease or a warm body that is mirrored in the steel changes the reading by many degrees. The tape has $\varepsilon$ near 0.95, whatever is under it.
:::

::: answer exr:htr-shield
(a) $J_1 = \varepsilon\sigma T_1^4 + (1 - \varepsilon)J_2$, and the same with 1 and 2 exchanged. (b) See the solution. (c) By 2. (d) The flow falls by a factor of 21.
:::

::: hint exr:htr-shield
The net flux density is $q = J_1 - J_2$. Subtract the two equations. For (c), the sheet settles at a temperature at which it takes in as much as it gives out. Write the flow through each of the two gaps, and add.
:::

::: solution exr:htr-shield
(a) What leaves the first wall is its own radiation and the reflected share of what the second sends: $J_1 = \varepsilon\sigma T_1^4 + (1 - \varepsilon)J_2$. In the same way $J_2 = \varepsilon\sigma T_2^4 + (1 - \varepsilon)J_1$. (b) The net flux density is $q = J_1 - J_2$. The difference of the two equations is $q = \varepsilon\sigma(T_1^4 - T_2^4) - (1 - \varepsilon)q$. So $q\,(2 - \varepsilon) = \varepsilon\sigma(T_1^4 - T_2^4)$, and division by $\varepsilon$ gives the formula. (c) Let the sheet be at $T_\mathrm{m}$. The same $q'$ crosses both gaps, so $q'(2/\varepsilon - 1)$ equals $\sigma(T_1^4 - T_\mathrm{m}^4)$ and also $\sigma(T_\mathrm{m}^4 - T_2^4)$. Add the two, and $T_\mathrm{m}$ drops out: $2q'(2/\varepsilon - 1) = \sigma(T_1^4 - T_2^4)$. The flow falls to one half. (d) Each gap acts like a resistance for the difference of the fourth powers. Twenty sheets make 21 gaps, so the flow falls to $1/21$ of that without sheets.
:::

::: answer exr:htr-rod
(a) A cools, B does neither, C warms. (b) At B, about \qty{8.5e4}{W/m^2}. (c) The hump gets lower and wider. In the end the rod has one temperature everywhere.
:::

::: solution exr:htr-rod
(a) By @eq:htr-heat-equation the sign of the bend decides. At A the curve bends downward, so A cools. At C it bends upward, so C warms. B lies where the curve changes from one bend to the other. There $\partial^2T/\partial x^2 = 0$, and the temperature stays for the moment. (b) The flux density goes with the slope. The slope is zero at A, small at C and steepest at B. The dashed line falls by about \qty{3.6}{K} on each centimetre, so $q = 237 \times 360 = \qty{8.5e4}{W/m^2}$. (c) The top sinks and the feet rise, while the area under the curve stays the same, since no heat leaves an insulated rod. After a long time the line is flat, a little above the temperature that the ends had at first.
:::

::: answer exr:htr-pipe
(a) \qty{-10}{°C}. (b) At least \qty{2.1}{m}. (c) About 64 days.
:::

::: solution exr:htr-pipe
(a) $5 - 15 = \qty{-10}{°C}$. (b) The swing at the depth of the pipe must stay below \qty{5}{K}, a third of that at the surface. So $e^{-x/\ell} = 1/3$, and $x = \ell\ln 3 = 1.9 \times 1.10 = \qty{2.1}{m}$. (c) The delay is $x/\ell = 1.10$ radians, which is $1.10/(2\pi) \times 365 = \qty{64}{d}$. The pipe is coldest about two months after the coldest day of the winter.
:::

::: answer exr:htr-well
(a) See the solution. (b) \qty{6.0}{m} and \qty{31}{cm}. (c) \qty{4}{\%}. (d) \qty{8.5}{m}.
:::

::: solution exr:htr-well
(a) At $x = \pi\ell$ the cosine in @eq:htr-ground is $\cos(\omega t - \pi) = -\cos\omega t$. So the ground there is above its mean when the surface is below it, and the largest value comes when the surface is coldest. (b) $\pi \times \qty{1.9}{m} = \qty{6.0}{m}$ for the year and $\pi \times \qty{10}{cm} = \qty{31}{cm}$ for the day. (c) $e^{-\pi} = 0.043$, about \qty{4}{\%}. With a swing of \qty{10}{K} at the surface that leaves \qty{0.4}{K}. (d) By @eq:htr-ell $\ell$ grows as $\sqrt{D}$, so the depth grows by $\sqrt{2} = 1.41$, to $6.0 \times 1.41 = \qty{8.5}{m}$.
:::

::: answer exr:htr-lab-scale
(a) \qty{19}{kJ}. (b) \qty{54}{kJ}. (c) About \qty{35(2)}{\%}. (d) Yes.
:::

::: solution exr:htr-lab-scale
(a) $\qty{0.008}{kg} \times \qty{2.36e6}{J/kg} = \qty{18.9}{kJ}$. (b) The mug cools from \qty{72.94}{°C} to \qty{30.13}{°C}, so it loses $1270 \times 42.81 = \qty{54.4}{kJ}$. (c) $18.9/54.4 = 0.35$. The scale may be wrong by half a gram, \qty{6}{\%} of the \qty{8}{g}, so the share is \qty{35(2)}{\%}. (d) The shares from the rates go from \qty{41}{\%} when the water is hot to \qty{28}{\%} at the end. The mean over the run should lie near the middle of this range, and it does.
:::

::: answer exr:htr-oil
(a) About 25, 40 and 39 minutes. (b) The second. (c) A little over a third. (d) The film of fat stops the evaporation.
:::

::: solution exr:htr-oil
(a) The curves pass \qty{50}{°C} after about 25 minutes for the open mug, 40 for the mug with the lid and 39 for the mug with the oil. (b) The film of oil is less than a millimetre thick and holds no warm air. Still it slows the cooling almost as much as the lid does. What both have in common is that they stop the vapour, so the second friend is right. (c) Over the same range of temperature each mug gives off the same heat, in 25 minutes or in 40. Without evaporation the open mug would lose in 25 minutes only about $25/40 = 0.63$ of this heat. The rest, about \qty{37}{\%}, went with the vapour. (d) The drops spread into a film of fat, and the soup below it can no longer evaporate. It keeps its heat, and no steam warns you.
:::
