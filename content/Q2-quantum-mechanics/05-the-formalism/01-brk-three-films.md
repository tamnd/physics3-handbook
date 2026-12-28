---
title: One photon and three films
---

Anyone with polarized sunglasses can cross two films, and does it with some $10^{15}$ photons in each second. We now do it with one photon at a time. A single photon cannot be dimmed to a half. From this small fact the rules of quantum mechanics follow, step by step.

## Dim the light to single photons

A film has an axis. Light whose field swings along the axis passes, and light whose field swings across it is taken away. For a direction in between, @eq:emw-malus says what happens. At the angle $\theta$ between the field and the axis, the film passes the part $\cos^2\theta$ of the intensity. Real films take away a little more. The films of this chapter are ideal unless we say otherwise.

Take a laser pointer of $\qty{1}{mW}$ and $\qty{650}{nm}$. It sends out $\qty{3.3e15}{s^{-1}}$ photons. Put dark glass in its way until a thousand of them are left in each second. The next photon is then $\qty{300}{km}$ behind, so there is never more than one in the apparatus. A detector for single photons answers each of them with a click. This is no thought experiment. Students do it in teaching labs [@thorn2004].

First the photons pass a film that stands at $0°$. This one prepares them: behind it, all photons have the same direction. Then comes a second film at the angle $\theta$, and behind it the detector. With $\theta = 45°$, Malus's law promises half of the light. What do you hear?

You hear half as many clicks. Each click is as strong as before. And the light behind the film has the same colour, so each photon still has the energy $hf$. No one has ever found half a photon. In 1986 a group in Paris sent single photons onto a mirror that lets half of the light through. The two detectors behind it clicked together far less often than any divided light would allow [@grangier1986]. So a photon passes the film as a whole, or it is stopped as a whole.

And which photons pass? @fig:brk-clicks shows such a list. It has no pattern. Yet all these photons were prepared in the same way. Put the second film at $0°$, and all of them pass. Put it at $90°$, and none does. Only between the two does chance come in. Nobody knows a property that the lucky photons have and the others lack. Volume Q5 asks if there could be a hidden one.

::: figure fig:brk-clicks {fig=q2-05-clicks width=1}
Forty photons with the same direction, sent one after the other to a film. A filled dot is a photon that passes, a ring is one that is stopped. The film stands at (a) $0°$, (b) $30°$, (c) $45°$, (d) $70°$ and (e) $90°$ to the direction of the photons. The numbers at the right count the filled dots. The list is simulated with the rule of @eq:brk-pass.
:::

