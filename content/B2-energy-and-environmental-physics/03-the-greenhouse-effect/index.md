---
title: The greenhouse effect
---

::: figure fig:ghg-opening {fig=b2-03-opening width=1}
The Keeling curve: the carbon dioxide in dry air at Mauna Loa, Hawaii, each month from March 1958 to December 2025, in µmol/mol [@noaagml2026; @keeling1976]. After the eruption of Mauna Loa, the values from December 2022 to early July 2023 come from Maunakea, about $\qty{34}{km}$ to the north. The thin line is the monthly mean, which swings up and down each year. The thick line is the same record with the mean cycle of the seasons taken away. The inset shows that cycle over 2015 to 2024: the air holds most carbon dioxide in May and least in September.
:::

In March 1958 Charles David Keeling of the Scripps Institution of Oceanography began to measure carbon dioxide on Mauna Loa, a volcano in Hawaii. The station stands $\qty{3400}{m}$ above the sea, far from cities and forests [@noaagml2026]. @fig:ghg-opening shows what the record has found since then. The first monthly mean was $\qty{315.71}{µmol/mol}$, and the mean of 2025 was $\qty{427.35}{µmol/mol}$, about four molecules in every ten thousand [@noaagml2026].

The curve rises in two ways. Each year it swings by about $\qty{7}{µmol/mol}$. The plants of the north take up carbon dioxide in their summer and give it back in winter. Because most of the land lies in the north, the whole curve follows them. Beneath the swing it climbs, and it climbs faster now than at the start. In the 1960s the yearly mean rose by $\qty{0.86}{µmol/mol}$ a year, and from 2015 to 2025 by $\qty{2.63}{µmol/mol}$ a year.

Four molecules in ten thousand seem far too few to matter. Yet Chapter 2 found that the surface of the Earth, at $\qty{288}{K}$, is $\qty{33}{K}$ warmer than its emission temperature of $\qty{255}{K}$. It also found that what counts is not the air as a whole, but the few gases in it that take in infrared. This chapter explains how they do it.

We start with two spectra, that of the sunlight and that of the infrared of the Earth, and see that they hardly overlap. Then we build a model of the air from layers that let sunlight through and take in infrared. One such layer turns the $\qty{255}{K}$ of Chapter 2 into a warm surface. A layer that takes in three quarters of the infrared gives back the $\qty{288}{K}$ of the real Earth. Then we ask why carbon dioxide and water vapour take in infrared while nitrogen and oxygen do not. We read their bands in a spectrum of the Earth measured from space. Next we find why more carbon dioxide still counts when the centre of its band is black, and why its push grows as a logarithm. Then the planet replies: its air, ice and clouds change as it warms, and the ocean slows the warming. We compare the result with the measured warming. A lab with an infrared thermometer measures how much of the window the clear sky closes.

## Goals

After this chapter you can:

- compare the spectra of sunlight and of the infrared of the Earth, and find from the law of Wien where each one peaks;
- explain why the air lets most sunlight through and takes in most of the infrared of the ground;
- build the model of one layer of air, and find the temperature of the surface and of the layer;
- find the surface temperature under a grey layer that takes in the share $\varepsilon$ of the infrared, and the $\varepsilon$ that gives $\qty{288}{K}$;
- extend the model to $n$ layers, and say what it leaves out;
- say why molecules that change their dipole as they vibrate take in infrared, and why nitrogen and oxygen do not;
- find how a beam of infrared falls off in a gas;
- read the bands of carbon dioxide, ozone and water vapour in a spectrum measured from space;
- find the emission height, and explain why a band that is black at its centre still gives a forcing;
- find the forcing of carbon dioxide from its amount, and say why each doubling adds the same;
- fit the Keeling curve with a trend and a yearly cycle, and find how fast the forcing grows;
- add the Planck response and the feedbacks into the climate feedback parameter, and find the equilibrium warming;
- tell the equilibrium warming from the present warming, and model how fast the planet warms;
- measure the infrared of the clear sky with an infrared thermometer, and find how much of the window the sky closes.

## Are you ready?

This chapter uses the law of Stefan and Boltzmann and the emission temperature of Chapter 2, and Planck's law from Q1. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:ghg-ready
1. Find the emission temperature of the Earth, with $S_0 = \qty{1361}{W/m^2}$, the albedo 0.291 and $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$. (@eq:ebl-te)
2. A black body sends out $\qty{390}{W/m^2}$. Find its temperature. (T1, @eq:htr-stefan)
3. The law of Wien gives the peak of a black body at $\lambda_\text{max} = b/T$, with $b = \qty{2.898e-3}{m.K}$. Find the peak for $T = \qty{1000}{K}$. (Q1, @law:bbr-wien)
4. Solve $2x - y = 0$ and $x - 2y = -3$ for $x$ and $y$.
:::

## Predict

Computations of the air find that a doubling of carbon dioxide cuts the infrared that leaves the Earth by about $\qty{3.7}{W/m^2}$ [@ramaswamy2001]. This is the cut at first, before the Earth warms in reply. Before you read on, guess what a second doubling, to four times the first value, would do. Would it cut the infrared by $\qty{3.7}{W/m^2}$ more, by more than that, or by less? Write down your guess and a reason. Section 3 gives a first clue, and Section 4 answers it.
