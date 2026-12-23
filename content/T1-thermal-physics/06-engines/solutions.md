---
title: Solutions
---

## Check yourself

::: answer chk:eng-ready
1. The gas takes in \qty{300}{J} and gives out \qty{120}{J} as work, so $\Delta U = 300 - 120 = \qty{180}{J}$.
2. On an isotherm $\Delta U = 0$, so the heat equals the work of the gas, $nRT\ln(V_\mathrm{b}/V_\mathrm{a}) = 0.10 \times 8.314 \times 400 \times \ln 3 = \qty{365}{J}$.
3. $T = 300 \times 5^{0.40} = \qty{571}{K}$.
4. $C_V = \tfrac52 nR = 2.5 \times 0.20 \times 8.314 = \qty{4.16}{J/K}$.
5. Clockwise, the gas expands at a higher pressure than it is squeezed at, so it does net work on its surroundings. The net work is the area inside the path.
:::

::: answer chk:eng-cycles
1. $W_\mathrm{out} = 2.0 - 1.5 = \qty{0.5}{kJ}$, and $\eta = 0.5/2.0 = 0.25$.
2. It takes $\qty{600}{MW}/0.40 = \qty{1500}{MW}$ from its fuel and gives $1500 - 600 = \qty{900}{MW}$ to its cooling water.
3. A gas that only expands soon reaches the end of its cylinder. To go on, it must come back to its first state, and then the whole path is a cycle.
4. The first law holds, since \qty{1000}{J} in gives \qty{1000}{J} out. It breaks the second law in the form of Kelvin: it turns all the heat from one reservoir into work.
:::

::: answer chk:eng-otto-diesel
1. $\eta = 1 - 8^{-0.40} = 0.565$.
2. $\eta = 1 - 8^{-2/3} = 1 - 0.25 = 0.75$.
3. $T = 290 \times 20^{0.40} = \qty{961}{K}$.
4. With no fuel in it, nothing can light before the top of the stroke, so the engine cannot knock. The fuel is sprayed in when the air is hot enough to light it.
5. The gas does no work at a fixed volume, so by the first law the heat goes into the internal energy, $Q = \Delta U = C_V\,\Delta T$.
:::

::: answer chk:eng-stirling
1. $W_\mathrm{out} = nR\,(T_\mathrm{h} - T_\mathrm{c})\ln 2 = 0.010 \times 8.314 \times 100 \times 0.693 = \qty{5.76}{J}$.
2. $\eta = 1 - 300/400 = 0.25$.
3. The hot isotherm takes in $nRT_\mathrm{h}\ln 2 = \qty{23.05}{J}$, and the warming at a fixed volume $\tfrac52 nR \times \qty{100}{K} = \qty{20.8}{J}$. So $\eta = 5.76/(23.05 + 20.8) = 0.131$.
4. The work in one turn is in proportion to $T_\mathrm{h} - T_\mathrm{c}$. As the water cools, each turn gives less work, while the friction takes about the same.
:::

::: answer chk:eng-carnot
1. $\eta_\mathrm{C} = 1 - 300/600 = 0.50$.
2. $\eta_\mathrm{C} = 1 - 293.15/373.15 = 0.214$.
3. By @eq:eng-carnot-ratio, $Q_\mathrm{c} = 1000 \times 300/500 = \qty{600}{J}$, so $W_\mathrm{out} = \qty{400}{J}$.
4. A hotter reservoir gives $1 - 300/510 = 0.412$. A colder one gives $1 - 290/500 = 0.420$. The colder sink wins. Both changes act on the ratio $T_\mathrm{c}/T_\mathrm{h}$, and \qty{10}{K} is a larger share of \qty{300}{K} than of \qty{500}{K}.
:::

::: answer chk:eng-real
1. $\eta = 3412.14/9000 = 0.379$.
2. $\eta_\mathrm{C} = 1 - 300/900 = 0.667$, and $\eta_\mathrm{CA} = 1 - \sqrt{1/3} = 0.423$.
3. $\eta = 0.40 + 0.35 \times 0.60 = 0.61$.
4. It takes in its heat with no difference of temperature between the reservoir and the gas, and heat flows infinitely slowly across a zero difference. So each cycle takes an infinite time.
:::

