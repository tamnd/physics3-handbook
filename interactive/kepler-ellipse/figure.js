/* M1, chapter 12, fig:kepler-ellipse. A planet on the ellipse of semi-major axis a = 1 and eccentricity e, with the
   attracting body at the focus F and the periapsis to the right, in the units G M = 1 (the period is 2 pi), as
   position() and sector() of figs/M1/_m1_12.py. The reader sets e and the time t as a fraction of the period.
   Kepler's equation E - e sin E = 2 pi t gives the place; the speed is sqrt(2/r - 1) from vis-viva. The sector in
   colour is the area swept in the last tenth of the period, summed from 200 thin triangles: it is 0.1 pi a b at every
   t. The three sectors A1, A2 and A3 of the still picture (around t = 0, 0.25 and 0.5) are drawn in grey, and the dots
   mark each twentieth of the period. At the start values (e = 0.6, t = 0.05) the sector in colour is A1. */
phbFigure("kepler-ellipse", (function () {
  var W = 340, H = 212, S = 95, CX = 160, FY = 106;   // 95 px for a; the centre of the ellipse at (CX, FY)
  var STILL = [[-0.05, 0.05, "1"], [0.2, 0.3, "2"], [0.45, 0.55, "3"]];

  function anomaly(M, e) {
    M = M - 2 * Math.PI * Math.floor(M / (2 * Math.PI));   // in [0, 2 pi): the place repeats each period
    var E = e < 0.8 ? M : Math.PI;
    for (var i = 0; i < 60; i++) {
      var d = (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
      E -= d;
      if (Math.abs(d) < 1e-15) { break; }
    }
    return E;
  }
  function place(e, frac) {
    var E = anomaly(2 * Math.PI * frac, e);
    return [Math.cos(E) - e, Math.sqrt(1 - e * e) * Math.sin(E)];
  }
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function sector(e, f0, f1, fx, cls) {
    var pts = [f(fx) + "," + f(FY)];
    for (var i = 0; i <= 120; i++) {
      var q = place(e, f0 + (f1 - f0) * i / 120);
      pts.push(f(fx + S * q[0]) + "," + f(FY - S * q[1]));
    }
    return '<polygon class="' + cls + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = place(v.e, v.t), r = Math.hypot(q[0], q[1]), area = 0, p0 = place(v.e, v.t - 0.1);
      for (var i = 1; i <= 200; i++) {
        var p1 = place(v.e, v.t - 0.1 + 0.1 * i / 200);
        area += (p0[0] * p1[1] - p0[1] * p1[0]) / 2;
        p0 = p1;
      }
      var b = Math.sqrt(1 - v.e * v.e);
      return { r: r, v: Math.sqrt(2 / r - 1), share: area / (Math.PI * b), x: q[0], y: q[1],
        say: v.e < 0.005 ? "circle" : r < 1 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], FX = CX + S * v.e;
      var b = Math.sqrt(1 - v.e * v.e), i;
      STILL.forEach(function (s) { out.push(sector(v.e, s[0], s[1], FX, "fill-grid")); });
      out.push(sector(v.e, v.t - 0.1, v.t, FX, "soft"));
      out.push('<ellipse class="path" cx="' + CX + '" cy="' + FY + '" rx="' + S + '" ry="' + f(S * b) + '"/>');
      for (i = 0; i < 20; i++) {
        var d = place(v.e, i / 20);
        out.push('<circle class="dot" cx="' + f(FX + S * d[0]) + '" cy="' + f(FY - S * d[1]) + '" r="1.6"/>');
      }
      STILL.forEach(function (s, k) {
        var c = place(v.e, (s[0] + s[1]) / 2), g = k === 0 ? 0.55 : 0.6, lab = '<tspan class="it">A</tspan>' + sub(s[2]);
        // A1 is too thin to hold its name for a long ellipse: the name goes just outside the periapsis
        if (k === 0 && v.e > 0.7) { out.push(tx("lab", FX + S * (1 - v.e) + 9, FY + 4, lab, "start")); return; }
        out.push(tx("lab", FX + S * g * c[0], FY - S * g * c[1] + 4, lab));
      });
      out.push('<circle class="dot" cx="' + f(FX) + '" cy="' + FY + '" r="3.2"/>');
      out.push(tx("lab", FX - 5, FY + 14, "F", "end"));
      out.push('<circle class="planet" cx="' + f(FX + S * m.x) + '" cy="' + f(FY - S * m.y) + '" r="5"/>');
      return out.join("");
    },
  };
})());
