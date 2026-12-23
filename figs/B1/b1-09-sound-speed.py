"""B1, Chapter 9, fig:mus-sound-speed, Section 1 (the speed of sound). The speed of sound in air from 0 to 30 °C from
data/M2/speed-of-sound-air (extract/speed.csv) through _b1_09: dots for dry air and open circles for air at the
relative humidity 100 percent, each 2 °C. The line is the model of eq:mus-sound-speed, v = 331.45 m/s sqrt(T /
273.15 K), fitted at 0 °C. The end values 331.45, 343.36 and 349.15 m/s (dry) and 351.47 m/s (wet, 30 °C) are the
numbers of the text."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import DRY, WET, model

ALT = ("A graph of the speed of sound in metres per second, from 330 to 352, against the temperature in degrees "
       "Celsius, from 0 to 30. A straight line rises from 331.45 at 0 °C to about 349 at 30 °C, and filled dots for "
       "dry air sit on it. Open circles for humid air lie above the dots, close to them at 0 °C and about 2 m/s "
       "higher at 30 °C. The line is labelled model, the dots dry air and the circles humid air.")

TS = list(range(0, 31, 2))


@figure("b1-09-sound-speed", size=(4.4, 2.6), aspect="auto", alt=ALT)
def sound_speed(c):
    ph.plot_frame(c, 0, 32, 330, 352, x="T", xunit="°C", y="v", yunit="m/s",
                  xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[330, 335, 340, 345, 350], grid=False)
    c.curve([(t / 2, model(t / 2)) for t in range(0, 65)], color="accent", width=1.2)
    for t in TS:
        c.point((t, WET[t]), color="ink", r=1.8, hollow=True)
        c.point((t, DRY[t]), color="ink", r=1.8)
    c.text((13.0, WET[12] + 0.6), "humid air", pos="above left", halo=True)
    c.text((22.0, DRY[22] - 0.6), "dry air", pos="below right", halo=True)
    c.text((9.0, model(9.0) - 0.9), "model", pos="below right", halo=True)