::: answer chk:eng-stirling-lab
1. $f = 0.0544 \times 30 - 0.43 = 1.20$ turns a second.
2. One turn in \qty{20}{s} is $0.05$ turns a second. Filming for \qty{40}{s} halves it.
3. The difference of temperature comes from two probes, and each may be off by up to \qty{0.5}{K}. Their two offsets go straight into $\Delta T$, and the test in one glass measures them.
4. The air of the room, through the top plate, is the hot reservoir. The ice is the cold one.
:::

## Exercises

::: answer exr:eng-diagram
(a) \qty{300}{J}. (b) 0.25. (c) \qty{12}{kW}, and \qty{36}{kW} of heat to the cold reservoir.
:::

::: solution exr:eng-diagram
(a) By @eq:eng-first-law, $W_\mathrm{out} = 1200 - 900 = \qty{300}{J}$. (b) By @eq:eng-efficiency, $\eta = 300/1200 = 0.25$. (c) Each second it does 40 cycles, so its power is $40 \times \qty{300}{J}$ each second, \qty{12}{kW}. It gives $40 \times \qty{900}{J}$, or \qty{36}{kW}, to the cold reservoir.
:::

::: answer exr:eng-car-budget
(a) \qty{57}{kW}. (b) \qty{14}{kW} of work and \qty{43}{kW} of heat. (c) Into the air and the tyres, and in the end all of it into heat.
:::

::: solution exr:eng-car-budget
(a) At \qty{100}{km/h} the car takes one hour for \qty{100}{km}, so it burns \qty{6.0}{L} in \qty{3600}{s}. The power of the fuel is $6.0 \times \qty{34}{MJ}/\qty{3600}{s} = \qty{57}{kW}$. (b) The work is $0.25 \times 57 = \qty{14}{kW}$, and the rest, \qty{43}{kW}, leaves as heat through the radiator and the exhaust. (c) At a steady speed on a flat road the work pushes the air aside and flexes the tyres. The air and the road warm up, so in the end all the energy of the fuel becomes heat.
:::

::: answer exr:eng-inventors
(a) The first law. (b) Yes, but its efficiency 0.40 is above the limit 0.25. (c) The second.
:::

::: solution exr:eng-inventors
(a) The first engine gives out $1000 + 100 = \qty{1100}{J}$ for \qty{1000}{J} in, so it makes energy, against the first law. (b) The second gives out $400 + 600 = \qty{1000}{J}$, so the first law holds. Its efficiency is $400/1000 = 0.40$, but by @eq:eng-limit no engine between \qty{400}{K} and \qty{300}{K} beats $1 - 300/400 = 0.25$. (c) Only the second law can refuse the second claim. The chapter takes that law as an assumption, and Chapter 7 derives Carnot's theorem from it.
:::

::: answer exr:eng-watt-duty
(a) 0.0105 and 0.032. (b) About 3. (c) About 3.4 million foot-pounds for each pound.
:::

::: solution exr:eng-watt-duty
(a) A pound of coal gives $0.4536 \times \qty{30}{MJ} = \qty{13.61}{MJ}$. Newcomen's engine gives $105000 \times \qty{1.356}{J} = \qty{0.1424}{MJ}$ of work for it, so $\eta = 0.1424/13.61 = 0.0105$. Watt's gives $320000 \times \qty{1.356}{J} = \qty{0.434}{MJ}$, so $\eta = 0.032$. (b) $320/105 = 3.0$. (c) The station turns $0.34 \times \qty{13.61}{MJ} = \qty{4.63}{MJ}$ of each pound into work, which is $4.63 \times 10^6/1.356 = 3.4$ million foot-pounds.
:::

::: answer exr:eng-otto-table
(a) 0.512, 0.565 and 0.630. (b) 0.065. (c) 0.464 and 0.525.
:::

