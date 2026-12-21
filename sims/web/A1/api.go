// Command A1 is the WebAssembly bundle of the simulations of A1 for the moving figures of the site
// (docs/plan/52-webassembly.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.phbSim and then calls globalThis.phbSimReady("A1"), if the page has defined it:
//
//	phbSim.skychart.jd(year, month, day, hour, minute, tz)   the Julian date (UT) of a time of a clock tz hours ahead of UTC
//	phbSim.skychart.lst(jd, lon)                             the local sidereal time in degrees
//	phbSim.skychart.sky(jd, lat, lon)                        the places of the Sun, the Moon, five planets and 60 stars
//	phbSim.skychart.stars()                                  the number HR and the V magnitude of each of the 60 stars
//	phbSim.skychart.sun(year, month, day, lat, lon, tz)      the sunrise, the noon and the sunset of a date
//
// Angles are in degrees, latitudes north and longitudes east positive. sky gives a Float64Array of 4 numbers for each
// body, the altitude, the azimuth (from north through east), the right ascension and the declination of the date
// (topocentric for the Moon), in the order of Bodies: the Sun, the Moon, Mercury, Venus, Mars, Jupiter, Saturn, then
// the stars in the order of model.Stars. stars gives 2 numbers for each star in that order. sun gives 7 numbers: the
// sunrise, the noon and the sunset in hours of the clock after the midnight of the date, the azimuths of the sunrise
// and the sunset, the altitude of the Sun at noon and the equation of time at noon in minutes; the sunrise, the
// sunset and their azimuths are -1 on a day when the Sun does not rise or does not set. A call with bad arguments
// gives null. The functions run the model of sims/A1/skychart/model, the code that its tests check, and
// web_test.go checks the bundle in Node against the same model run natively.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"
	"math"
	"time"

	"github.com/tamnd/physics3-handbook/sims/A1/skychart/model"
)

var errArgs = errors.New("bad arguments")

// Bodies is the number of bodies of sky: the Sun, the Moon, five planets and the stars.
var Bodies = 7 + len(model.Stars)

// finite is true when each of x is a finite number.
func finite(x ...float64) bool {
	for _, v := range x {
		if math.IsNaN(v) || math.IsInf(v, 0) {
			return false
		}
	}
	return true
}

// place is true for a latitude and a longitude on the Earth.
func place(lat, lon float64) bool {
	return finite(lat, lon) && lat >= -90 && lat <= 90 && lon >= -180 && lon <= 360
}

// jdOK is true for a Julian date from 1800 to 2200, the span of the mean elements of the planets.
func jdOK(jd float64) bool { return finite(jd) && jd >= 2378496.5 && jd <= 2524593.5 }

// date is the local midnight of a date, or an error for a date that does not exist or a clock beyond 14 h of UTC.
func date(year, month, day, tz float64) (time.Time, error) {
	if !finite(year, month, day, tz) || year != math.Trunc(year) || month != math.Trunc(month) || day != math.Trunc(day) ||
		year < 1800 || year > 2199 || month < 1 || month > 12 || day < 1 || day > 31 || math.Abs(tz) > 14 {
		return time.Time{}, errArgs
	}
	loc := time.FixedZone("", int(tz*3600)) // as model.SunEvents makes it
	t := time.Date(int(year), time.Month(month), int(day), 0, 0, 0, 0, loc)
	if t.Day() != int(day) {
		return time.Time{}, errArgs
	}
	return t, nil
}

func skyJD(year, month, day, hour, minute, tz float64) (float64, error) {
	t, err := date(year, month, day, tz)
	if err != nil || !finite(hour, minute) || hour < 0 || hour > 48 || minute < 0 || minute >= 60 {
		return 0, errArgs
	}
	return model.JD(t.Add(time.Duration((hour*60 + minute) * float64(time.Minute)))), nil
}

func skyLST(jd, lon float64) (float64, error) {
	if !jdOK(jd) || !place(0, lon) {
		return 0, errArgs
	}
	return model.LST(jd, lon), nil
}

func skySky(jd, lat, lon float64) ([]float64, error) {
	if !jdOK(jd) || !place(lat, lon) {
		return nil, errArgs
	}
	bs := model.Sky(model.Time(jd), lat, lon)
	out := make([]float64, 0, 4*len(bs))
	for _, b := range bs {
		out = append(out, b.Alt, b.Az, b.RA, b.Dec)
	}
	return out, nil
}

func skyStars() []float64 {
	out := make([]float64, 0, 2*len(model.Stars))
	for _, s := range model.Stars {
		out = append(out, float64(s.HR), s.V)
	}
	return out
}

func skySun(year, month, day, lat, lon, tz float64) ([]float64, error) {
	t, err := date(year, month, day, tz)
	if err != nil || !place(lat, lon) || math.Abs(lat) > 89.9 {
		return nil, errArgs
	}
	rise, noon, set := model.SunEvents(t.Year(), t.Month(), t.Day(), lat, lon, tz)
	hours := func(e model.Event) float64 { return float64(e.T.Sub(t)) / float64(time.Hour) }
	out := []float64{-1, hours(noon), -1, -1, -1, 0, model.EquationOfTime(noon.T)}
	if rise.OK && set.OK {
		out[0], out[2], out[3], out[4] = hours(rise), hours(set), rise.Az, set.Az
	}
	out[5], _ = model.SunAltAz(noon.T, lat, lon)
	return out, nil
}
