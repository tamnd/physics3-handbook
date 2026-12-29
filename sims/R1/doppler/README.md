# doppler

The Doppler factor and the aberration of light from a source at any speed and any angle. It is the simulation `doppler` of R1, Chapter 10 (docs/plan/volumes/R1.md), and it gives the numbers of Sections 10.1 to 10.5.

A receiver is at rest in the frame S, and a source moves at beta c along its +x axis. The source is at rest in the frame S' and gives light of the frequency f0 there. A ray makes the angle theta with the +x axis in S, and theta' in S'. The program computes the factor f/f0 = 1/(gamma (1 - beta cos theta)) from the angle in S, or gamma (1 + beta cos theta') from the angle in S', and turns each angle into the other by the formulas of aberration. It also gives the angle with no shift, the cone of the headlight effect, which holds the photons that the source sends forward in its own frame (half of the number it sends, if it sends evenly in all directions), the mean wavelength of the forward and backward lines of Ives and Stilwell, and the apparent speed across the sky of a blob in a jet, beta sin theta/(1 - beta cos theta), with theta the angle to the line of sight.

## Run

```sh
cd sims
go run ./R1/doppler -out R1/doppler/out
go run ./R1/doppler -beta 0.338 -theta 0
go run ./R1/doppler -beta 0.8 -theta 90 -frame source
```

Flags: `-beta` (the speed over c, 0.6), `-theta` (the angle in degrees, 90), `-frame` (the frame of the angle, `receiver` or `source`) and `-out` (the output folder).

## Output

- `angles.csv`: for each whole degree from 0 to 180 in S, the angle in S', the factor, its series to second order 1 + beta cos theta + beta^2 (cos^2 theta - 1/2), and the apparent speed of a jet at that angle.
- `speeds.csv`: for beta from 0 to 0.99, gamma, the factors forward, backward and at right angles in S, the angle with no shift, the half-angle of the headlight cone, and the largest apparent speed gamma beta.
- `summary.json`: all the numbers at the chosen speed and angle.

At 0.6c the factor is 2 forward, 1/2 backward and 0.8 at right angles in S; a ray at right angles in S left at 126.9 degrees in S'. The angle with no shift is 70.5 degrees, and the headlight cone has the half-angle 53.1 degrees. The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- At 90 degrees in the frame of the receiver the factor is 1/gamma to 1e-12, and at 90 degrees in the frame of the source it is gamma.
- The forward and backward factors multiply to 1 to 1e-12, and each is sqrt((1 + beta)/(1 - beta)) or its inverse. The mean of the two wavelengths is gamma lambda0.
- A boost of the four-momentum of the photon gives the same factor and the same angle in S' as the formulas, and the photon keeps zero mass. The factor seen from the source agrees with the one seen from the receiver, and the angle goes there and back.
- A ray sent at right angles in S' travels at cos theta = beta in S, where the factor is gamma.
- At 0.6c the angle with no shift is 70.53 degrees, and the factor there is 1 at every speed.
- The series to second order misses by less than 2 beta^3, and its error falls as beta^3.
- The largest apparent speed is gamma beta at cos theta = beta: 0.98 at 45.6 degrees for 0.7c, 3.04 at 18.2 degrees for 0.95c and 7.02 at 8.1 degrees for 0.99c. The command writes the files and refuses flags out of range.