::: solution exr:eng-otto-table
(a) By @eq:eng-otto, $1 - 6^{-0.40} = 0.512$, $1 - 8^{-0.40} = 0.565$ and $1 - 12^{-0.40} = 0.630$. (b) $0.630 - 0.565 = 0.065$, a gain of a ninth. (c) With $\gamma = 1.3$, $1 - 8^{-0.30} = 0.464$ and $1 - 12^{-0.30} = 0.525$. A lower $\gamma$ heats the gas less on the squeeze, and each value falls by about 0.1.
:::

::: answer exr:eng-otto-states
(a) \qty{722}{K} and \qty{2.17}{MPa}. (b) \qty{5.40}{MPa}; \qty{747}{K} and \qty{249}{kPa}. (c) 0.585 both ways.
:::

::: solution exr:eng-otto-states
(a) $T_2 = 300 \times 9^{0.40} = \qty{722}{K}$, and $p_2 = 100 \times 9^{1.40} = \qty{2167}{kPa}$. (b) At a fixed volume the pressure grows with the temperature, $p_3 = 2167 \times 1800/722 = \qty{5400}{kPa}$. The stroke of work divides the temperature by $9^{0.40} = 2.408$, so $T_4 = \qty{747}{K}$ and $p_4 = 5400/9^{1.40} = \qty{249}{kPa}$. (c) $1 - (747 - 300)/(1800 - 722) = 1 - 447/1078 = 0.585$, and $1 - 9^{-0.40} = 0.585$.
:::

::: answer exr:eng-knock
(a) \qty{735}{K}, \qty{804}{K} and \qty{865}{K}. (b) The mixture ends hotter, nearer the point where it lights by itself. (c) The squeeze multiplies the temperature, so a cooler start gives a cooler end.
:::

::: solution exr:eng-knock
(a) $T_2 = 320\,r^{0.40}$ gives \qty{735}{K} for $r = 8$, \qty{804}{K} for $r = 10$ and \qty{865}{K} for $r = 12$. (b) A higher $r$ heats the mixture more before the spark. The flame then squeezes and heats the unburnt part further, and if that part gets hot enough it lights by itself, all at once. (c) The end temperature is in proportion to the start, so \qty{20}{K} less at the start gives about \qty{50}{K} less at the top with $r = 10$. Many turbocharged engines cool their air for this reason.
:::

::: hint exr:eng-diesel-derive
Use $C_p = \gamma C_V$ for the heat in at a fixed pressure. The temperature after the heat in is $T_3 = \rho T_2$, and the last adiabat runs from $V_3 = \rho V_1/r$ to $V_1$.
:::

::: answer exr:eng-diesel-derive
$Q_\mathrm{h} = \gamma C_V (T_3 - T_2)$, $Q_\mathrm{c} = C_V (T_4 - T_1)$, $T_2 = T_1 r^{\gamma-1}$, $T_3 = \rho T_1 r^{\gamma-1}$, $T_4 = \rho^\gamma T_1$, which give @eq:eng-diesel.
:::

::: answer exr:eng-diesel-numbers
(a) \qty{300}{K}, \qty{994}{K}, \qty{2486}{K} and \qty{1082}{K}. (b) 0.625. (c) 0.698 and 0.602.
:::

::: solution exr:eng-diesel-numbers
(a) $T_2 = 300 \times 20^{0.40} = \qty{994}{K}$, $T_3 = 2.5\,T_2 = \qty{2486}{K}$ and $T_4 = 2.5^{1.40} \times 300 = \qty{1082}{K}$. (b) By @eq:eng-diesel, $\eta = 1 - 20^{-0.40} \times (2.5^{1.40} - 1)/(1.40 \times 1.5) = 1 - 0.3017 \times 1.2414 = 0.625$. The same comes from $1 - (T_4 - T_1)/(\gamma(T_3 - T_2))$. (c) An Otto cycle gives 0.698 at $r = 20$ and 0.602 at $r = 10$. The diesel engine loses to an Otto cycle at the same ratio, but it beats the petrol engine that it competes with.
:::

