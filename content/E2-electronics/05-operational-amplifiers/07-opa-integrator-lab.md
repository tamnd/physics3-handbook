---
title: "Lab: an integrator on USB"
---

The integrator of @sec:opa-integrator turns a square wave into a triangle, and its slope is set by $R$ and $C$. In this lab you build it from one half of an MCP6002 on the $\qty{5}{V}$ of USB. The board of the maker kit gives the square wave from one pin and records the triangle at one of its inputs. You compare the slope with $V/(RC)$. From the level of the triangle you also find the input offset of your own chip.

::: lab lab:opa-integrator (The slope of an integrator) {kind=home kit=maker}
*Goal.* Build the integrator of @fig:opa-integrator with $R = \qty{100}{kΩ}$, $C = \qty{100}{nF}$ and $R_\mathrm{p} = \qty{1}{MΩ}$ on $\qty{5}{V}$. Drive it with a square wave about $V_\mathrm{ref}$ at $50$, $125$ and $\qty{250}{Hz}$. Measure the slopes and the size of the triangle, compare them with @eq:opa-integrator, and find the offset $V_\mathrm{OS}$ of your chip.

*Kit.* The microcontroller board of the maker kit (an Arduino Uno or a compatible board) with its USB cable and a computer. An MCP6002 in a case of eight pins. Resistors of $\qty{1}{MΩ}$, $\qty{100}{kΩ}$ and $\qty{10}{kΩ}$ (two), of 1 %. Capacitors of $\qty{100}{nF}$: one of film, of 5 %, for the integrator, and three of ceramic. A breadboard and jumper wires. The multimeter of the maker kit. You write the short program for the board yourself: the method lists its steps.

*Before you build: the lab in thought.* Take each step with real numbers.