So for one photon Malus's law becomes a statement about chance. The probability to pass is
$$ P = \cos^2\theta . $$ {#eq:brk-pass}
For many photons this gives back the law of the wave.

::: example ex:brk-count (How exact is a count?)
A thousand photons with the direction $0°$ meet a film at $30°$. How many clicks do you expect?

The probability is $\cos^2 30° = 0.75$, so you expect 750. But each photon decides for itself, as a coin does. The spread of such a count is $\sqrt{NP(1 - P)} = \sqrt{1000 \times 0.75 \times 0.25} = 13.7$. So counts between 736 and 764 are normal. A single count of 748 says that $P$ is about 0.75, and it does not say more.

With the laser pointer itself, $N$ is about $10^{15}$ in each second. The spread is then some $10^7$ photons, one part in a hundred million. This is why no one saw the chance in Malus's law for more than a hundred years.
:::

## Two amplitudes

The square in $\cos^2\theta$ looks familiar. By the Born rule a probability is the square of an [[probability-amplitude]] (@eq:dbw-born). So the photon must have an amplitude for "it passes", and one for "it is stopped". Malus's law tells us both:
$$ \cos\theta \quad\text{(it passes)} , \qquad \sin\theta \quad\text{(it is stopped)} . $$ {#eq:brk-two}
The two squares add up to 1, as they must. One of the two things happens.

@fig:brk-one-photon (a) draws this. The photon is an arrow of length 1. Its shadow on the axis of the film is the amplitude to pass. Its shadow on the direction across is the amplitude to be stopped. The picture is that of the field in E1, but the meaning is new. The field was split, and one part of it went on. The arrow of the photon is not a thing that is cut in two. It is a list of chances, one list for every way to turn the film.

::: figure fig:brk-one-photon {fig=q2-05-one-photon width=1}
The arrow of one photon. (a) Its length is 1, and the film stands at the angle $\theta$ to it. The shadow of the arrow on the axis of the film is the amplitude to pass, and the rest is the amplitude to be stopped. (b) Behind the film the photon has a new arrow. It has the length 1 again, and it points along the axis of the film.
:::

## A film makes a new state

What is the direction of a photon that has passed a film at $45°$? You can ask it. Put one more film at $45°$ behind the first one. The measured answer is that every photon passes. Turn this last film to any other angle, and the photons pass as if they had never had another direction than $45°$.

So the photon does not remember its old arrow. It has a new one along the axis of the film, and the new arrow has the length 1 again, @fig:brk-one-photon (b). The film did not find out a direction that was there before. It asked a question to which the photon had no sure answer, and the photon is now in the state that belongs to the answer. Later in this chapter this becomes a rule for every measurement.

## The third film

Now everything is ready. The first film stands at $0°$, the last one at $90°$, and the middle one at an angle $\theta$ between them.

::: derivation der:brk-third (Three films)
Behind the first film the photon has the direction $0°$. It passes the middle film with the probability $\cos^2\theta$. If it passes, it has the direction $\theta$.

The axis of the last film is $90° - \theta$ away from this direction. So it passes the last film with the probability $\cos^2(90° - \theta) = \sin^2\theta$.

Both must happen, so the probabilities multiply. With $2\sin\theta\cos\theta = \sin 2\theta$ this is
$$ \cos^2\theta\,\sin^2\theta = \tfrac14\,(2\sin\theta\cos\theta)^2 = \tfrac14\sin^2 2\theta . $$
:::

A photon that has left the first film passes the other two with the probability
$$ P = \tfrac14\sin^2 2\theta . $$ {#eq:brk-third}
@fig:brk-third shows it. At $45°$ this is $\frac14$. At $20°$ it is 0.10, so less light comes through. At $0°$ nothing comes through. The middle film then copies the first one, and the photons keep the direction that the last film stops. Of the light from the window the first film passes a half. So the bright square in @fig:brk-opening (b) has one eighth of the light of the window.

::: figure fig:brk-third {fig=q2-05-third width=1 interactive=brk-films}
Three films. (a) The two steps for $\theta = 30°$: from the direction $0°$ to the middle film, and from there to the last one. The dashed pieces are stopped at the films. (b) The probability to pass the middle film and the last one, against the angle of the middle film.
:::

Now you see what was wrong with "a film only takes light away". It is true for the number of photons. But the film also changes those that it lets through. We are used to sieves. A sieve sorts things by a property that they have already. Suppose that films were sieves. A photon that gets through all three films would also get through the first and the last one without the middle one. So the third film could only make it darker. You see with your own eyes that it gets brighter. A film is not a sieve.

One middle film saves a quarter of the light. More films in smaller steps save more of it, @fig:brk-row.

::: figure fig:brk-row {fig=q2-05-row width=1}
The part of the light behind the first film that gets through a row of films to $90°$. The row has $N$ equal steps. With one step the films are crossed, two steps are the case of @fig:brk-opening, and nine steps are the row of @ex:brk-row.
:::

::: example ex:brk-row (A row of films)
Put eight films between the crossed ones, so that each film is turned by $10°$ against the one before. A photon behind the first film has to pass nine more. Each one lets it through with the probability $\cos^2 10° = 0.9698$. All nine together give
$$ (\cos^2 10°)^9 = 0.9698^9 = 0.759 . $$
Three quarters of the photons come through, and they have turned by $90°$ on the way. In steps of $1°$ there are 90 films, and the result is $(\cos^2 1°)^{90} = 0.973$. In this way you can lead a state wherever you like, by many small questions. Real films would spoil the game, because each one takes away some more light (@exr:brk-real-films).
:::

::: check chk:brk-three-films
1. A photon passes a film at $0°$ and then meets a film at $60°$. Find the amplitude to pass and the probability to pass. What is its direction behind the film?
2. The middle film of three stands between $0°$ and $90°$, and you let it turn once around. How often does the light come and go?
3. A friend says: "The middle film turns the photons, so that they fit the last film." Which photons does this forget?
:::
