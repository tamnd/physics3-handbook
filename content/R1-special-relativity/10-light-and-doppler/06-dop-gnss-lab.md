---
title: "Lab: the Doppler shifts of navigation satellites from a phone"
---

The satellites of GPS send radio signals at fixed frequencies, and the one that every phone receives has \qty{1575.42}{MHz}. Each satellite moves at \qty{3874}{m/s} (@ex:twn-gps in @sec:twn-clocks-flown), and its motion shifts the frequency that reaches you by a few kilohertz. The chip in the phone measures this shift for each satellite in view, because it must tune to each signal. Android lets an app record the measurements. In this lab you record them for an hour and read the motion of the satellites from them.

::: lab lab:dop-gnss (The Doppler shifts of navigation satellites) {kind=home kit=phone}
*Kit.* An Android phone that records the raw measurements of its satellite receiver, with the free app GnssLogger of Google. Not every Android phone gives raw measurements, and the app tells you whether yours does. An iPhone does not give them to apps at all [@vitale2027]. Without such a phone, use the simulated log of @fig:dop-gnss, the data set `gnss-phone-log`, for steps 3 to 6. A park or a yard with a wide view of the sky. A computer with Python or a spreadsheet.

*Steps.*

1. Go to the park or the yard. Lay the phone flat, face up, on a bench or a wall with an open sky above it, and leave it there without moving it.
2. In GnssLogger, turn on the logging of raw measurements and start a log. Record for 30 to 60 minutes.
3. Copy the log file to the computer. Keep the rows that start with "Raw". Each row gives the time, the number of the satellite (Svid), its system (ConstellationType, 1 for GPS), the frequency (CarrierFrequencyHz), the rate of change of its distance (PseudorangeRateMetersPerSecond) and the strength of the signal (Cn0DbHz).
4. Keep the rows of GPS with a frequency near \qty{1575.42}{MHz}. The rate $\dot r$ is positive when the satellite moves away. Turn it into the Doppler shift with $f_\mathrm{D} = -\dot r f/c$, so \qty{1}{m/s} is \qty{5.25}{Hz}.
5. Take off the error of the phone's own clock. The column DriftNanosPerSecond gives its rate of drift in nanoseconds per second; subtract $0.2998$ times it, in metres per second, from every rate at that time. If the column is empty, use the differences of the rates of two satellites at each time.
6. Plot the corrected rate of each satellite against the time. Note the largest size of a rate, and the times at which a rate passes through zero.

::: safety
Do the lab in a park or a yard, never on a road or at its edge: a person who looks at a phone does not see the traffic. Stay near the phone while it records, and keep out of the sun if the hour is hot.
:::
:::

## What the phone measures

The phone tunes to each signal and measures its frequency against the phone's own clock. The app gives the result as a rate of change of distance, $\dot r = -c f_\mathrm{D}/f$, from @eq:dop-series to first order with $\beta = -\dot r/c$. The rates are uncorrected: an error in the frequency of the phone's clock adds the same amount to all of them. An error of one part in a million in that clock adds \qty{300}{m/s} to every rate. That is why step 5 takes it off.

A satellite moves at \qty{3874}{m/s}, but only the part of its velocity along your line of sight shifts the signal. When it passes straight overhead, it moves across the line of sight, and the rate passes through zero. Near the horizon a larger part of its motion lies along the line.

::: example ex:dop-gps-shift (The Doppler shift of a GPS signal)
*Problem.* A satellite of GPS rises at the horizon on a path that passes overhead. Take the Earth as not turning. The radius of the orbit is $a = \qty{26562}{km}$, and that of the Earth $R = \qty{6371}{km}$. (a) Find the rate of change of the distance, and the Doppler shift of the signal at \qty{1575.42}{MHz}. (b) Find the transverse shift of second order, $\beta^2/2$ of the frequency, with $\beta = v/c$ the speed of the satellite.

*Solution.* (a) The velocity of the satellite is at right angles to its radius $CS$, with $C$ the centre of the Earth. At the horizon your line of sight $OS$ is at right angles to your radius $CO$. So the angle between the velocity and the line of sight equals the angle $\varphi$ between the two radii, and $\cos\varphi = R/a$. The rate is

$$
|\dot r| = v\cos\varphi = \frac{vR}{a} = \frac{3874 \times 6371}{26\,562} = \qty{929}{m/s} .
$$

The rising satellite comes closer, so its shift is positive:

$$
f_\mathrm{D} = \frac{|\dot r|}{c}\,f = \frac{929.2}{2.998 \times 10^8} \times \qty{1575.42e6}{Hz} = \qty{4883}{Hz} .
$$

(b) With $v^2/2c^2 = 8.35 \times 10^{-11}$ from @ex:twn-gps, the transverse shift is $8.35 \times 10^{-11} \times \qty{1575.42e6}{Hz} = \qty{0.13}{Hz}$.

*Check.* The distance $\rho$ to the satellite has $\rho^2 = a^2 + R^2 - 2aR\cos\varphi$, and $\varphi$ changes at the rate $v/a$. The derivative is $\dot\rho = vR\sin\varphi/\rho$. At the horizon $\rho = a\sin\varphi$, which gives $vR/a$ again. The shift of first order is $37\,000$ times the shift of second order.
:::

The Earth also turns, and it carries you toward the east at up to \qty{465}{m/s}, the way the satellites go round. A calculation of all the paths of GPS, with the orbits tilted at $55°$, gives a largest rate of 670 to \qty{760}{m/s} from the equator to latitude $60°$. So the rates of your log should stay below about \qty{800}{m/s}, and the shifts below about \qty{4}{kHz}.

@fig:dop-gnss shows simulated readings of a log of one hour.

::: figure fig:dop-gnss {fig=r1-10-gnss width=1}
Simulated readings, not a measurement. The corrected rates of change of the distance to four satellites of GPS, in metres per second, against the time in minutes, one dot every \qty{30}{s}, for a phone at latitude $45°$. The right axis gives the Doppler shift in kilohertz. A satellite that rises starts with a large negative rate and climbs toward zero; one that sets moves away faster and faster. The dotted lines at $\pm\qty{929}{m/s}$ mark the bound of @ex:dop-gps-shift for an Earth that does not turn.
:::

## What the lab can and cannot see

The lab measures the shift of first order, the part of the motion along the line of sight. The shift of second order, \qty{0.13}{Hz}, is \qty{0.025}{m/s} as a rate. That is usually below the uncertainty that the phone gives for each rate, in the column PseudorangeRateUncertaintyMetersPerSecond. It is also taken off at the source. The clocks of the satellites run at a frequency set lower before launch, so that time dilation and the gravity of the Earth together leave the signal on time (@ex:twn-gps).

::: check chk:dop-gnss-lab
1. A rate in your log is $-\qty{500}{m/s}$. Does the satellite come closer or move away, and what is its Doppler shift at \qty{1575.42}{MHz}?
2. Why must the drift of the phone's clock be taken off before the largest rate is compared with \qty{929}{m/s}?
3. Why does a satellite straight overhead give no shift of first order?
:::
