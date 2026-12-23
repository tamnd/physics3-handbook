/* T1, chapter 12, fig:phs-height. The boiling point of water at the height z, at the pressure of the standard
   atmosphere (sec:phs-clapeyron). The pressure is that of the lowest layer, with the geopotential height
   H = r z/(r + z), p = 101325 (1 - 0.0065 H/288.15)^(g M/(R 0.0065)) [@ussa1976]. The boiling point "data" inverts the
   vapour-pressure equation of Wagner and Pruss [@wagner2002] by halving; it agrees with the NIST rows of the still
   picture figs/T1/t1-12-height.py to 0.01 K. The two integrated forms start at the normal boiling point T0 of the
   same equation: eq:bol-cc-boiling with L0 = 2256.4 kJ/kg, and eq:phs-cc-linear with lam = -2.65 kJ/(kg K). At the
   start value, 8849 m, the data give 70.22 °C, as in ex:phs-everest. */
phbFigure("phs-mountain", (function () {
  var R = 8.314462618, M = 0.018015268, TC = 647.096, PC = 22.064e6, L0 = 2256.4e3, LAM = -2650;
  var A = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502], E = [1, 1.5, 3, 3.5, 4, 7.5];
  var PLACES = [[10, "Hanoi", "Hà Nội"], [1500, "Đà Lạt", "Đà Lạt"], [3143, "Fansipan", "Fansipan"],
    [3640, "La Paz", "La Paz"], [8849, "Everest", "Everest"]];
  var W = 380, H = 240, X0 = 52, X1 = 356, Y0 = 206, Y1 = 26, TLO = 65, THI = 101;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub">' + s + "</tspan>"; }
  function ps(t) {
    var th = 1 - t / TC, s = 0;
    for (var k = 0; k < 6; k++) s += A[k] * Math.pow(th, E[k]);
    return PC * Math.exp(TC / t * s);
  }
  function invert(g, p) {
    var lo = 250, hi = 650;
    for (var k = 0; k < 60; k++) {
      var m = (lo + hi) / 2;
      if (g(m) < p) lo = m; else hi = m;
    }
    return (lo + hi) / 2;
  }
  var T0 = invert(ps, 101325);
  function plin(t) {
    return 101325 * Math.exp(M / R * ((L0 - LAM * T0) * (1 / T0 - 1 / t) + LAM * Math.log(t / T0)));
  }
  function pressure(z) {
    var h = 6356766 * z / (6356766 + z);
    return 101325 * Math.pow(1 - 0.0065 * h / 288.15, 9.80665 * 0.0289644 / (8.3144598 * 0.0065));
  }
  function boil(z) { return invert(ps, pressure(z)) - 273.15; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pressure(v.z);
      return {
        z: v.z,
        p: p / 1000,
        tb: invert(ps, p) - 273.15,
        tconst: 1 / (1 / T0 - R / (L0 * M) * Math.log(p / 101325)) - 273.15,
        tlin: invert(plin, p) - 273.15,
        say: "boil",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(z) { return X0 + (X1 - X0) * z / 9000; }
      function sy(c) { return Y0 - (Y0 - Y1) * (c - TLO) / (THI - TLO); }
      [70, 80, 90, 100].forEach(function (c) {
        out.push(ln("grid", X0, sy(c), X1, sy(c)), tx("num", X0 - 6, sy(c) + 3.5, t.num(c, 0), "end"));
      });
      [0, 3000, 6000, 9000].forEach(function (z) {
        out.push(ln("grid", sx(z), Y0, sx(z), Y1), tx("num", sx(z), Y0 + 15, t.num(z / 1000, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 6, Y1 - 12, it("T") + sub("b") + " (°C)", "start"));
      out.push(tx("lab", X1 + 6, Y0 + 28, it("z") + " (km)", "end"));
      var d = "";
      for (var z = 0; z <= 9000; z += 100) d += (z ? "L" : "M") + f(sx(z)) + " " + f(sy(boil(z)));
      out.push('<path class="line" d="' + d + '"/>');
      PLACES.forEach(function (q, k) {
        var c = boil(q[0]);
        out.push('<circle class="dot" cx="' + f(sx(q[0])) + '" cy="' + f(sy(c)) + '" r="2.6"/>');
        out.push(tx("lab", sx(q[0]) + (k === 4 ? -6 : 6), sy(c) + (k === 3 ? 13 : -5), vi ? q[2] : q[1],
          k === 4 ? "end" : "start"));
      });
      out.push(ln("ref", sx(v.z), Y0, sx(v.z), sy(m.tb)));
      out.push('<circle class="dot-a" cx="' + f(sx(v.z)) + '" cy="' + f(sy(m.tb)) + '" r="4"/>');
      return out.join("");
    },
  };
})());
