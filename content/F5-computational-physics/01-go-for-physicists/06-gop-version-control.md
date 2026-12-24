---
title: Keeping a history
---

The swapped update of @sec:gop-debugging came from an edit. Whoever finds such a fault wants to know which edit made it and what the code looked like before. A version control system keeps every version of every file, with the reason for each change. This book uses git, the most widely used of them.

## Commits and differences

The command `git init` turns a folder into a repository. A **commit** is a snapshot of the files with a message, an author, a time and a hash that names it. After an edit, `git add fall.go` marks the file for the next commit, and `git commit -m "fall: land inside the last step"` makes it. The command `git log --oneline` lists the commits, newest first, by the first seven digits of their hashes.

The command `git diff` shows what has changed since the last commit, line by line. For the swapped update of version C it prints

```text
@@ -31,11 +31,12 @@ func Land(h, g, dt float64) float64 {
     // region euler
     t, y, v := 0.0, h, 0.0
     for {
-        next := y + v*dt // the old velocity moves the ball
+        v -= g * dt // the new velocity moves the ball
+        next := y + v*dt
         if next <= 0 {
             return t - y/v // the ground is reached inside this step
         }
-        t, y, v = t+dt, next, v-g*dt
+        t, y = t+dt, next
     }
     // endregion
 }
```

A line that starts with `-` was removed and a line with `+` was added. The first line gives the place: 11 lines from line 31 became 12. Read the difference before each commit. It is the last cheap chance to see a change that was not meant.

A commit should hold one change and say why. The message "fall: move the velocity update" names the change. The message "fix" names nothing, and in a year nobody will know what it fixed. Run the tests before each commit, so that every commit in the history passes them.

A **branch** is a line of commits that can grow apart from the main one. The command `git switch -c midpoint` starts a branch for a trial, say a new method of stepping. If the trial works and its tests pass, `git merge` brings it into the main line. If not, the branch is deleted and the main line never saw it.

## Finding the commit that broke a test

Suppose the tests passed at the commit tagged `v1`, and they fail 99 commits later. One of the 99 commits brought the fault. Testing them one by one takes up to 98 runs. The command `git bisect` finds it by halving instead. It checks out the commit in the middle of the commits still in doubt and runs the test there. If the test passes, the fault came later; if it fails, the fault came at that commit or earlier. Each run halves the commits in doubt.

The command `git bisect run` does the runs by itself. It takes a command that exits with 0 for a good commit and with another code for a bad one, as `go test` does:

```text
$ git bisect start HEAD v1
Bisecting: 49 revisions left to test after this (roughly 6 steps)
[bb741064339c614e5a18f8ad94d1e247875ef2d5] commit 50
$ git bisect run go test ./...
running 'go' 'test' './...'
Bisecting: 24 revisions left to test after this (roughly 5 steps)
[978aaac2321d214d0beb760faac686e3ff32f673] commit 75
```

These are the first lines from a small repository made for the purpose. Its history has 100 commits, and commit 64 swapped the updates of `Land`. The search tested commits 50, 75, 62, 68, 65, 64 and 63, in that order. It then printed the hash of commit 64 and the words `is the first bad commit`, with the message and the files of that commit. @fig:gop-bisect draws the seven runs. The command `git bisect reset` returns to where the search began.

::: figure fig:gop-bisect {fig=f5-01-bisect width=1 interactive=gop-bisect}
A history of 100 commits, oldest at the left. Commit 1 is known to pass and commit 100 to fail. Each row is one run of `git bisect`, from the top. The bar is the range of commits still in doubt, and the dot is the commit tested. The seven runs test commits 50, 75, 62, 68, 65, 64 and 63. Open dots passed and filled dots failed. The search ends at commit 64, the first that fails.
:::

::: example ex:gop-bisect (Seven tests out of 100)
The tests pass at commit 1 and fail at commit 100. How many runs does bisection need to find the first bad commit, and how many does a search one commit at a time need?

*The commits in doubt.* Any of the commits 2 to 100 can be the first bad one, so $N = 99$ are in doubt.

*Bisection.* Each run leaves at most half of them, rounded up, in doubt. After $k$ runs at most $\lceil N/2^k \rceil$ remain. One remains when $2^k \ge N$, so $k = \lceil \log_2 99 \rceil = 7$, since $2^6 = 64$ and $2^7 = 128$.

*One at a time.* Testing commits 2, 3, 4 and so on stops at the first that fails. If that is commit 100, the search runs 98 tests, since commit 100 is already known to fail.

For a suite that takes ten minutes, bisection takes 70 minutes and the slow search up to 16 hours. For 1000 commits, bisection needs 10 runs.
:::

Bisection rests on three conditions. The fault must enter at one commit and stay in every later one. The test must give the same verdict each time it runs on the same commit. And every commit must build. A test that fails at random sends the search the wrong way, and a fault that comes and goes has no first commit. A commit that does not build is passed over with `git bisect skip`, or by a script that exits with the code 125. The moving version of @fig:gop-bisect lets you set the length of the history and the first bad commit. It then shows the commits in doubt after each run. It tests the middle commit, rounding down, so for 100 commits it tries 63 before 64; git broke that tie the other way.

## Runs that can be repeated

A number from a program can be checked only if the run can be repeated. Four things fix a run: the code, the tools, the inputs and any random numbers. Record each of them with the output.

- The code is fixed by the hash of its commit, from `git rev-parse HEAD`. A program built with `go build` in a repository carries that hash, and `go version -m` prints it as `vcs.revision`.
- The tools are fixed by the version of Go. The `go` line of `go.mod` names the least version, and `go version` names the one in use.
- The inputs are the flags and the files that the program read. A file is fixed by its checksum, as the data sets of this book are.
- Random numbers are fixed by their seed. A generator made with `rand.New(rand.NewPCG(1, 2))` from `math/rand/v2` gives the same numbers on every run.

The header of an output file is the natural place for these facts. Even then, the last digits can differ between two kinds of processor. The specification of Go allows the compiler to fuse a multiplication and an addition into one operation with one rounding. The compiler does so for some processors and not for others. Chapter 2 shows how large such a difference can be.

::: check chk:gop-history
1. A history has 500 commits between a good one and a bad one, counting the bad one. How many runs does `git bisect` need?
2. A test fails on one run in ten on the same commit. What goes wrong when `git bisect run` uses it?
3. Name the four things to record so that a run can be repeated.
:::
