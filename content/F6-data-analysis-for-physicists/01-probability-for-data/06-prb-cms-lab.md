---
title: "Lab: the four-lepton events"
---

Every number of this chapter about the CMS events came from one file, the extract of the data set. This lab starts from the six files that CMS published. You read them with your own Go program, rebuild each mass from the leptons, and count the window and the sidebands again. If your counts differ from the text, one of us has made a mistake, and you can find out which.

::: lab lab:prb-cms (The four-lepton events in Go) {kind=data data=cms-higgs4l}
*Goal.* Read the six CSV files of the CMS open data in Go. Rebuild the mass of four leptons of each event with @eq:prb-mass to 0.01 GeV. Draw the spectrum in bins of 3 GeV, and count the window from 121 to 130 GeV and the sidebands from 103 to 118 and from 133 to 148 GeV.

*Kit.* A computer with Go and Python 3 and an internet connection. The files of record 5200 of the CERN Open Data Portal, under CC0 [@mccauley2019], under 100 kB in all.

*Steps.*

1. Make an empty folder `raw` and run `python fetch.py --raw raw` in `data/F6/cms-higgs4l`. It downloads `4mu_2011.csv`, `4mu_2012.csv`, `4e_2011.csv`, `4e_2012.csv`, `2e2mu_2011.csv` and `2e2mu_2012.csv`, and checks their SHA-256 sums.
2. Open one file in a text editor. Find the columns `E1`, `px1`, `py1` and `pz1` of the first lepton, and the column `M`.
3. Write a function that reads one file into a slice of events, with the four leptons of each. Find each column by its name in the header, not by its place.
4. Write a test that reads the six files and checks that there are 278 events in all.
5. Rebuild the mass of each event from its four leptons. Test that it agrees with `M` within 0.01 GeV for every event.
6. Count the masses in bins of 3 GeV from 70 to 181 GeV. Print one line per bin, with a mark for each event.
7. Count the events from 121 to 130 GeV and in the two sidebands. Compute $b$, $u(b)$ and the tail $P(k \ge N \mid b)$ with the package `counts`.
:::

## Reading the files

The function `Read` of the package `fourlep` is one answer to step 3. It finds the columns by their names. So it reads the six raw files and the extract alike, though the extract has two more columns in front:

```go file=examples/F6/fourlep/fourlep.go region=read
// Read returns the events of a CSV file of record 5200 of the CERN Open
// Data Portal, or of the extract events.csv, which has the same columns.
func Read(path string) ([]Event, error) {
    f, err := os.Open(path)
    if err != nil {
        return nil, err
    }
    defer f.Close()
    rows, err := csv.NewReader(f).ReadAll()
    if err != nil {
        return nil, err
    }
    col := map[string]int{}
    for i, name := range rows[0] {
        col[name] = i
    }
    var evs []Event
    for _, r := range rows[1:] {
        num := func(name string) float64 {
            i, ok := col[name]
            if !ok {
                if err == nil {
                    err = fmt.Errorf("%s: no column %s", path, name)
                }
                return 0
            }
            v, e := strconv.ParseFloat(r[i], 64)
            if e != nil && err == nil {
                err = fmt.Errorf("%s: column %s: %w", path, name, e)
            }
            return v
        }
        ev := Event{Run: int64(num("Run")), Number: int64(num("Event")), M: num("M")}
        for i := range ev.Leptons {
            s := strconv.Itoa(i + 1)
            ev.Leptons[i] = Lepton{int(num("PID" + s)), num("E" + s), num("px" + s), num("py" + s), num("pz" + s)}
        }
        if err != nil {
            return nil, err
        }
        evs = append(evs, ev)
    }
    return evs, nil
}
```

An error in any number stops the reading, with the file and the column in the message. So does a missing column. Without that check the map would give the place 0, and the program would read the first column in its stead without any error.

The histogram and the counts take a few lines each:

```go file=examples/F6/fourlep/fourlep.go region=hist
// Hist counts the masses in n bins of the width w from lo.
func Hist(m []float64, lo, w float64, n int) []int {
    h := make([]int, n)
    for _, v := range m {
        if i := int(math.Floor((v - lo) / w)); i >= 0 && i < n {
            h[i]++
        }
    }
    return h
}

// Count returns the number of masses with lo <= m < hi.
func Count(m []float64, lo, hi float64) int {
    n := 0
    for _, v := range m {
        if lo <= v && v < hi {
            n++
        }
    }
    return n
}
```

A bin includes its lower edge and not its upper one, so an event at 130.00 GeV falls outside the window. Use the same rule everywhere, or a count can change by one between two programs.

## What you should find

The test `TestCMS` of the package does steps 4 to 7. All 278 masses agree with `M` within 0.01 GeV. From 70 to 181 GeV there are 102 events. The window holds 12, and the sidebands hold 3 and 11, so $b = 14 \times 9/30 = 4.2$. The tail is 0.00137, as in @ex:prb-tail. Bins of 2 GeV from 80 to 100 GeV show the Z peak of @fig:prb-z-peak. They hold 0, 0, 3, 7, 8, 13, 7, 4, 5 and 0 events.

::: figure fig:prb-lab-spectrum {fig=f6-01-lab-spectrum width=1 interactive=prb-sidebands}
The 112 events from 64 to 187 GeV, with the masses rebuilt from the energies and momenta, in bins of 3 GeV. The window from 121 to 130 GeV is in the accent, and the sidebands from 103 to 118 GeV and from 133 to 148 GeV are grey. The window holds 12 events and the sidebands 14, which give the background 4.2 and the tail 0.00137.
:::

@fig:prb-lab-spectrum is the spectrum that your program should draw. In the moving figure you move the window and the sidebands. Sliders set the centre and the width of the window, the gap between window and sidebands, and the width of each sideband. The figure gives $N$, $N_\mathrm{sb}$, $b$ with its uncertainty, and the tail at each setting. Try these four. A window of 3 GeV at the centre holds the bin of 7 on a background of 1.4. A window of 15 GeV holds 15 events on a background of 9, with the tail 0.041. Sidebands of 5 GeV hold only 2 events, and the tail of $4.6 \times 10^{-7}$ rests on almost nothing. Sidebands of 25 GeV reach the Z peak on the left, and the background rises to 5.94.

## Where it fails

The rebuilt masses agree with `M` because both come from the same rounded numbers in the files. That checks your program, not the detector. The files keep only the events that passed the selection of the analysis example. The record warns that they "are not suitable for a full physics analysis" [@mccauley2019]. The counts of this chapter teach the method. They do not repeat the discovery, which used far more information about each event [@chatrchyan2012].

::: check chk:prb-lab
1. Why should a program find a column by its name and not by its place?
2. An event has $m_{4\ell} = 121.00$ GeV. Is it in the window from 121 to 130 GeV with the rule of `Count`? And one at 130.00 GeV?
3. Sidebands of 18 GeV each, on both sides of the window of 9 GeV, hold 18 events. What is $b$?
:::
