---
title: Notes
---

## History

::: note {for=history}
**A review that began with an oil company.** The company BP first published its Statistical Review of World Energy in 1952. It grew into the main yearly source of energy data by country. In 2023 the Energy Institute, a professional body in London, took it over. The data of this chapter come from its editions of 2025 and 2026 [@ei2025; @ei2026].

**Kilowatt hours a day.** In 2009 the physicist David MacKay wrote a book on whether Britain could live on its own renewable energy. He counted every use of energy, from a car to a hot bath, in kilowatt hours a day for each person, a unit that anyone can picture. He then counted the supply that wind, sun, water and waves could give in the same unit [@mackay2009]. @eq:enu-kwh-day turns his unit into watts.
:::

## Sources and further reading

- **Units and the chain of conversions.** Andrews and Jelley wrote a text on energy for students of physics and engineering [@andrews2017]. It gives the units, the efficiencies of power stations and the chain from primary to useful energy.
- **One person.** MacKay counts the energy of a person in Britain, use by use, in kW h a day. His book is free to read online [@mackay2009].
- **The data.** Our World in Data gives the energy, the electricity and the population of each country and year in one open file [@owid2026energy]. The data set data/B2/owid-energy of this book is an extract of it, with the script that made it.
- **The two methods.** Our World in Data explains in a note why it moved to the physical energy content method in 2026, a year after the Statistical Review [@owid2026method]. The note also shows what changed in its charts.
- **The balance of a country.** The United Nations publishes the energy balance of every country in one form each year, free to read [@unsd2025balances]. The data set data/B2/vietnam-balance keeps the page of Vietnam for 2023 and checks every sum of it.
- **The flows of the United States.** Each year the Lawrence Livermore National Laboratory draws a Sankey diagram of the energy of the United States [@llnl2026flow]. It shows the energy services and the rejected energy.
- **Sunlight and land.** The Global Solar Atlas maps the sunlight on the ground for every place on Earth [@gsa2026]. The statistical yearbook of Vietnam gives its area and its people [@nso2025yearbook].

## Model limits

- **A mean per person.** The energy per person divides all the energy of a country, factories and lorries included, by its people. It is not the energy of a home. It hides the spread between rich and poor inside a country.
- **What the data count.** The data count traded fuels and electricity. They leave out wood, charcoal and dung that families gather or make, and the food of people and animals. Where people cook on wood, the energy per person in the data is far too low.
- **Where goods are made.** A country is charged with the energy of the goods made inside it. Goods made in China and bought in Europe add to the energy of China, not of Europe.
- **The chain.** The efficiencies of @ex:enu-chain are model values. A real power station changes its efficiency with its load, and the losses of a grid change with the hour and the distance.
- **The factor of substitution.** The value $\eta_\text{s} = 0.410$ is a choice of the statistics for 2024, not a property of any power station. Another factor gives other shares.
- **The balance.** A balance is built from reports of mines, refineries, power stations and sellers of fuel, and the rows do not always meet. Vietnam in 2023 shows a statistical difference of $\qty{30.2}{TW h}$, and coke ovens that seem to make energy.
- **The users' efficiencies.** The efficiencies of the users in @fig:enu-llnl are round values for the United States. The machines of Vietnam differ: more motorbikes, fewer cars and more coal furnaces.
- **Estimates and the lab.** The estimates of @sec:enu-estimates rest on model values, and the sample record of the lab is simulated. One hot day of a home is not its year.

## Uses today

- **Bills.** The electricity bill of a home in Vietnam counts kilowatt hours, with a higher price for each step of use in a month.
- **Labels on appliances.** A fridge sold in Vietnam carries an energy label. It gives the electricity of a year in kW h, which turns into a mean power with the factor 8760 hours.
- **Plans of a country.** A plan for the electricity of a country starts from the energy per person and its growth. It also needs the chain of efficiencies from the fuel to the user.
- **Comparing sources.** Reports on the share of renewable energy must say which method they use. The same country can show a share of hydro of 7 percent or of 15 percent.
- **Plans of the grid.** The planners of a grid read the flows of a balance to see how much fuel each new power station would save. They also see how much electricity each sector will need.

## Talk about it

1. A friend reads that Vietnam uses 1.47 kW for each person and says that their home uses much less. Explain where the rest of the energy goes.
2. Two reports give the share of wind and solar in a country, one by the substitution method and one by the physical energy content method. Decide which one to quote when you compare the fuel that the country saves, and give your reason.
3. Discuss whether the energy per person is a fair way to compare a country that makes goods for the world with one that buys them.
4. In @fig:enu-sankey, find the largest grey band. Discuss which change would shrink it most: better power stations, more wind and sunlight, or less use.

Show a friend: find the energy label of a fridge at home and read its kilowatt hours of a year. Turn them into a mean power in watts with the 8760 hours of a year. Set it beside the 97 W of the friend's own body.

## Where it goes

Chapter 2 meets a much larger flow: the sunlight that falls on the Earth, about $\qty{1.7e17}{W}$, about nine thousand times the power that people use. Chapter 4 explains why a coal power station loses more than half of its fuel, the largest loss in @fig:enu-chain. Chapter 13 builds an energy budget of a home and of a country from the units and the counts of this chapter.
