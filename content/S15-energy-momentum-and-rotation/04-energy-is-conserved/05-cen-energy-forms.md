---
title: Stores and transfers
---

Drop a rubber ball on a hard floor and watch it bounce. It never comes back to the height it fell from, and each bounce is lower than the last. After a while the ball lies still on the floor. By @law:cen-energy, its energy has not gone away. This section names the stores in which a system can hold energy, and the two ways in which energy crosses from one system to another. It then follows the energy of the ball with a new kind of picture.

## Energy stores

An **energy store** is a way in which a system holds energy. This book uses five stores:

- kinetic energy $K$, the energy of a moving body;
- gravitational potential energy $U_g$, the energy of a body and the Earth, which depends on the height of the body;
- elastic energy $U_s$, the energy of a stretched or squashed spring, rubber band or ball;
- thermal energy $E_\text{th}$, the energy of the random motion of the particles in a body, which grows as the body warms;
- chemical energy, the energy that fuel, food and the cells of muscles hold, and that a chemical reaction can release.

The first three are the stores of Chapter 3, and their sum is the mechanical energy (@eq:cen-mechanical). This chapter follows chemical energy only in words, so it needs no symbol. A store is a name for one part of the energy of a system, not a separate thing inside it. The same joules can be counted in $U_g$ at one moment and in $K$ at the next.

Inside a system, energy moves from store to store. A falling ball moves it from $U_g$ to $K$, and friction moves it from $K$ to $E_\text{th}$. Each such change has a cause, such as the work of gravity or the work of a spring.

## Two ways to transfer energy

Energy can also cross the boundary of a system, in one of two ways. The first is work: a force from outside acts on the system while its point of action moves (@sec:wrk-angle). Positive work brings energy in, and negative work takes it out. The second is heating, a flow of energy from a hotter body to a cooler one because of the difference in temperature. A cup of hot tea on a table cools, because heating carries thermal energy from the tea into the air and the table.

With these two transfers, @law:cen-energy says how the energy of any system changes. The energy of the system changes by the work done on it plus the energy that heating brings in. For an isolated system both transfers are zero, so its energy stays the same.

Follow a cyclist who rides up a hill and brakes on the way down, @fig:cen-stores. Where does the chemical energy of the rider go in the end? Her muscles turn some of it into the kinetic energy of the rider and the bike, and into gravitational potential energy on the climb. They turn more of it into thermal energy of her body, and she grows warm. On the way down, the brakes turn kinetic energy and potential energy into thermal energy of the brake pads and the rims. Heating then carries thermal energy from her warm body and the warm brakes into the cooler air. At the end of the ride, the energy that her breakfast held is spread through the air as thermal energy.

::: figure fig:cen-stores {fig=s15-04-stores width=1}
The stores and transfers of a cyclist who rides up a hill and brakes on the way down, with no numbers. Each box is a store, and the tinted boxes are thermal stores. The arrows show where the energy goes, and the two arrows marked heating carry it out into the air.
:::

## A bouncing ball

A bounce has several stores in a short time. As the ball falls, its $U_g$ becomes $K$. When it hits the floor, the ball squashes and stops for a moment, so its $K$ becomes $U_s$ of the squashed rubber. The rubber then springs back and pushes the ball up again. But rubber does not spring back with all of its energy. Part of the energy warms the ball and the floor, and a small part leaves as a sound. The sound spreads out, and it ends as thermal energy of the air.

::: example ex:cen-bounce (A ball that bounces)
A rubber ball of \qty{0.20}{kg} is let go from rest \qty{1.0}{m} above a hard floor, and it bounces back up to \qty{0.60}{m}, @fig:cen-bounce. Find its speed as it reaches the floor and as it leaves it. Find also the energy that goes to thermal energy and sound in the bounce. Leave out the drag of the air.

Inputs: $m = \qty{0.20}{kg}$; $h_1 = \qty{1.0}{m}$; $h_2 = \qty{0.60}{m}$; $g = \const{g}$.

Estimate: with $g \approx \qty{10}{m/s^2}$, $U_g \approx 0.2 \times 10 \times 1 = \qty{2}{J}$ at the start. The ball rises to 60 % of its first height, so about 40 % of \qty{2}{J}, near \qty{0.8}{J}, goes into the bounce.

*The system.* The ball, the Earth, the floor and the air that carries the sound. The level of zero is the floor.

*Let go.* At the start $K = 0$ and
$$ U_1 = m g h_1 = \qty{0.20}{kg} \times \const{g} \times \qty{1.0}{m} = \qty{1.962}{J} . $$

