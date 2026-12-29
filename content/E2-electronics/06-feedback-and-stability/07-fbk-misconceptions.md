---
title: Misconceptions
---

Four wrong ideas about feedback are common. Each one below comes with the evidence against it.

::: misconception mis:fbk-sound-only (Feedback means a sound loop)
In everyday speech, feedback is the whine of a microphone near its speaker. In a circuit it is any path that brings part of an output back to an input. Every amplifier of Chapter 5 sets its gain that way, with two resistors and no sound at all (@sec:fbk-loop). The lamp of Hewlett's oscillator is a second, slow loop that holds the size of the sine (@sec:fbk-oscillators). Inside a 555, the flip-flop holds its state because its own output feeds its input (@sec:fbk-555). The howl is one loop among many, and the one of them that runs through the air.
:::

::: misconception mis:fbk-positive-bad (Positive feedback is bad)
Positive feedback makes the howl, and it makes an amplifier ring when its phase margin is small. But many circuits need it. The Schmitt trigger uses it to switch firmly and to ignore noise (@sec:fbk-schmitt). A noisy ramp that makes a plain comparator switch 27 times makes it switch once (@fig:fbk-chatter). Every oscillator of this chapter, from the Wien bridge to the 555, runs on positive feedback, set up on purpose. Positive feedback is harmful only where nobody planned it.
:::

::: misconception mis:fbk-loudest (A howl is at the loudest pitch of the speaker)
The howl needs two things at once: a loop gain above 1, and a phase that is a whole number of turns. The phase allows only some pitches, spaced by the inverse of the delay of the sound. The howl takes the allowed pitch with the largest loop gain (@sec:fbk-oscillators). With the band of the chain peaking at $\qty{2.5}{kHz}$, the howl was at $\qty{2407}{Hz}$ at $\qty{1.0}{m}$ and at $\qty{2717}{Hz}$ at $\qty{0.50}{m}$ (@ex:fbk-howl-pitch). It also depends on the microphone, the amplifier and the room, not only on the speaker.
:::

::: misconception mis:fbk-stable-quiet (A stable loop never rings)
Stable means only that a disturbance dies away in the end. How it dies away depends on the phase margin. A loop with $45^\circ$ is stable, yet a step overshoots by 23 % and rings for a period or two. With $20^\circ$ it overshoots by 57 % (@sec:fbk-stability). The photodiode amplifier of Chapter 5 without its capacitor has $2.7^\circ$. It rings at $\qty{47.7}{kHz}$ for many periods after each change of the light, and it is still stable (@fig:fbk-tia-ring). In a loop of two poles, a step that never overshoots needs a margin of about $76^\circ$.
:::