::: answer exr:eng-stirling-air
(a) \qty{137}{J}. (b) \qty{274}{J} and 0.50. (c) 0.234.
:::

::: solution exr:eng-stirling-air
(a) By @eq:eng-stirling-work, $W_\mathrm{out} = 0.050 \times 8.314 \times 300 \times \ln 3 = \qty{137}{J}$. (b) The hot isotherm takes in $nRT_\mathrm{h}\ln 3 = \qty{274}{J}$, so $\eta = 137/274 = 0.50$, the Carnot value $1 - 300/600$. (c) The warming at a fixed volume needs $\tfrac52 \times 0.050 \times 8.314 \times 300 = \qty{312}{J}$ more, so $\eta = 137/(274 + 312) = 0.234$, less than half.
:::

::: answer exr:eng-regenerator
(a) Both heats are $C_V(T_\mathrm{h} - T_\mathrm{c})$. (b) The two heats would differ. (c) Each layer of the mesh must meet the gas at nearly its own temperature.
:::

::: solution exr:eng-regenerator
(a) At a fixed volume the gas does no work, so its heat is $C_V$ times its change of temperature. Both steps run between $T_\mathrm{c}$ and $T_\mathrm{h}$, and for an ideal gas $C_V$ depends on nothing but the temperature. So the heat given out at $V_\mathrm{max}$ equals the heat taken in at $V_\mathrm{min}$. (b) If $C_V$ were larger at one volume, the two heats would differ. The regenerator would then have heat left over or missing at the end of each turn. (c) Hot gas that met a mesh at one middle temperature would give up heat across a large difference. It could never warm the cold gas back to $T_\mathrm{h}$. With a mesh hot at one end and cold at the other, each layer meets the gas at nearly its own temperature. So the heat goes back the way it came.
:::

::: answer exr:eng-carnot-steps
(a) \qty{17.9}{L} and \qty{7.17}{L}. (b) \qty{762}{J}, \qty{457}{J} and \qty{305}{J}. (c) \qty{831}{J} and \qty{-831}{J}.
:::

::: solution exr:eng-carnot-steps
(a) On an adiabat $TV^{\gamma - 1}$ stays fixed, so each adiabat multiplies the volume by $(500/300)^{2.5} = 3.586$. Then $V_\mathrm{C} = 5.0 \times 3.586 = \qty{17.9}{L}$ and $V_\mathrm{D} = 2.0 \times 3.586 = \qty{7.17}{L}$. (b) $Q_\mathrm{h} = nRT_\mathrm{h}\ln(5.0/2.0) = 0.200 \times 8.314 \times 500 \times 0.916 = \qty{762}{J}$ and $Q_\mathrm{c} = nRT_\mathrm{c}\ln(V_\mathrm{C}/V_\mathrm{D}) = \qty{457}{J}$, so $W_\mathrm{out} = \qty{305}{J}$ and $\eta = 0.40 = 1 - 300/500$. (c) On an adiabat $Q = 0$, so the work of the gas is the fall of $U$, $C_V\,(T_\mathrm{h} - T_\mathrm{c}) = 2.5 \times 0.200 \times 8.314 \times 200 = \qty{831}{J}$ from B to C. From D to A the gas warms by the same \qty{200}{K}, so it does \qty{-831}{J}. The two cancel, and the net work comes only from the isotherms.
:::

::: answer exr:eng-carnot-hotter
(a) \qty{400}{K}. (b) \qty{600}{K}. (c) \qty{0}{K}, which no reservoir can have.
:::

::: solution exr:eng-carnot-hotter
(a) From @eq:eng-carnot, $T_\mathrm{h} = T_\mathrm{c}/(1 - \eta) = 300/0.75 = \qty{400}{K}$. (b) $300/0.50 = \qty{600}{K}$. (c) $\eta = 1$ needs $T_\mathrm{c}/T_\mathrm{h} = 0$, a cold reservoir at absolute zero. No body can be cooled to it, so no engine reaches $\eta = 1$.
:::

