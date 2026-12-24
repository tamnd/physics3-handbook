/* T1, chapter 13, fig:rgs-lab-fit. Van der Waals isotherms of carbon dioxide on the readings of Andrews.
   DATA holds, for three of his tables of 1869, the molar volume in cm^3/mol (l times 22263/17000), the pressure in
   bar (his air ratio times 1.01325) and the temperature in °C, from data/T1/andrews-1869. The level line below the
   critical temperature is the Maxwell construction, found in reduced units by halving. */
phbFigure("rgs-andrews", (function () {
  var R = 8.314462618;
  var W = 380, H = 270, X0 = 44, X1 = 344, Y0 = 232, Y1 = 34, VMIN = 40, VMAX = 320, PMIN = 40, PMAX = 130;
  var DATA = {
    hot: [[303.2, 63.43, 47.95], [263.8, 69.37, 48.05], [222.6, 76.58, 48.12], [178.8, 85.47, 48.25],
      [132.0, 96.45, 48.13], [88.0, 110.85, 48.25]],
    warm: [[304.5, 57.55, 35.49], [283.1, 60.13, 35.54], [261.3, 62.97, 35.52], [237.6, 66.09, 35.51],
      [212.7, 69.57, 35.47], [186.4, 73.41, 35.48], [156.2, 77.59, 35.55], [110.5, 82.36, 35.55],
      [71.5, 87.75, 35.48], [67.4, 90.71, 35.50], [65.0, 93.87, 35.61], [61.3, 100.89, 35.55],
      [58.5, 109.03, 35.53]],
    cool: [[306.6, 48.13, 13.18], [290.3, 49.41, 13.18], [288.5, 49.54, 13.09], [220.3, 49.65, 13.09],
      [164.4, 49.73, 13.09], [121.4, 49.80, 13.09], [86.8, 49.93, 13.09], [68.1, 50.11, 13.09],
      [60.6, 50.29, 13.09], [50.4, 50.81, 13.09], [49.5, 51.05, 13.09], [48.6, 55.28, 13.09], [46.6, 76.61, 13.09],
      [45.7, 91.63, 13.09]],
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }

  // the reduced equation, and the line of equal areas at the reduced temperature t < 1
  function red(t, v) { return 8 * t / (3 * v - 1) - 3 / (v * v); }
  function halve(g, lo, hi) {
    var up = g(hi) > 0;
    for (var k = 0; k < 60; k++) {
      var m = (lo + hi) / 2;
      if ((g(m) > 0) === up) hi = m; else lo = m;
    }
    return (lo + hi) / 2;
  }
  function level(t) {
    function slope(v) { return -24 * t / ((3 * v - 1) * (3 * v - 1)) + 6 / (v * v * v); }
    var v1 = halve(slope, 0.34, 1), v2 = halve(slope, 1, 40), e;
    function ends(p) {
      return [halve(function (v) { return red(t, v) - p; }, 0.334, v1),
        halve(function (v) { return red(t, v) - p; }, v2, 9 * t / p + 9)];
    }
    function area(p) {
      var q = ends(p);
      return 8 * t / 3 * Math.log((3 * q[1] - 1) / (3 * q[0] - 1)) + 3 / q[1] - 3 / q[0] - p * (q[1] - q[0]);
    }
    var ps = halve(area, Math.max(red(t, v1), 1e-6) * 1.000001, red(t, v2) * 0.999999);
    e = ends(ps);
    return [ps, e[0], e[1]];
  }
  function pr(v, c, x) {
    return (R * (c + 273.15) / ((x - v.b) * 1e-6) - v.a / (x * x * 1e-12)) / 1e5;
  }
  function miss(v, set, from, sign) {
    var s = 0, n = 0;
    set.forEach(function (q) {
      if (q[0] < from) return;
      var d = pr(v, q[2], q[0]) - q[1];
      s += sign ? d : Math.abs(d);
      n += 1;
    });
    return s / n;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tk = 8 * v.a / (27 * R * v.b * 1e-6), m = miss(v, DATA.hot, 0), d = miss(v, DATA.hot, 0, true);
      return { tc: tk - 273.15, pc: v.a / (27 * v.b * v.b * 1e-12) / 1e5, miss: m, cold: miss(v, DATA.warm, 100),
        t: Math.round(tk - 273.15), say: m < 1.7 ? "best" : m < 3 ? "near" : d > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(x) { return X0 + (X1 - X0) * (x - VMIN) / (VMAX - VMIN); }
      function sy(p) { return Y0 - (Y0 - Y1) * (p - PMIN) / (PMAX - PMIN); }
      [40, 60, 80, 100, 120].forEach(function (p) {
        out.push(ln("grid", X0, sy(p), X1, sy(p)), tx("num", X0 - 5, sy(p) + 3.5, t.num(p, 0), "end"));
      });
      [100, 200, 300].forEach(function (x) {
        out.push(ln("tick", sx(x), Y0, sx(x), Y0 + 4), tx("num", sx(x), Y0 + 15, t.num(x, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 - 18, 12, vi ? "áp suất (bar)" : "pressure (bar)", "start"));
      out.push(tx("lab", X1 + 6, Y0 + 30, vi ? "thể tích mol (cm³/mol)" : "molar volume (cm³/mol)", "end"));
      [["hot", 48.1, "path", "dot-a"], ["warm", 35.5, "alt", "body"], ["cool", 13.1, "line", "dot"]].forEach(
        function (s) {
          var tr = (s[1] + 273.15) / (m.tc + 273.15), q = tr < 0.999 ? level(tr) : null, d = "", pen = false;
          for (var x = Math.max(VMIN, Math.ceil(v.b) + 1); x <= VMAX; x += 1) {
            var p = q && x > 3 * v.b * q[1] && x < 3 * v.b * q[2] ? q[0] * m.pc : pr(v, s[1], x);
            if (p > PMAX || p < PMIN) { pen = false; continue; }
            d += (pen ? "L" : "M") + f(sx(x)) + " " + f(sy(p));
            pen = true;
          }
          if (d) out.push('<path class="' + s[2] + '" d="' + d + '"/>');
          DATA[s[0]].forEach(function (z) {
            if (z[0] > VMAX || z[1] > PMAX) return;
            out.push('<circle class="' + s[3] + '" cx="' + f(sx(z[0])) + '" cy="' + f(sy(z[1])) + '" r="2.8"/>');
          });
        });
      out.push(tx("lab a", sx(205), sy(86), t.num(48.1, 1) + " °C", "start"));
      out.push(tx("lab", sx(122), sy(70), t.num(35.5, 1), "start"));
      out.push(tx("lab", sx(240), sy(45), t.num(13.1, 1), "start"));
      return out.join("");
    },
  };
})());