1. *The supply and the reference.* USB gives about $\qty{5}{V}$, say $V_\mathrm{CC} = \qty{4.95}{V}$. The MCP6002 runs from $\qty{1.8}{V}$ to $\qty{6.0}{V}$, so USB suits it. Two resistors of $\qty{10}{kΩ}$ halve the supply to make the reference $V_\mathrm{ref} \approx \qty{2.48}{V}$. The non-inverting input takes about $\qty{1}{pA}$ from it, so the divider is not loaded. A ceramic capacitor across the lower resistor keeps the noise of the supply off the reference.
2. *The square wave.* The command `tone(8, f)` makes pin 8 a square wave between $\qty{0}{V}$ and $V_\mathrm{CC}$, high for half of each period. Measured from $V_\mathrm{ref}$, it is $\pm V_\mathrm{CC}/2 = \pm\qty{2.475}{V}$, and it stays balanced if USB gives a little more or less. The pin drives only $\qty{25}{\mu A}$ into $\qty{100}{kΩ}$, so its level hardly moves.
3. *The slope and the size.* $RC = \qty{10}{ms}$, so the output moves at $\qty{2.475}{V}/\qty{10}{ms} = \qty{248}{V/s}$, down while the pin is high and up while it is low. At $\qty{125}{Hz}$ each half period lasts $\qty{4}{ms}$, and the triangle is $\qty{0.99}{V}$ from peak to peak. At $\qty{50}{Hz}$ it is $\qty{2.48}{V}$, and at $\qty{250}{Hz}$ it is $\qty{0.50}{V}$.
4. *The drift.* The input is balanced only as well as the divider is. Two resistors of 1 % can put $V_\mathrm{ref}$ up to $\qty{25}{mV}$ away from $V_\mathrm{CC}/2$, and the chip adds its offset of up to $\qty{4.5}{mV}$. Without $R_\mathrm{p}$, $\qty{30}{mV}$ over $RC$ would move the output by $\qty{3}{V/s}$, to a supply within a second. With $R_\mathrm{p}$ the steady gain is $R_\mathrm{p}/R = 10$, and the middle of the triangle moves by at most $\qty{0.3}{V}$. The corner $1/(2\pi R_\mathrm{p}C) = \qty{1.6}{Hz}$ lies far below the square wave, so $R_\mathrm{p}$ bends the ramps by at most a few per cent.
5. *The limits of the chip.* At its worst, at $\qty{50}{Hz}$ with the middle moved by $\qty{0.3}{V}$, the output runs from about $\qty{0.9}{V}$ to $\qty{4.1}{V}$. That stays well inside $\qty{0.025}{V}$ to $\qty{4.925}{V}$, and both inputs sit at $V_\mathrm{ref}$, inside their range. The triangle stays far from both supplies, so no small reference is needed, as it was for the dark level of @sec:opa-transimpedance. At $\qty{125}{Hz}$ the open-loop gain is still $\qty{1}{MHz}/\qty{125}{Hz} = 8000$. The ramp needs $\qty{248}{V/s}$, which is $\qty{0.00025}{V/\mu s}$, far below the slew rate of $\qty{0.6}{V/\mu s}$.
6. *The reading.* The input A0 turns $\qty{0}{V}$ to $V_\mathrm{CC}$ into a number from 0 to 1023, a step of $\qty{4.83}{mV}$. One reading takes about $\qty{112}{\mu s}$, so a ramp of $\qty{4}{ms}$ gets about 36 readings over 200 steps. The board also compares with its own supply, so a slope in steps per second does not depend on $V_\mathrm{CC}$. The board keeps 300 readings, 600 bytes, in its memory of 2048 bytes.
7. *The reference, read by the same converter.* The middle of the triangle sits only some tens of millivolts above $V_\mathrm{ref}$, and both are near $\qty{2.5}{V}$. Read with the multimeter, $V_\mathrm{ref}$ would carry the error of the meter, 0.5 % and a digit on its range of $\qty{20}{V}$. The input A0 adds its own offset of up to about two steps. Together that is $\qty{10}{mV}$ or more. So a wire joins pin 3 to the input A1, and the program reads $V_\mathrm{ref}$ there with the same converter. The divider gives A1 a source of $\qty{5}{kΩ}$, below the $\qty{10}{kΩ}$ that the converter wants. The program adds 1000 readings of A1 in one number of four bytes, so the memory still suffices. In the difference of the two means, the offset of the converter drops out, and about half a step, $\qty{2.4}{mV}$, remains. Join A1 to pin 3 itself, not to the follower at pin 7, whose output carries the offset of the other half.
8. *The mean of the square wave.* The middle also depends on $\delta$, the mean of pin 8 minus $V_\mathrm{ref}$, through a gain of 10. A divider off by 1 % gives some millivolts. A meter on its range of $\qty{200}{mV}$ across the bare wave would see $\pm\qty{2.5}{V}$ and may overload. So the wave is filtered first. Once taken out, $R_\mathrm{p}$ runs from pin 8 to the third ceramic capacitor, whose other end goes to pin 3. With $\qty{1}{MΩ} \times \qty{100}{nF} = \qty{0.1}{s}$, the capacitor keeps the mean, with a ripple of about $\qty{2.475}{V} \times \qty{4}{ms}/\qty{0.1}{s} = \qty{0.10}{V}$ from peak to peak at $\qty{125}{Hz}$. That is $\pm\qty{50}{mV}$, well inside the range. The meter has its own $\qty{10}{MΩ}$, which makes a divider with the $\qty{1}{MΩ}$. The meter then shows $10/11$ of $\delta$, so its reading is multiplied by 1.1.

*Set-up.*

