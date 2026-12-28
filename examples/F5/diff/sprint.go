package diff

import (
	"encoding/csv"
	"errors"
	"os"
	"strconv"
)

// region splits

// Splits reads the file splits_10m.csv of the data set berlin-2009-100m and
// returns, for the named athlete, the marks x = 0, 10, ..., 100 m and the
// times t in s from the gun at which he passed them. The time at 0 m is his
// reaction time, when he left the blocks.
func Splits(path, athlete string) (x, t []float64, err error) {
	file, err := os.Open(path)
	if err != nil {
		return nil, nil, err
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	for _, row := range rows[1:] {
		if row[0] != athlete {
			continue
		}
		for k, s := range row[1:] {
			v, err := strconv.ParseFloat(s, 64)
			if err != nil {
				return nil, nil, err
			}
			x = append(x, 10*float64(k))
			t = append(t, v)
		}
		return x, t, nil
	}
	return nil, nil, errors.New("diff: no athlete " + athlete)
}

// endregion