::: answer exr:eng-ocean
(a) 0.067 and 0.034. (b) \qty{3.3}{GW} in and \qty{3.2}{GW} out. (c) The flows of water must be enormous.
:::

::: solution exr:eng-ocean
(a) $\eta_\mathrm{C} = 1 - 278.15/298.15 = 0.067$, and $\eta_\mathrm{CA} = 1 - \sqrt{278.15/298.15} = 0.034$. (b) The heat in is $\qty{100}{MW}/0.03 = \qty{3.3}{GW}$, and $3.33 - 0.10 = \qty{3.2}{GW}$ goes to the deep water. (c) If the deep water warms by \qty{3}{K}, it must flow at $3.2 \times 10^9/(4186 \times 3) = \qty{2.5e5}{kg/s}$. That is a river of about \qty{250}{m^3} each second, pumped up from far below. The pumps and pipes cost more than the free heat saves.
:::

::: answer exr:eng-heat-rates
(a) 0.340, 0.453, 0.327 and 0.311. (b) Combined cycle, coal, nuclear, gas turbine. (c) The gas turbine throws away hot exhaust that the combined cycle uses.
:::

::: solution exr:eng-heat-rates
(a) The efficiency is 3412.14 divided by the heat rate. This gives $3412.14/10040 = 0.340$ for coal, $0.453$ for the combined cycle, $0.327$ for nuclear and $0.311$ for the gas turbine. (b) The combined cycle is best, then coal, nuclear and the gas turbine on its own. (c) A gas turbine on its own gives its exhaust to the air at several hundred degrees, so its $T_\mathrm{c}$ is high. A combined cycle uses that exhaust to raise steam, by @eq:eng-combined. It gives its heat to the air or a river near the temperature of the room.
:::

::: answer exr:eng-combined-three
(a) 0.585. (b) 0.333. (c) The heat that escapes both cycles is the product of the shares that each lets through.
:::

::: solution exr:eng-combined-three
(a) $0.38 + 0.33 \times 0.62 = 0.585$. (b) $0.60 = 0.40 + 0.60\,\eta_2$ gives $\eta_2 = 0.20/0.60 = 0.333$. (c) $(1 - \eta_1)(1 - \eta_2) = 1 - \eta_1 - \eta_2 + \eta_1\eta_2 = 1 - \eta$. The gas turbine lets through the share $1 - \eta_1$ of the heat, and the steam cycle lets through $1 - \eta_2$ of that. So the share that becomes no work at all is the product.
:::

::: hint exr:eng-ca-derive
The heat out is $(1 - \eta)$ times the heat in. Write both rates with $u = 1 - \eta$, and set them in that ratio. You get $T_1 = (uT_\mathrm{h} + T_\mathrm{c})/(2u)$.
:::

::: answer exr:eng-ca-derive
$P$ is largest at $u = \sqrt{T_\mathrm{c}/T_\mathrm{h}}$, so $\eta = 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$.
:::

::: answer exr:eng-ca-stations
(a) 0.644 and 0.404, 0.480 and 0.279, 0.325 and 0.178, as in the table. (b) 0.664 and 0.421. (c) Closer to the Curzon-Ahlborn limit.
:::

::: solution exr:eng-ca-stations
(a) West Thurrock: $1 - 298.15/838.15 = 0.644$ and $1 - \sqrt{298.15/838.15} = 0.404$. CANDU: $1 - 298.15/573.15 = 0.480$ and $0.279$. Larderello: $1 - 353.15/523.15 = 0.325$ and $0.178$. (b) With $T_\mathrm{h} = \qty{873}{K}$ and $T_\mathrm{c} = \qty{293}{K}$, $\eta_\mathrm{C} = 0.664$ and $\eta_\mathrm{CA} = 0.421$. (c) 0.45 lies 0.03 above the Curzon-Ahlborn limit and 0.21 below the Carnot one. Modern stations beat the simple model a little, with large heat exchangers and steam that is heated again halfway through its turbine.
:::

