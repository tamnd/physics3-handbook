---
title: The notebook
---

A result is only as good as the record behind it. Someone who wants to check it, or you a year later, must see what was read and under what conditions. They must also see what was done with each reading. The notebook is that record. It is written while the work goes on, not afterwards from memory.

## What goes in

@fig:rpt-notebook shows a page written for Part B of @sec:sys-amplitude-lab. Five kinds of entry make such a page useful.

- *Date, place and conditions.* Write the date and the time, the room, the temperature and the instrument by name. An effect that looks unimportant today may explain a strange result later. For a value of $g$ the place counts too, since its latitude and height set the reference of @sec:rpt-gravity-model.
- *Raw readings, as read.* Write each reading with its unit before any arithmetic. A mean with no readings behind it can never be checked. A reading converted in your head can be wrong and leave no trace.
- *Mistakes, struck out and kept.* Draw one line through a wrong entry, so that it stays readable, and write why. Do not erase it or tear out the page. A reading left out of a mean is marked so, with its reason written at the time, before the mean is known (@sec:sys-blind).
- *The model and the budget.* Write the measurement model as it was used, with the value and the source of each input. A budget changes as you learn. Keep each version, with a word on what changed.
- *Data files with versions.* A file of readings gets a name with its date and is never overwritten. A spreadsheet or a program that turns readings into a result gets a version number. The notebook says which version gave which number.

::: figure fig:rpt-notebook {fig=f2-13-notebook width=1}
A page of a notebook for Part B of @sec:sys-amplitude-lab, with the simulated readings of Chapter 12 and one made-up drop struck out. The page holds the date, the place and the conditions, the ten times of fall as read, their mean and scatter, the model of the time read by the phone, and the names of the data files. Notes on the right say what each part of the page is for.
:::

## Why it pays

The data sets of this book follow the same rules. Each sits in a folder of `data/` with the file as it was fetched, its checksum, and an extract made by a program that anyone can run again. So every printed number can be traced back to a file. The lab of Chapter 12 could reuse the drops of Chapter 8 only because they had been kept as read.

A notebook also guards against a quiet fault, deciding what to keep after seeing the result. When the rule for rejecting a reading is written before the mean is known, the mean cannot steer it. The page of @fig:rpt-notebook says why the fourth drop was repeated, on the same line and at the same time.

::: check chk:rpt-notebook
1. A student writes in her notebook only the mean of ten drops, 451.2 ms. Name two things that nobody can check later.
2. Why is a wrong entry struck out with one line rather than erased?
3. A spreadsheet gave $g = \qty{9.8222}{m/s^2}$ last week and gives 9.8215 m/s² today. What should the notebook hold to find out why?
:::