1. Join the board to the computer. Measure the voltage of the pin marked 5V against GND with the multimeter, and write it down as $V_\mathrm{CC}$. Measure the four resistors too.
2. Unplug the board. Build the circuit of @fig:opa-lab-setup. Mind the notch of the MCP6002: pin 1 sits to its left, as you look from above with the notch up. Put a ceramic capacitor from pin 8 to pin 4, close to the chip. Join pin 3 to the input A1 with a wire.
3. Make the unused half a follower of the reference: pin 5 to $V_\mathrm{ref}$, and pin 6 to pin 7. An input left open can make the unused half swing and disturb the other.
4. Plug the board in. Measure $V_\mathrm{ref}$ against GND.

::: figure fig:opa-lab-setup {fig=e2-05-lab-setup width=0.9}
The circuit of @lab:opa-integrator. Pin 8 of the board gives the square wave through $R = \qty{100}{kΩ}$ into the inverting input, pin 2, of one half of the MCP6002. The capacitor $C = \qty{100}{nF}$ and $R_\mathrm{p} = \qty{1}{MΩ}$ run from pin 2 to the output, pin 1, which the input A0 reads. Two resistors of $\qty{10}{kΩ}$ halve the $\qty{5}{V}$ of the board to make $V_\mathrm{ref}$ at pin 3, which the input A1 reads. The chip takes its supply from the pins 5V and GND of the board, at its pins 8 and 4.
:::

*Method.* The program does the steps below once for each frequency.

1. It calls `tone(8, f)` and waits $\qty{1}{s}$, ten times $R_\mathrm{p}C$, for the triangle to settle.
2. It notes the time in microseconds, reads A0 300 times as fast as it can, and notes the time again.
3. It reads A1 once and drops that reading, since the first reading after a change of input can be off. Then it reads A1 1000 times and adds up the readings.
4. It sends the two times, the 300 readings and the sum to the computer.

At the end the program plays $\qty{125}{Hz}$ again and sends a reading of A0 every $\qty{0.1}{s}$. Run it at $50$, $125$ and $\qty{250}{Hz}$. Then measure $\delta$. Unplug the board and take $R_\mathrm{p}$ out. Join it from pin 8 to the third ceramic capacitor, and the other end of that capacitor to pin 3. Plug in, and put the multimeter, on its range of $\qty{200}{mV}$ DC, across that capacitor. Wait a few seconds for the reading to settle, and multiply it by 1.1. Without $R_\mathrm{p}$ the integrator has no steady gain, so watch A0 at the same time for a few seconds.

*Analysis.*

1. Turn each reading $N$ into a voltage, $V = N \times V_\mathrm{CC}/1024$. The time between readings is the time of the 300 readings divided by 300. Plot the record of each frequency against time.
2. Fit a straight line to each whole ramp, leaving out $\qty{0.3}{ms}$ at each end, where the turn falls between readings. Leave out a ramp that the start or the end of the record cuts off. Average the rising and the falling slopes of each frequency.
3. Compare the slopes with $V_\mathrm{CC}/(2RC)$, using your $V_\mathrm{CC}$, your $R$ and $C = \qty{100}{nF}$. Is the difference inside the 5 % of the capacitor? Find the $C$ that would make them agree.
4. Take the size of the triangle as the largest reading minus the smallest. A reading can miss a turn by up to $\qty{112}{\mu s}$, which is $\qty{28}{mV}$ of a ramp. Plot the size against the frequency on log scales. Does it fall as $1/f$?
5. Find the middle of the triangle from the lines of step 2: take the value of each line at the middle time of its ramp. Average the rising ramps, average the falling ones, and take the mean of the two. With the leak, a rising ramp sits a little above the middle at its centre, and a falling one as much below. Subtract $V_\mathrm{ref}$, the mean of the readings of A1, turned into a voltage in the same way. The difference is $\Delta = -(R_\mathrm{p}/R)\,\delta + (1 + R_\mathrm{p}/R)\,V_\mathrm{OS}$, where $\delta$ is the mean of the input minus $V_\mathrm{ref}$, from the multimeter. Solve for $V_\mathrm{OS}$. Is it inside the $\pm\qty{4.5}{mV}$ of the data sheet?
6. Without $R_\mathrm{p}$, how fast did the output run to a supply, and which one? Does that agree with the sign of $\delta$ and $V_\mathrm{OS}$?

