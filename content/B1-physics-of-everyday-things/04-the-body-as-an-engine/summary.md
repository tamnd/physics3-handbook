---
title: Summary
---

- Food energy. The food energy of a food is the energy that the body can get from it. With the mean factors of the rules for labels, $E = \sum_i f_i m_i$ (@eq:bdy-food-energy): $\qty{37}{kJ/g}$ for fat, $\qty{17}{kJ/g}$ for carbohydrate and protein, $\qty{29}{kJ/g}$ for alcohol and $\qty{8}{kJ/g}$ for fibre. The factors hold to some percent for the foods of a normal diet; for a banana they give 6 percent more than the food table. One kilocalorie is $\qty{4.184}{kJ}$. At the efficiency $\eta$, a food energy $E$ lifts a body of mass $m$ at most by $h = \eta E/(m\const{g})$ (@eq:bdy-climb): a banana of $\qty{118}{g}$ lifts a person of $\qty{60}{kg}$ by $\qty{186}{m}$ at $\eta = 0.25$. A day of $\qty{2000}{kcal}$ is a mean power of $\qty{96.9}{W}$ (@eq:bdy-mean-power), and nearly all of it leaves the body as heat (@sec:bdy-food-energy).
- The metabolic rate. The basal metabolic rate is the power of a person who lies awake at rest, in a room neither warm nor cold, some hours after a meal. The formula of Mifflin and his colleagues (@eq:bdy-mifflin) gives it from the mass, the height, the age and the sex, for healthy adults of 19 to 78 years, with $R^2 = 0.71$. A woman of 20 years, $\qty{60}{kg}$ and $\qty{165}{cm}$ has $\qty{1370}{kcal/d}$, or $\qty{66.3}{W}$. An activity of $n$ MET has the power $1.162\,n\,m\ \unit{W/kg}$ (@eq:bdy-met), a mean over many adults: a run of $\qty{30}{min}$ at 10 MET uses $\qty{1.464}{MJ}$ for $\qty{70}{kg}$. Over the masses of mammals and birds at rest, the basal rate follows $m^{3/4}$ (@eq:bdy-kleiber), so a small animal uses more power for each kilogram (@sec:bdy-metabolic-rate).
- The efficiency of the muscles. The muscle efficiency is the work on the outside over the food energy used, $\eta = P_\mathrm{mech}/P_\mathrm{m}$ for a steady activity (@eq:bdy-efficiency). The gross efficiency counts all the energy used; the net efficiency takes away the energy used at rest, and it is larger. A cyclist has a gross efficiency of 0.20 to 0.25 at a hard effort, so of $\qty{833}{W}$ of food power at $\qty{200}{W}$ on the pedals, $\qty{633}{W}$ becomes heat. A stair climb with the oxygen measured gives a net efficiency of $0.254$. In the model of the upside down pendulum, with the mass at the hip and a stiff leg that can only push, a walk needs $\mathrm{Fr} = v^2/(\const{g}L) \le 1$ (@eq:bdy-froude, @eq:bdy-walk-limit). People change to a run near $\mathrm{Fr} = 0.5$, and in a simulator at 1.0 to 0.4 times the gravity of the Earth at a nearly fixed Froude number (@sec:bdy-efficiency).
- Keeping warm. The heat made in the body leaves by convection, radiation and evaporation, and the rest is stored (@eq:bdy-heat-balance). Convection is $h_\mathrm{c} A (T_\mathrm{s} - T_\mathrm{a})$ (@eq:bdy-convection), with $h_\mathrm{c} = \qty{3.4}{W/(m^2 K)}$ in still air and $10.3\,v^{0.6}$ in a wind up to $\qty{5.0}{m/s}$, measured on a manikin indoors. Skin radiates with $\varepsilon = 0.98$, whatever its colour (@eq:bdy-radiation); for a small difference of temperature $h_\mathrm{r} = 4\varepsilon\const{sigma} T^3$ (@eq:bdy-radiation-linear), and the whole body gives $\qty{4.5}{W/(m^2 K)}$. A naked person at rest in still air is in balance near $\qty{28.8}{°C}$. Above the skin temperature only sweat cools, at the rate $P_\mathrm{evap}/L_\mathrm{v}$ with $L_\mathrm{v} = \qty{2.42}{MJ/kg}$ (@eq:bdy-sweat), and only if it evaporates: the cyclist at $\qty{35}{°C}$ needs $\qty{0.942}{kg/h}$. Clothes add a resistance in series with the air (@eq:bdy-clothes), and 1 clo is $\qty{0.155}{m^2 K/W}$. The wind chill (@eq:bdy-wind-chill) holds for air at or below $\qty{0}{°C}$ and winds from $\qty{5}{km/h}$, and it is not the temperature of anything (@sec:bdy-keeping-warm).
- The heart and the breath. A pump that moves the flow $Q$ against the pressure difference $\Delta p$ has the power $\Delta p\,Q$ (@eq:bdy-heart-power), when the speed of the liquid is the same at the inlet and the outlet. The cardiac output is $Q = f_\mathrm{H} V_\mathrm{s}$ (@eq:bdy-cardiac-output), about $\qty{5.25}{L/min}$ at rest. With the mean arterial pressure of $\qty{93.3}{mmHg}$ the left heart gives $\qty{1.09}{W}$, about one percent of the resting power, and $\qty{0.871}{J}$ for each beat; the area of the loop of pressure and volume is the work of one beat. By the formula of Weir each litre of oxygen gives $\qty{19.73}{kJ}$ to $\qty{21.12}{kJ}$ from fat to carbohydrate, and $P_\mathrm{m} = e_{\mathrm{O_2}}\dot V_{\mathrm{O_2}}$ (@eq:bdy-oxygen-power) with the model value $\qty{20.3}{kJ/L}$ (@sec:bdy-heart-and-breath).
- The lab. Stepping on a step of height $h$ for three minutes gives $P_\mathrm{mech}$ from the climbs, and a straight line of the heart rate through rest at 1.0 MET and brisk walking at 4.8 MET gives the net metabolic power (@eq:bdy-step-net). The simulated sample record, $\qty{70}{kg}$ on a step of $\qty{0.25}{m}$, gives $P_\mathrm{mech} = \qty{68.7}{W}$, $P_\mathrm{net} = \qty{393}{W} \pm \qty{56}{W}$ and $\eta_\mathrm{net} = 0.17 \pm 0.03$. The MET values, not the heart rates, set most of the error (@lab:bdy-step-test).
- Misconceptions. Most of the food energy of a day goes to the body at rest, not to exercise. The muscles turn most of the food energy into heat. Sweat that drips does not cool. A heavy body needs more food at rest, not less. A coat makes no heat; it slows the flow of heat. The power follows the oxygen used, not the oxygen breathed in (@sec:bdy-misconceptions).

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| food energy from the nutrients | $E$ | $\sum_i f_i m_i$ | $\mathrm{kJ}$ |
| largest height of a climb on a food energy | $h$ | $\eta E/(m\const{g})$ | $\mathrm{m}$ |
| mean power over a time | $\bar P$ | $E/t$ | $\mathrm{W}$ |
| basal metabolic rate, healthy adults | $P_\mathrm{B}$ | $10\,m + 6.25\,h - 5\,a + s$, with $m$ in kg, $h$ in cm, $a$ in years | $\mathrm{kcal/d}$ |
| metabolic power of an activity of $n$ MET | $P_\mathrm{m}$ | $1.162\,n\,m$, with $m$ in kg | $\mathrm{W}$ |
| basal rate of mammals and birds | $P_\mathrm{B}$ | $\propto m^{3/4}$ | $\mathrm{W}$ |
| muscle efficiency, steady activity | $\eta$ | $P_\mathrm{mech}/P_\mathrm{m}$ | $1$ |
| Froude number | $\mathrm{Fr}$ | $v^2/(\const{g}L)$ | $1$ |
| fastest walk of the pendulum model | $v_\mathrm{max}$ | $\sqrt{\const{g}L}$ | $\mathrm{m/s}$ |
| heat stored in the body | $P_\mathrm{store}$ | $P_\mathrm{m} - P_\mathrm{mech} - P_\mathrm{conv} - P_\mathrm{rad} - P_\mathrm{evap}$ | $\mathrm{W}$ |
| heat flow by convection | $P_\mathrm{conv}$ | $h_\mathrm{c} A (T_\mathrm{s} - T_\mathrm{a})$ | $\mathrm{W}$ |
| net heat flow by radiation | $P_\mathrm{rad}$ | $\varepsilon \const{sigma} A_\mathrm{r} (T_\mathrm{s}^4 - T_\mathrm{w}^4)$ | $\mathrm{W}$ |
| radiative heat transfer coefficient | $h_\mathrm{r}$ | $4\varepsilon\const{sigma} T^3$ | $\mathrm{W/(m^2\,K)}$ |
| sweat rate that removes a heat flow | $\dot m_\mathrm{sw}$ | $P_\mathrm{evap}/L_\mathrm{v}$ | $\mathrm{kg/s}$ |
| dry heat flow through clothes | $P$ | $A (T_\mathrm{s} - T_\mathrm{a})/(R_\mathrm{cl} + 1/(h_\mathrm{c} + h_\mathrm{r}))$ | $\mathrm{W}$ |
| wind chill, air at or below $\qty{0}{°C}$ | $T_\mathrm{wc}$ | $13.12 + 0.6215\,\theta - 11.37\,u^{0.16} + 0.3965\,\theta\,u^{0.16}$ | $^\circ\mathrm{C}$ |
| power of a pump | $P$ | $\Delta p\,Q$ | $\mathrm{W}$ |
| cardiac output | $Q$ | $f_\mathrm{H} V_\mathrm{s}$ | $\mathrm{m^3/s}$ |
| energy of a litre of oxygen | $e_{\mathrm{O_2}}$ | $3.941 + 1.106\,\mathrm{RQ}$ | $\mathrm{kcal/L}$ |
| metabolic power from the oxygen used | $P_\mathrm{m}$ | $e_{\mathrm{O_2}}\dot V_{\mathrm{O_2}}$ | $\mathrm{W}$ |
| net metabolic power of stepping | $P_\mathrm{net}$ | $(P_\mathrm{walk} - P_\mathrm{rest})(f_\mathrm{step} - f_\mathrm{rest})/(f_\mathrm{walk} - f_\mathrm{rest})$ | $\mathrm{W}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_i$ | the energy factor of nutrient $i$, the food energy of each gram | @sec:bdy-food-energy |
| $m_i$ | the mass of nutrient $i$ in a food | @sec:bdy-food-energy |
| $\bar P$ | the mean power over a time | @sec:bdy-food-energy |
| $P_\mathrm{m}$ | the metabolic rate, the power that the body uses | @sec:bdy-metabolic-rate |
| $P_\mathrm{B}$ | the basal metabolic rate | @sec:bdy-metabolic-rate |
| $a$ | the age of a person | @sec:bdy-metabolic-rate |
| $s$ | the constant for the sex in the formula of the basal rate | @sec:bdy-metabolic-rate |
| $n$ | the MET value of an activity | @sec:bdy-metabolic-rate |
| $\eta$ | the muscle efficiency | @sec:bdy-efficiency |
| $E_\mathrm{in}$ | the food energy used for a work | @sec:bdy-efficiency |
| $P_\mathrm{mech}$ | the mechanical power on the outside | @sec:bdy-efficiency |
| $L$ | the length of the leg | @sec:bdy-efficiency |
| $\mathrm{Fr}$ | the Froude number $v^2/(\const{g}L)$ | @sec:bdy-efficiency |
| $v_\mathrm{max}$ | the fastest walk of the pendulum model | @sec:bdy-efficiency |
| $P_\mathrm{conv}$ | the heat flow out of the body by convection | @sec:bdy-keeping-warm |
| $P_\mathrm{rad}$ | the heat flow out of the body by radiation | @sec:bdy-keeping-warm |
| $P_\mathrm{evap}$ | the heat flow out of the body by evaporation | @sec:bdy-keeping-warm |
| $P_\mathrm{store}$ | the rate at which the body gains heat | @sec:bdy-keeping-warm |
| $h_\mathrm{c}$ | the convective heat transfer coefficient | @sec:bdy-keeping-warm |
| $h_\mathrm{r}$ | the radiative heat transfer coefficient | @sec:bdy-keeping-warm |
| $A$ | the area of the skin | @sec:bdy-keeping-warm |
| $A_\mathrm{r}$ | the radiating area of the skin | @sec:bdy-keeping-warm |
| $T_\mathrm{s}$ | the temperature of the skin | @sec:bdy-keeping-warm |
| $T_\mathrm{a}$ | the temperature of the air | @sec:bdy-keeping-warm |
| $T_\mathrm{w}$ | the temperature of the walls | @sec:bdy-keeping-warm |
| $\varepsilon$ | the emissivity of the skin | @sec:bdy-keeping-warm |
| $\dot m_\mathrm{sw}$ | the sweat rate, the mass of water that evaporates each second | @sec:bdy-keeping-warm |
| $L_\mathrm{v}$ | the latent heat of evaporation of water | @sec:bdy-keeping-warm |
| $R_\mathrm{cl}$ | the thermal resistance of the clothes | @sec:bdy-keeping-warm |
| $T_\mathrm{wc}$ | the wind chill | @sec:bdy-keeping-warm |
| $v_{10}$ | the wind speed at a height of $\qty{10}{m}$ | @sec:bdy-keeping-warm |
| $\theta$ | the air temperature in degrees Celsius, as a pure number | @sec:bdy-keeping-warm |
| $u$ | the wind speed at $\qty{10}{m}$ in kilometres per hour, as a pure number | @sec:bdy-keeping-warm |
| $\Delta p$ | the pressure difference across a pump | @sec:bdy-heart-and-breath |
| $Q$ | the volume flow rate, the cardiac output | @sec:bdy-heart-and-breath |
| $f_\mathrm{H}$ | the heart rate | @sec:bdy-heart-and-breath |
| $V_\mathrm{s}$ | the stroke volume of the heart | @sec:bdy-heart-and-breath |
| $\mathrm{RQ}$ | the respiratory quotient | @sec:bdy-heart-and-breath |
| $\dot V_{\mathrm{O_2}}$ | the volume of oxygen used each second | @sec:bdy-heart-and-breath |
| $\dot V_{\mathrm{CO_2}}$ | the volume of carbon dioxide given off each second | @sec:bdy-heart-and-breath |
| $e_{\mathrm{O_2}}$ | the energy set free by each litre of oxygen | @sec:bdy-heart-and-breath |
| $f_\mathrm{rest}$ | the heart rate at rest | @sec:bdy-step-lab |
| $f_\mathrm{walk}$ | the heart rate after brisk walking | @sec:bdy-step-lab |
| $f_\mathrm{step}$ | the heart rate after the stepping | @sec:bdy-step-lab |
| $P_\mathrm{rest}$ | the metabolic power at rest, 1.0 MET | @sec:bdy-step-lab |
| $P_\mathrm{walk}$ | the metabolic power of brisk walking, 4.8 MET | @sec:bdy-step-lab |
| $P_\mathrm{net}$ | the metabolic power above rest | @sec:bdy-step-lab |
| $\eta_\mathrm{net}$ | the net efficiency | @sec:bdy-step-lab |
