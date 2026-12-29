---
title: Notes
---

## History

The first half of this chapter began with strings and plates. In his book on sound of 1877 Lord Rayleigh guessed the shape of a swinging string and calculated its tone from the guess. He saw that the tone always comes out a little too high, and that a poor shape gives a good tone. In 1909 the Swiss physicist Walter Ritz made a method of it [@ritz1909]. He built the guess from many simple functions and let algebra find their best mixture. With it he calculated the patterns of sand on a square plate, a problem that nobody had solved. He died in the same year, 31 years old.

Helium was the great test of the new quantum mechanics. The theory of orbits had failed there, for all the skill of those who tried. Egil Hylleraas worked on it in Göttingen and in Oslo, with a mechanical desk calculator. His idea was to write the distance of the two electrons into the guess. Three terms brought him to a few hundredths of an electronvolt [@hylleraas1929]. Today computers use thousands of terms of the same kind. For a nucleus at rest the energy of helium is now known to more than 40 digits [@nakashima2007].

The molecule came at the same time. In 1927 Øyvind Burrau calculated the energy of the ion $\mathrm{H_2^+}$ [@burrau1927]. In the same year Walter Heitler and Fritz London treated $\mathrm{H_2}$ with two electrons [@heitler1927]. A chemical bond now followed from the laws of physics. But where does its energy come from? In 1933 Hans Hellmann pointed to the kinetic energy of the electrons [@hellmann1933]. @tbl:vwk-bond-parts shows why this question has no short answer.

::: note {for=history}
Three people in three countries wrote down the WKB wave in 1926: Gregor Wentzel [@wentzel1926], Hendrik Kramers [@kramers1926] and Léon Brillouin. Kramers also found the share of the soft walls, and with it the $\frac12$ in $n - \frac12$. In the old theory people had put this half in by hand. But Harold Jeffreys had published the same mathematics before them, without any quantum physics [@jeffreys1925]. In Britain you therefore find the name WKBJ. Older still are papers of 1837 by Joseph Liouville and by George Green. Green thought of waves in a canal that gets narrower.
:::

The bouncing neutron was an exercise in textbooks for a long time. A paper of 1978 discussed how to look for it with slow neutrons, and the group in Grenoble cites it [@nesvizhevsky2005]. The slit in Grenoble first showed the lowest level in 2002 [@nesvizhevsky2002]. The better data of 2005 are the ones in the lab.

## Uses today

The variational method is the daily bread of chemistry. Programs build the orbitals of a molecule from hundreds of simple functions, and they turn the free numbers until the energy is lowest. The functions are often Gaussians. One Gaussian is a poor guess for an atom, as you know, but a sum of several is good, and its integrals are fast. In other programs a neural network plays the part of the guess. Its free numbers go into the millions, and the rule is still that of @thm:vwk-bound.

Engineers use it for bridges and towers. They guess the shape in which a building sways and get its lowest frequency from the energies.

WKB is at work wherever a wave runs through something that changes slowly. Sound travels through the ocean over thousands of kilometres. It runs in a layer where its speed is lowest, between two soft turning points. Radio waves turn back in the upper atmosphere, and the phase of the echo tells how the electrons are spread there. The tunnelling current in a tiny transistor is calculated with @eq:vwk-tunnel.

Bouncing neutrons search for new forces. A force that acts only over some micrometres would shift the levels over the mirror. So far they sit where gravity puts them.

## Other books

Griffiths and Schroeter have a chapter on each of the two methods, with helium, the ion $\mathrm{H_2^+}$ and many problems [@griffiths2018]. Shankar connects WKB with the sum over paths [@shankar1994]. Cohen-Tannoudji, Diu and Laloë calculate the ion $\mathrm{H_2^+}$ in full detail, also with better guesses [@cohentannoudji1977]. The paper of 2005 on the neutrons is long and readable, and it shows how much care such a simple idea needs [@nesvizhevsky2005].

## Talk about it

- A method that cannot tell you how large its error is: when would you trust it?
- Two guesses have the same energy, like the tent and the bell in the box. In what sense are they equally good?
- Hylleraas had an idea, and a computer has millions of free numbers. What does each of them teach you about helium?
- "The electron holds the protons together like glue." What is right in this picture, and what is wrong?
- A guess can prove that an ion exists. Can a guess ever prove that an ion does *not* exist?
- The WKB wave is infinite at the turning point, and it is still useful. Where else do you use a formula outside its best range?
- A wave that changes slowly is not reflected. Do you know examples with sound, light or water?
- A neutron cannot lie still on a mirror. Can a book lie still on a table?
- Why did the lab need days of counting? What would you change in the experiment, if money were no question?
- In the lab a pattern is as large as the errors. How do you decide whether it is real?
- Which of the two methods would you use to find the tone of a church bell, and why?
