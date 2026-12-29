---
title: Feedback and stability
---

::: figure fig:fbk-opening {fig=e2-06-opening width=1}
A loop through the air. The microphone picks up a sound, the amplifier makes it larger, and the speaker sends it back into the room. Sound covers $\qty{1.0}{m}$ in $\qty{2.9}{ms}$, so the same sound reaches the microphone again and goes round once more. When each trip makes it larger, it grows into a howl at one pitch.
:::

At a school concert a singer walks on stage with a microphone, and the speakers let out a loud whine. Somebody at the mixing desk turns a knob, and the whine stops. It has a name, *acoustic feedback*, and @fig:fbk-opening shows where it comes from. The microphone hears the room. The amplifier makes what it hears larger, and the speaker plays it back into the same room. Part of that sound reaches the microphone again, a few milliseconds later, and goes round once more.

If a sound comes back weaker than it left, it dies away after a few trips. If it comes back stronger, it grows on every trip, until the amplifier runs out of voltage. Then the system howls. It howls at one pitch, not at all pitches at once, and the pitch changes when the microphone moves. So the question of this chapter is: why does a microphone near a speaker howl, and how is the pitch chosen?

Chapter 5 used the same kind of loop on purpose. Part of the output of an op-amp went back to its inverting input, and the gain became the ratio of two resistors. There the signal that came back opposed the change that caused it. In the howl the signal that comes back adds to it. A precise amplifier and a howling one differ only in the sign and the timing of what comes back.

The chapter first writes the gain of any loop and finds what feedback buys. It buys a gain that does not depend on the parts, less distortion and a wider band. Then it follows the phase of the loop with the frequency. A loop that is steady at low frequencies can turn its feedback round at high ones. The phase margin says how near a loop is to that, and how much it rings after a step. Oscillators are loops that turn their feedback round on purpose, at one frequency, and the howl is one of them. The second half of the chapter makes square waves with a loop of two thresholds, the Schmitt trigger, and with the 555 timer. It ends with a lab that measures the frequency of a 555 on a battery of $\qty{9}{V}$.

The chapter uses the gain of an op-amp with feedback and the photodiode amplifier from Chapter 5. From Chapter 2 it takes the Bode plot, the phase of an RC filter and the ringing of a circuit of the second order.

## Goals

After this chapter you can:

- write the gain of a loop with feedback, and say what negative feedback buys and what it costs;
- find the loop gain of a circuit, the frequency where its size is 1 and its phase margin, and tell from the margin how much the loop rings;
- explain why the photodiode amplifier of Chapter 5 needs its small capacitor;
- state the Barkhausen condition, and use it to find the frequency and the gain of a Wien bridge oscillator and of a phase-shift oscillator;
- predict the pitch of a howl from the distance between a microphone and its speaker;
- build a relaxation oscillator from a Schmitt trigger and from a 555 timer, and measure its frequency against the formula of the data sheet.

## Are you ready?

This chapter uses the loop of an op-amp, the RC low-pass and the ringing of a circuit of the second order. Try the questions. If an answer is wrong, read again @sec:opa-ideal, @sec:sig-bode and @sec:sig-second-order.

::: check chk:fbk-ready
1. An op-amp with $A_0 = 25\,100$ has $\beta_\mathrm{f} = 1/101$. Find its ideal gain, and its closed-loop gain from @eq:opa-loop.
2. A low-pass of $\qty{10}{kΩ}$ and $\qty{10}{nF}$ has its corner at $\qty{1.59}{kHz}$. Find the size and the phase of its gain at the corner and at $\qty{15.9}{kHz}$.
3. A circuit with $Q = 3$ gets a step at its input. About how many times does it swing before the ringing is hard to see? What overshoot does $Q = 1$ give?
4. Sound moves at $\qty{343}{m/s}$ in air at $\qty{20}{°C}$. How long does it take to cross $\qty{1.0}{m}$? Which frequency has that time as its period?
:::

## Predict

::: figure fig:fbk-predict {fig=e2-06-predict width=0.8}
A microphone $\qty{1.0}{m}$ from its speaker, with the gain turned up until the system howls at $\qty{2.4}{kHz}$. Then the microphone moves to $\qty{0.50}{m}$, and the gain stays where it was. The sound now comes back in half the time. What is the pitch of the new howl?
:::

Before you read on, look at @fig:fbk-predict. With the microphone at $\qty{1.0}{m}$ the sound takes $\qty{2.9}{ms}$ to come back, and the howl is at $\qty{2.4}{kHz}$. Move the microphone to half the distance. The sound now comes back in half the time, with twice the pressure. Does the pitch double, to $\qty{4.8}{kHz}$? Does it stay at $\qty{2.4}{kHz}$, or move a little? Write down a number and a reason. @ex:fbk-howl-pitch gives the answer.
