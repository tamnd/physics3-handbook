---
title: The heart and the breath
---

The food energy of the body is set free in the cells, and the cells need oxygen to do it. The lungs take the oxygen from the air, and the heart pumps the blood that carries it. In this section we find the power of the heart as a pump, and we see how the oxygen that a person breathes in measures the metabolic power.

## The heart as a pump

A pump that pushes a volume $V$ of liquid from a low pressure into a high one does work on it. Think of a piston of area $S$ that moves a distance $d$ against a pressure difference $\Delta p$: the force is $\Delta p\, S$, the work is $\Delta p\, S d$, and $S d = V$. So the work is $\Delta p\, V$, and a pump that moves the volume flow rate $Q$ has the power
$$ P = \Delta p\, Q . $$ {#eq:bdy-heart-power}
This holds when the speed of the liquid is the same where it enters and where it leaves. In the heart the blood leaves faster than it enters, but its kinetic energy is small at rest, and we neglect it.

The heart beats $f_\mathrm{H}$ times a minute and pushes out the stroke volume $V_\mathrm{s}$ at each beat. The volume flow rate of the left heart, the cardiac output, is
$$ Q = f_\mathrm{H} V_\mathrm{s} . $$ {#eq:bdy-cardiac-output}
For a resting adult the stroke volume is about $\qty{70}{mL}$ and the heart rate about 75 per minute, so $Q = 75 \times \qty{70}{mL/min} = \qty{5.25}{L/min}$ [@betts2022]. In hard exercise the cardiac output can reach about $\qty{19.5}{L/min}$ [@betts2022].

The pressure in the arteries rises and falls with each beat. A normal blood pressure is 120/80, that is, $\qty{120}{mmHg}$ at the peak and $\qty{80}{mmHg}$ between beats [@betts2022]. The difference, $\qty{40}{mmHg}$, is the pulse pressure. The mean arterial pressure is about the lower value plus a third of the pulse pressure [@betts2022], here $80 + 40/3 = \qty{93.3}{mmHg}$. One millimetre of mercury is $\qty{133.322}{Pa}$, so this is $\qty{12.44}{kPa}$. The blood comes back to the right heart at a much lower pressure, which we take as zero, a model value.

::: figure fig:bdy-heart-flow {fig=b1-04-heart-flow width=0.8}
The circuit of the blood. The left heart pumps $Q = \qty{5.25}{L/min}$ at rest through the arteries of the body, at a mean pressure of $\qty{93.3}{mmHg}$, and the blood comes back to the right heart at nearly zero pressure. The right heart pumps the same flow through the lungs, where the blood takes up oxygen, and back to the left heart. The numbers are for a resting adult [@betts2022].
:::

::: example ex:bdy-heart-power (The power of the heart at rest)
Find the mechanical power of the left heart of a resting adult, and the work of one beat, with the numbers above.

*Estimate.* A pressure of about $\qty{10}{kPa}$ and a flow of about $\qty{0.1}{L/s}$ give about $\qty{1}{W}$.

*Solution.* The flow is $Q = \qty{5.25}{L/min} = \qty{5.25e-3}{m^3}/\qty{60}{s} = \qty{8.75e-5}{m^3/s}$. By @eq:bdy-heart-power,
$$ P = \Delta p\, Q = \qty{12.44e3}{Pa} \times \qty{8.75e-5}{m^3/s} = \qty{1.09}{W} . $$
The work of one beat is $\Delta p\, V_\mathrm{s} = \qty{12.44e3}{Pa} \times \qty{70e-6}{m^3} = \qty{0.871}{J}$.

*Check.* The power of the heart is $1.09/81.3 = 0.013$ of the resting metabolic power of $\qty{81.3}{W}$ of @sec:bdy-keeping-warm, about one percent. The heart muscle uses more than $\qty{1.09}{W}$ of food power, because it too has an efficiency below one.
:::

In hard exercise the flow of $\qty{19.5}{L/min}$ at the same mean pressure needs $\qty{12.44e3}{Pa} \times \qty{19.5e-3}{m^3}/\qty{60}{s} = \qty{4.04}{W}$. The pressure in the arteries rises in exercise, so this is a lower bound. The right heart pushes the same flow through the lungs, at a lower pressure, so it adds a smaller power.

@fig:bdy-heart-pv shows one beat of the left heart as a loop in the plane of pressure and volume. The heart fills at a low pressure, squeezes the blood until its pressure passes that of the arteries, pushes the stroke volume out, and relaxes. The work of a piston on a liquid is $\int p\,\mathrm dV$, so the area inside the loop is the work of one beat.

::: figure fig:bdy-heart-pv {fig=b1-04-heart-pv width=0.8 interactive=bdy-heart}
A model loop of the pressure $p$ in the left heart against its volume $V$ during one beat. The heart fills from $\qty{50}{mL}$ to $\qty{120}{mL}$ at 5 to $\qty{10}{mmHg}$, squeezes at a fixed volume to $\qty{80}{mmHg}$, pushes out $\qty{70}{mL}$ while the pressure rises to $\qty{120}{mmHg}$ and falls, and relaxes at a fixed volume. The area inside the loop is the work of one beat, $\qty{0.95}{J}$. The loop is a model with values chosen to match the pressures and the stroke volume of @eq:bdy-cardiac-output.
:::

The area of the model loop, $\qty{0.95}{J}$, is a little larger than $\Delta p\, V_\mathrm{s} = \qty{0.871}{J}$. The heart pushes the blood out while the pressure is high, above its mean over the whole beat, and the mean pressure of @eq:bdy-heart-power averages over the pause between beats too.

## Oxygen as a measure of power

The cells burn food with oxygen and give off carbon dioxide. In 1949 Weir showed that the energy set free depends almost only on the volumes of the two gases [@weir1949]. Without a small term for protein, his formula gives the energy in kilocalories as $3.941$ times the litres of oxygen used plus $1.106$ times the litres of carbon dioxide given off. The ratio of the two volumes, $\mathrm{RQ} = \dot V_{\mathrm{CO_2}} / \dot V_{\mathrm{O_2}}$, is the respiratory quotient. It is $1$ when the body burns carbohydrate and about $0.7$ when it burns fat. So each litre of oxygen gives the energy
$$ e_{\mathrm{O_2}} = (3.941 + 1.106\,\mathrm{RQ})\ \unit{kcal/L} . $$
We computed the values below from the formula with $\qty{1}{kcal} = \qty{4.184}{kJ}$. At $\mathrm{RQ} = 0.70$ it gives $\qty{19.73}{kJ/L}$, at $0.82$ it gives $\qty{20.28}{kJ/L}$, and at $1.00$ it gives $\qty{21.12}{kJ/L}$. Weir lists $\qty{5.047}{kcal/L}$ for carbohydrate, which is $\qty{21.12}{kJ/L}$, so the formula agrees with his table [@weir1949].

The energy for each litre changes by only 7 percent from fat to carbohydrate. For a mixed diet we take $\mathrm{RQ} = 0.82$ and $e_{\mathrm{O_2}} = \qty{20.3}{kJ/L}$, a model value. Then the metabolic power is
$$ P_\mathrm{m} = e_{\mathrm{O_2}} \dot V_{\mathrm{O_2}} , $$ {#eq:bdy-oxygen-power}
where $\dot V_{\mathrm{O_2}}$ is the volume of oxygen used each second. This is how a mask on the face of a runner or a cyclist measures the power of the body. @fig:bdy-oxygen shows the line.

::: example ex:bdy-oxygen-rest (Oxygen at rest and on the bicycle)
By the definition of the Compendium, 1 MET is an oxygen use of $\qty{3.5}{mL}$ per kilogram of body mass per minute [@herrmann2024]. Find the metabolic power of a person of $\qty{70}{kg}$ at rest, and at 10.8 MET, the value of hard cycling at 200 to $\qty{229}{W}$ [@pacompendium2024].

*Estimate.* About $\qty{0.25}{L}$ of oxygen a minute at $\qty{20}{kJ/L}$ is $\qty{5}{kJ}$ a minute, or about $\qty{80}{W}$.

*Solution.* At rest $\dot V_{\mathrm{O_2}} = \qty{3.5}{mL/(kg min)} \times \qty{70}{kg} = \qty{245}{mL/min}$. By @eq:bdy-oxygen-power,
$$ P_\mathrm{m} = \qty{20.3e3}{J/L} \times \frac{\qty{0.245}{L}}{\qty{60}{s}} = \qty{82.9}{W} . $$
At 10.8 MET the oxygen use is $10.8 \times \qty{245}{mL/min} = \qty{2.646}{L/min}$, and $P_\mathrm{m} = \qty{20.3e3}{J/L} \times \qty{2.646}{L}/\qty{60}{s} = \qty{895}{W}$.

*Check.* @eq:bdy-met gives $\qty{81.3}{W}$ and $\qty{878.5}{W}$ for the same person, 2 percent less. The two forms of 1 MET in the Compendium agree to within this.
:::

::: figure fig:bdy-oxygen {fig=b1-04-oxygen width=0.8}
The metabolic power $P_\mathrm{m}$ against the oxygen use $\dot V_{\mathrm{O_2}}$, by @eq:bdy-oxygen-power with $\qty{20.3}{kJ/L}$, a model value for a mixed diet. The band shows the range from $\qty{19.73}{kJ/L}$ (fat) to $\qty{21.12}{kJ/L}$ (carbohydrate), computed from the formula of Weir [@weir1949]. The dots mark a person of $\qty{70}{kg}$ at rest, $\qty{82.9}{W}$, and at 10.8 MET, $\qty{895}{W}$.
:::

The blood carries the oxygen from the lungs to the muscles. At rest the heart pumps $\qty{5.25}{L}$ of blood a minute, and the body uses $\qty{245}{mL}$ of oxygen. So each litre of blood gives up $\qty{245}{mL}/5.25 = \qty{46.7}{mL}$ of oxygen on its way round. At 10.8 MET, with the cardiac output of $\qty{19.5}{L/min}$ of hard exercise, each litre gives up $\qty{2646}{mL}/19.5 = \qty{136}{mL}$. The muscles take more of the oxygen from each litre, and the heart pumps more litres.

::: check chk:bdy-heart-and-breath
1. Show that a pascal times a cubic metre per second is a watt.
2. A heart rate of 60 per minute and a stroke volume of $\qty{80}{mL}$: what is the cardiac output?
3. Why is the area of the loop of @fig:bdy-heart-pv the work of one beat?
4. Why does the energy for each litre of oxygen depend on what the body burns?
5. A person uses twice as much oxygen as at rest. By what factor did the metabolic power grow?
:::