::: answer exr:eng-lab-power
(a) \qty{32.4}{mJ} and \qty{74}{mW}; \qty{20.6}{mJ} and \qty{27}{mW}; \qty{10.6}{mJ} and \qty{5.3}{mW}. (b) Both the work of a turn and the turns each second fall. (c) About \qty{5.0}{mJ}.
:::

::: solution exr:eng-lab-power
(a) At $t = 0$, $\Delta T = \qty{50.25}{K}$, so the work of a turn is $32.2 \times 50.25/50 = \qty{32.4}{mJ}$, and with 2.30 turns a second the power is \qty{74}{mW}. At \qty{20}{min}, $\Delta T = \qty{32.06}{K}$ gives \qty{20.6}{mJ} and, at 1.30 turns a second, \qty{27}{mW}. At \qty{50}{min}, \qty{16.44}{K} gives \qty{10.6}{mJ} and \qty{5.3}{mW}. (b) The work of a turn falls with $\Delta T$, and so does the speed, by @eq:eng-lab-line. The power is their product and falls roughly as $\Delta T\,(\Delta T - \Delta T_0)$. (c) At the stall the work of a turn exactly pays for the dry friction, so that friction takes $32.2 \times 7.8/50 = \qty{5.0}{mJ}$ in each turn.
:::

::: solution exr:eng-cycle-program
(a) The package `examples/T1/cycle` does (a) and (b), and its tests check the numbers below. `Adiabat` sums the work by the trapezoid rule, and `Otto` adds the two adiabats and finds the heats from $C_V = nR/(\gamma - 1)$.

```go file=examples/T1/cycle/cycle.go region=otto
// Adiabat returns the work that the gas does as it goes from va to vb
// on the adiabat through (v0, p0), by the trapezoid rule with k steps.
func Adiabat(p0, v0, va, vb float64, k int) float64 {
    p := func(v float64) float64 { return p0 * math.Pow(v0/v, Gamma) }
    h := (vb - va) / float64(k)
    w := 0.5 * (p(va) + p(vb))
    for i := 1; i < k; i++ {
        w += p(va + float64(i)*h)
    }
    return w * h
}

// Otto takes the gas round the cycle with k steps on each adiabat, and
// returns the work out, the heat in and the heat out, each in J.
func Otto(k int) (w, qh, qc float64) {
    n := P1 * V1 / (R * T1)
    cv := n * R / (Gamma - 1)
    v2 := V1 / Ratio
    t2 := T1 * math.Pow(Ratio, Gamma-1)
    t4 := T3 / math.Pow(Ratio, Gamma-1)
    p3 := n * R * T3 / v2
    w = Adiabat(P1, V1, V1, v2, k) + Adiabat(p3, v2, v2, V1, k)
    qh = cv * (T3 - t2)
    qc = cv * (t4 - T1)
    return w, qh, qc
}
```

(b) The heats are $Q_\mathrm{h} = \qty{727.68}{J}$ and $Q_\mathrm{c} = \qty{289.69}{J}$, so $Q_\mathrm{h} - Q_\mathrm{c} = \qty{437.99}{J}$. With $k = 100$ the program finds $W_\mathrm{out} = \qty{438.26}{J}$ and $\eta = 0.60227$. With $k = 1000$ it finds \qty{437.99}{J} and $\eta = 0.601897$, against $1 - 10^{-0.40} = 0.601893$ from @eq:eng-otto. (c) The error of the work falls from \qty{0.27}{J} to \qty{0.0027}{J}, a factor of 100. The trapezoid rule has an error that falls as $1/k^2$.
:::

::: answer exr:eng-cycle-program
(b) $W_\mathrm{out} = \qty{438.26}{J}$ with $k = 100$ and \qty{437.99}{J} with $k = 1000$, against $Q_\mathrm{h} - Q_\mathrm{c} = \qty{437.99}{J}$; $\eta = 0.601897$ against 0.601893. (c) A factor of 100.
:::