*At the floor, before the bounce.* All of $U_1$ has become kinetic energy, so $\frac{1}{2} m v_1^2 = m g h_1$ and
$$ v_1 = \sqrt{2 g h_1} = \sqrt{2 \times \const{g} \times \qty{1.0}{m}} = \qty{4.4294}{m/s} \approx \qty{4.4}{m/s} . $$

*At the floor, after the bounce.* On the way up, all of the kinetic energy becomes $U_g$ again, up to $h_2$. So
$$ v_2 = \sqrt{2 g h_2} = \sqrt{2 \times \const{g} \times \qty{0.60}{m}} = \qty{3.4310}{m/s} \approx \qty{3.4}{m/s} . $$

*The bounce.* At the top of the rebound, $U_2 = m g h_2 = \qty{0.20}{kg} \times \const{g} \times \qty{0.60}{m} = \qty{1.1772}{J}$. The rest went into thermal energy and sound:
$$ \Delta E_\text{th} = U_1 - U_2 = \qty{1.962}{J} - \qty{1.1772}{J} = \qty{0.7848}{J} \approx \qty{0.78}{J} . $$

Units: $\sqrt{\mathrm{m/s^2} \times \mathrm{m}} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$, and a kilogram times $\mathrm{m/s^2}$ times a metre is a joule.

Check: \qty{0.7848}{J} is 40 % of \qty{1.962}{J}, as the estimate said. A perfect bounce would give $v_2 = v_1$, and the ball would rise to \qty{1.0}{m} again. A ball of soft clay does not bounce at all, so all \qty{1.962}{J} would become thermal energy and sound. The mass cancels in both speeds, but not in the energies.
:::

::: figure fig:cen-bounce {fig=s15-04-bounce width=1}
The energy bars of the ball of @ex:cen-bounce, with the level of zero at the floor. In the bounce, $K$ falls from \qty{1.96}{J} to \qty{1.18}{J}, and the bar of $E_\text{th}$, the thermal energy and the sound, grows to \qty{0.78}{J}. The total stays \qty{1.96}{J}.
:::

If each bounce keeps 60 % of the energy, the rebounds reach \qty{0.60}{m}, then \qty{0.36}{m}, then \qty{0.216}{m}, and so on. Each rebound is lower than the last, and the ball slowly comes to rest. In the end all \qty{1.962}{J} is thermal energy of the ball, the floor and the air.

## Sankey diagrams

A bar chart shows the stores at a few moments. A different picture shows where the energy goes. A **Sankey diagram** draws the flow of energy as bands, with the width of each band in proportion to the energy that it carries. One band comes in, and it splits into the stores or transfers that receive the energy.

@fig:cen-sankey is the Sankey diagram of the bounce of @ex:cen-bounce. The band of \qty{1.96}{J} comes in as $U_g$. A band 60 % as wide runs on as $U_g$ at the top of the rebound. The other 40 % bends away as thermal energy and sound. Energy is conserved, so the widths of the bands that leave always add up to the width of the band that comes in. A Sankey diagram does not show times. It shows only how the energy of a process is shared out at its end.

::: figure fig:cen-sankey {fig=s15-04-sankey width=1 interactive=cen-sankey}
The Sankey diagram of one bounce of the ball of @ex:cen-bounce. The widths are drawn to scale. Of the \qty{1.96}{J} of $U_g$ at the start, \qty{1.18}{J} comes back as $U_g$ at the top of the rebound. The other \qty{0.78}{J} goes to thermal energy and sound.
:::

In the moving version of @fig:cen-sankey, the ball bounces on, and the Sankey diagram updates for each bounce.

::: check chk:cen-energy-forms
1. Name the store that grows in each case: a catapult band that is pulled back; a lift that raises a load at a steady speed; the brakes of a bike on a long ride downhill.
2. A cup of hot tea cools on a table. Is the energy transferred by work or by heating, and where does it go?
3. The ball of @ex:cen-bounce is dropped again from \qty{1.0}{m}, onto a harder floor, and it rebounds to \qty{0.80}{m}. Find the energy that goes to thermal energy and sound.
4. In a Sankey diagram of a bounce, the band that comes in is \qty{2.0}{cm} wide, and the band of $U_g$ that leaves is \qty{1.2}{cm} wide. How wide is the band of thermal energy and sound?
5. Why does a bouncing ball never rise higher than the bounce before?
:::