*A sample record.* The numbers are simulated, not measured. They come from an ideal op-amp with $V_\mathrm{OS} = +\qty{1.2}{mV}$, $V_\mathrm{CC} = \qty{4.950}{V}$, $V_\mathrm{ref} = \qty{2.478}{V}$, $R = \qty{99.6}{kΩ}$ as measured, $R_\mathrm{p} = \qty{1.00}{MΩ}$ and a true $C = \qty{98.3}{nF}$. Each reading, of A0 and of A1, is rounded down to a step of the input, after a noise of half a step. Your record will differ, and finding why is part of the lab.

| $f$ (Hz) | 50 | 125 | 250 |
| --- | --- | --- | --- |
| rising slope (V/s) | 252.9 | 252.7 | 252.4 |
| falling slope (V/s) | -252.5 | -252.4 | -252.3 |
| peak to peak (V) | 2.523 | 1.010 | 0.508 |
| middle minus $V_\mathrm{ref}$ (mV) | 43.7 | 43.6 | 43.4 |

::: figure fig:opa-lab-record {fig=e2-05-lab-record width=1}
The sample record of @lab:opa-integrator, simulated. (a) The readings at $\qty{125}{Hz}$ over $\qty{16}{ms}$, with the lines fitted to the ramps. The triangle runs from $\qty{2.02}{V}$ to $\qty{3.03}{V}$, about a middle $\qty{43.6}{mV}$ above $V_\mathrm{ref}$, as A1 reads it (dashed). (b) The size of the triangle against the frequency, on log scales, with the line $V_\mathrm{CC}/(4fRC)$ for $C = \qty{100}{nF}$. The points sit about 2 % above it.
:::

The prediction with $C = \qty{100}{nF}$ is $\qty{4.950}{V}/(2 \times \qty{99.6}{kΩ} \times \qty{100}{nF}) = \qty{248.5}{V/s}$. The sample record gives $\qty{252.5}{V/s}$ at the three frequencies, $1.6$ % more. The capacitor is then $\qty{98.4}{nF}$, well inside its 5 %. At $\qty{50}{Hz}$ each ramp lasts $\qty{10}{ms}$, and over a whole ramp the leak through $R_\mathrm{p}$ takes less than 0.1 % off the slope (@exr:opa-leak). A ramp cut off by the end of the record must be left out. The last rising ramp at $\qty{50}{Hz}$, only $\qty{3.6}{ms}$ long, would give $\qty{260}{V/s}$, since the leak makes each ramp steepest at its start. The size falls as $1/f$, from $\qty{2.52}{V}$ to $\qty{0.51}{V}$ over a factor of five.

Across the filter the meter read $\qty{-2.7}{mV}$, so $\delta = 1.1 \times (\qty{-2.7}{mV}) = \qty{-3.0}{mV}$. The middle sits $\qty{43.6}{mV}$ above $V_\mathrm{ref}$ on average, both read at the inputs of the board. Then $\qty{43.6}{mV} = 10.04 \times \qty{3.0}{mV} + 11.04\,V_\mathrm{OS}$ gives $V_\mathrm{OS} = \qty{1.2}{mV}$. Through a gain of 11, the lab has read the offset to a fraction of a millivolt. The meter by itself could not see it.

::: safety
Use only $\qty{9}{V}$ DC or less, from a battery or from USB, never the mains: this is the rule for every lab of this volume. In this lab the only supply is the $\qty{5}{V}$ of USB, through the board. The MCP6002 may take at most $\qty{6}{V}$, so never put a battery of $\qty{9}{V}$ on it. Put the chip in the right way round, with the notch as in step 2 of the set-up. A chip put in backwards gets hot within seconds. Unplug the board before each change, and never join the pin 5V to GND.
:::
:::
