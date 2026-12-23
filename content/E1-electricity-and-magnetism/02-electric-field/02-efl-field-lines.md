---
title: Field lines
---

Look again at the arrows of @fig:efl-point-field-grid. Near the charge they crowd each other, far from it they are too small to see, and between them you have to guess. The field is a vector at every point of space, and no drawing can show all of them. Faraday drew the field in a second way, as lines. A map of lines shows the direction of the field everywhere at once, and with one more rule it shows the strength too.

## The rules of the lines

::: definition def:efl-field-line (Field line)
A **field line** is a curve that has the direction of the electric field at each of its points. An arrow on the line shows the direction of $\mathbf{E}$.
:::

A [map of field lines]{.idx key="field line!map of"} follows these rules.

1. At each point, the line is tangent to $\mathbf{E}$. The force on a positive charge at that point is along the line, in the direction of the arrow.
2. Lines start on positive charges and end on negative charges. When the net charge is not zero, the extra lines start or end far away.
3. The number of lines that start or end on a charge is in proportion to the size of the charge.
4. Where the lines are close together the field is strong, and where they are far apart it is weak.
5. Two lines never cross. At each point the field has one direction, so only one line can go through it. The only exception is a point where $\mathbf{E} = 0$, which has no direction.

The lines of this chapter are computed, not drawn by eye. From a point near a charge, the computer takes a small step $\mathrm{d}s$ in the direction of the field, computes the field at the new point, and takes the next step:
$$ \frac{\mathrm{d}\mathbf{r}}{\mathrm{d}s} = \frac{\mathbf{E}(\mathbf{r})}{\lvert\mathbf{E}(\mathbf{r})\rvert} , $$ {#eq:efl-line-ode}
where $s$ is the length along the line. This is an ordinary differential equation for the curve $\mathbf{r}(s)$. The figures solve it with the fourth-order Runge-Kutta method of math3:N1, Chapter 17, with steps of about one hundredth of the distance between the charges. Each map starts the lines on a small circle round each positive charge, evenly spaced in angle; the number of lines on each charge is in proportion to the charge. A line stops when it reaches a negative charge or goes far outside the picture. When the net charge is negative, the program also starts lines on the negative charges and follows them backward, against the field. The program `sims/E1/fieldlines` traces the lines of the maps in this section in the same way. It also checks where each line ends and that no two lines cross. For $+2q$ and $-q$ with 12 lines for each unit of charge, 12 of the 24 lines from $+2q$ end on $-q$, and the other 12 go far away.

## Maps of one, two and four charges

The field of one charge points straight away from it or straight toward it, so its lines are straight (@fig:efl-lines-one). In space they go out evenly in all directions, like the spines of a sea urchin. The page shows only the lines in one plane through the charge.

::: figure fig:efl-lines-one {fig=e1-02-lines-one width=0.9}
The field lines of (a) a positive charge and (b) a negative charge. The lines are straight and evenly spread in angle; they leave $+q$ and come in to $-q$.
:::

Two charges of the same size and opposite sign give the pattern of @fig:efl-lines-dipole. Every line that leaves $+q$ ends on $-q$. Those that leave it toward $-q$ are short and close together: the field is strong between the charges, as @ex:efl-midway found. Those that leave on the far side make wide loops, and some of them go outside the picture before they come back to $-q$.

::: figure fig:efl-lines-dipole {fig=e1-02-lines-dipole width=0.8}
The field lines of $+q$ and $-q$. All 16 lines that leave $+q$ end on $-q$. Between the charges the lines are dense and the field is strong.
:::

Two equal positive charges give a different pattern (@fig:efl-lines-like). No line goes from one charge to the other. The lines between the charges turn away from each other, and the field is zero at the midpoint, where the fields of the two charges have the same size and opposite directions. The lines of the opening figure (@fig:efl-opening) show a mix of both patterns. Far from the pair, at distances much larger than the distance between the charges, the lines are straight again, and the map looks like the map of one charge $+q$, the net charge.

::: figure fig:efl-lines-like {fig=e1-02-lines-like width=0.8}
The field lines of two equal positive charges. No line joins the charges. At the open circle midway between them the field is zero. The lines that leave the charges toward each other turn away from it, up and down.
:::

With more charges the maps get richer, but the rules stay the same. @fig:efl-lines-square puts four charges on the corners of a square. When all four are positive, the field is zero at the centre by symmetry, and the lines bend away from it. When the signs alternate, the lines go from each positive charge to its two negative neighbours. Far from the square the field falls faster than the field of one charge, because the four charges add to zero and their fields almost cancel.

::: figure fig:efl-lines-square {fig=e1-02-lines-square width=0.8}
Four charges on the corners of a square. (a) Four equal positive charges: the field is zero at the centre. (b) Charges of alternating sign: each line goes from a positive charge to one of its negative neighbours.
:::

@fig:efl-lines-near-line puts a positive charge above a long line of negative charge. Near the point charge the lines are almost straight, as for a charge on its own. Further away they bend down and end on the line. Far along the line, away from the point charge, the lines come onto the line at right angles, from above and from below, as for a long line of charge on its own (@sec:efl-continuous).

::: figure fig:efl-lines-near-line {fig=e1-02-lines-near-line width=0.8}
A positive point charge above a long line of negative charge, which the program models as an evenly charged segment. The lines from $+q$ bend down and end on the line. Further along the line, lines come onto it at right angles from above and from below.
:::

## The number of lines measures the field

Rule 4 is more than a picture. Put a charge $q$ at the centre of a sphere of radius $r$, and draw $N$ lines from it evenly in all directions in space. All $N$ lines cross the sphere, which has the area $4\pi r^2$. The number of lines per unit area of the sphere is
$$ \frac{N}{4\pi r^2} . $$
It falls as $1/r^2$, the same as the field $E = kq/r^2$. A sphere of twice the radius has four times the area, and the same lines cross it (@fig:efl-line-density). So the [density of the lines]{.idx key="field line!density of"}, counted on a small area at right angles to them, is in proportion to the strength of the field. With $N$ in proportion to $q$ (rule 3), the density is $E$ times a constant that is the same for all charges.

::: figure fig:efl-line-density {fig=e1-02-line-density width=0.8}
The same lines of a charge $q$ cross a sphere of radius $r$ and a sphere of radius $2r$. A cone of lines that crosses the area $A$ on the inner sphere crosses the area $4A$ on the outer one. The density of the lines falls by 4, as the field does.
:::

This counting holds for any set of charges, because the field of each charge falls as $1/r^2$ and the fields add. It is the start of Gauss's law in Chapter 3: the number of lines that leave a closed surface, less the number that enter it, measures the charge inside. You can use it already to read a map. In @fig:efl-opening, 24 lines leave $+2q$ and 12 end on $-q$. Twelve lines of the net charge $+q$ go away to large distances, as rule 2 says.

::: check chk:efl-lines
1. Can a field line start on a negative charge?
2. In a map, 30 lines leave a charge $A$ and 10 lines end on a charge $B$. All lines of $A$ that do not end on $B$ go away to large distances. What are the signs of $A$ and $B$, and what is $q_A/q_B$?
3. Why can two field lines not cross at a point where $\mathbf{E} \neq 0$?
4. Far from the pair of charges $+3q$ and $-q$, what does the map of lines look like?
:::

## Where the lines fail

Field lines are a good picture, but a picture with limits.

- A map on paper shows the lines in one plane. In space the lines of a point charge spread over a sphere, and their density falls as $1/r^2$. In the plane of the page the same lines spread over a circle, and their density in the page falls as $1/r$. So the density on the page shows where the field is strong and where it is weak, but not by the right factor. In @fig:efl-opening the count of 12 lines on $-q$ is still right. The lines that end on $-q$ leave $+2q$ at less than $90^\circ$ from the direction of $-q$: that is half of the directions in the plane, and also half of the directions in space. In other maps the counts in the plane and in space differ.
- A field line is not the path of a charge. A charge at rest starts to move along the line through its place, because its acceleration has the direction of $\mathbf{E}$. Once it moves, its velocity points along its path, and the force bends the path. Where the line curves, the charge leaves it. @sec:efl-motion treats the motion.
- The field exists between the lines too. A map with 12 lines and a map with 24 lines show the same field. The number of lines is a choice of the person who draws them.
- At a point where $\mathbf{E} = 0$, such as the midpoint of @fig:efl-lines-like, the field has no direction, and lines can meet there.
