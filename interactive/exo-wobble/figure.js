/* A1, chapter 13, fig:exo-velocity-curve, moving: the radial velocity of a star of one solar mass with one planet
   on a circular orbit. The reader sets the mass m of the planet (log10 of m in Jupiter masses, from the Earth,
   10^-2.5 M_J, to 10 M_J), the period P (log10 of P in days, from 1 day to 10 000 days) and the inclination i.
   The semi-amplitude is eq:exo-k, K = (2 pi G / P)^(1/3) m sin i / (M + m)^(2/3), and the radius of the orbit is
   Kepler's third law, a^3 = G (M + m) P^2 / (4 pi^2). The constants are those of the text: G = 6.674e-11 N m^2/kg^2,
   M_sun = 1.989e30 kg, M_J = 1.898e27 kg, 1 au = 1.496e11 m, 1 d = 86400 s. Jupiter (m = 1 M_J, P = 4332.6 d,
   i = 90 degrees) gives K = 12.5 m/s, as in ex:exo-sun-k; the Earth gives 0.089 m/s.
   The picture: the curve v = K sin(2 pi t / P) over two periods, on a vertical scale that grows with K, with the
   dashed lines at +-1 m/s (near the best precision of HARPS) and +-0.1 m/s (the aim of ESPRESSO) when they fit. */
phbFigure("exo-wobble", (function () {
  var W = 640, H = 300;
  var G = 6.674e-11, MSUN = 1.989e30, MJ = 1.898e27, AU = 1.496e11, DAY = 86400;
  var X0 = 90, X1 = 500, Y0 = 40, Y1 = 250, YM = (Y0 + Y1) / 2;
  var SCALES = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000];

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" width="' + f2(w) + '" height="' + f2(h) + '"/>';
  }
  function sig(x, vi) {                                   // three significant figures, with the comma in Vietnamese
    var s = String(Number(x.toPrecision(3)));
    if (Math.abs(x) >= 1e5 || (Math.abs(x) < 1e-3 && x !== 0)) s = x.toExponential(2);
    return vi ? s.replace(".", ",") : s;
  }
  function band(K) { return K >= 10 ? "big" : K >= 1 ? "mid" : K >= 0.1 ? "small" : "lost"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = MJ * Math.pow(10, v.lm), P = DAY * Math.pow(10, v.lP), si = Math.sin(v.i * Math.PI / 180);
      var M = MSUN + m;
      var K = Math.cbrt(2 * Math.PI * G / P) * m * si / Math.pow(M, 2 / 3);
      var a = Math.cbrt(G * M * P * P / (4 * Math.PI * Math.PI)) / AU;
      return {
        K: K, a: a, msini: m * si / MJ, P_d: P / DAY,
        K_en: sig(K, false) + " m/s", K_vi: sig(K, true) + " m/s",
        say: band(K),
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], k;
      var top = SCALES[SCALES.length - 1];
      for (k = 0; k < SCALES.length; k++) if (SCALES[k] >= 1.15 * m.K) { top = SCALES[k]; break; }
      var Y = function (u) { return YM - (u / top) * (Y1 - Y0) / 2; };
      var X = function (s) { return X0 + s / 2 * (X1 - X0); };
      // the levels of the spectrographs
      [[1, "HARPS"], [0.1, "ESPRESSO"]].forEach(function (q) {
        if (q[0] < top && q[0] >= 0.05 * top) {
          out.push(ln("ref", X0, Y(q[0]), X1, Y(q[0]), "stroke-dasharray:4 3"),
            ln("ref", X0, Y(-q[0]), X1, Y(-q[0]), "stroke-dasharray:4 3"),
            tx("num", X1 + 30, Y(q[0]) + 4, q[1] + " ±" + t.num(q[0], q[0] < 1 ? 1 : 0), "start"));
        }
      });
      // the axes
      out.push(ln("axis", X0, Y1, X0, Y0 - 10), ln("axis", X0, YM, X1 + 10, YM));
      var dg = (String(top / 2).split(".")[1] || "").length;  // the decimals of the tick numbers
      [-top, -top / 2, 0, top / 2, top].forEach(function (u) {
        out.push(ln("tick", X0 - 4, Y(u), X0, Y(u)), tx("num", X0 - 8, Y(u) + 4, t.num(u, dg), "end"));
      });
      [0.5, 1, 1.5, 2].forEach(function (s) {
        out.push(ln("tick", X(s), YM, X(s), YM + 4), tx("num", X(s) + (s % 1 ? -5 : 5), YM + 17,
          t.num(s, s % 1 ? 1 : 0) + '<tspan class="it">P</tspan>', s % 1 ? "end" : "start"));
      });
      out.push(tx("num", X0, Y0 - 16, '<tspan class="it">v</tspan><tspan class="sub" dy="3">r</tspan><tspan dy="-3"> (m/s)</tspan>', "middle"),
        tx("lab", X1 + 16, YM + 4, '<tspan class="it">t</tspan>', "start"));
      // the curve
      var d = "";
      for (k = 0; k <= 400; k++) {
        var s = 2 * k / 400;
        d += (k ? "L" : "M") + f2(X(s)) + " " + f2(Y(m.K * Math.sin(2 * Math.PI * s)));
      }
      out.push('<path class="path" d="' + d + '"/>');
      out.push(ln("tick", X(0.25), YM, X(0.25), Y(m.K)), tx("lab", X(0.25) + 6, Y(m.K) - 6,
        '<tspan class="it">K</tspan> = ' + m[vi ? "K_vi" : "K_en"], "start"));
      out.push(tx("num", X0, H - 12, (vi ? "chu kì " : "period ") + sig(m.P_d, vi) + (vi ? " ngày, " : " d, ") +
        (vi ? "quỹ đạo " : "orbit ") + sig(m.a, vi) + " au", "start"));
      return out.join("");
    },
  };
})());
