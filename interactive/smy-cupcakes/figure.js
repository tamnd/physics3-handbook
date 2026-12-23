/* F1, chapter 6, fig:smy-lab-loglog. The lab of the falling paper cases (lab:smy-paper-cases) with its simulated
   readings, as figs/F1/f1-06-lab-loglog.py: the mean speed over the last metre of a fall of 2.0 m, 1.00 m over the
   mean of five times, against the number n of cases in the stack, on log-log axes, n from 0.8 to 12 and v from 0.8
   to 4 m/s, with bars of one standard uncertainty, the line of the fit by least squares to the logarithms (slope
   0.484) and the dashed line of slope 1/2 through the point of one case (figs/F1/_f1_06.py). The reader adds cases
   to the stack, n from 1 to 12. On the left the stack passes the strip at 1.00 m on the wall, with an arrow of its
   speed there, 12 px for 1 m/s, and a mark at the length of v_t. On the graph a grey curve gives the mean speed over
   the last metre by eq:smy-cases-speed, with v_t = 1.05 sqrt(n) m/s, the law from which the readings are simulated,
   and a ring moves along it. The model gives v_t, the mean speed over the last metre, 1.00 m over the time from
   y = 1 m to y = 2 m of the fall with quadratic drag, (v_t/g) arcosh(exp(g y/v_t^2)), that speed over v_t, the
   speed at the strip over v_t, sqrt(1 - exp(-2 g y/v_t^2)) at y = 1 m, and the length v_t^2/(2g), with
   g = 9.80665 m/s^2. At the start value, 1 case, the graph is the still picture with the ring near the first dot. */
phbFigure("smy-cupcakes", (function () {
  var W = 340, H = 236, PX0 = 152, PX1 = 330, PYT = 26, PYB = 198, G = 9.80665, VT1 = 1.05;
  var XA = Math.log(0.8) / Math.LN10, XB = Math.log(12) / Math.LN10, YA = Math.log(0.8) / Math.LN10, YB = Math.log(4) / Math.LN10;
  // n and five times (s) over the last metre: the simulated readings of the text
  var LAB = [[1, [0.963, 0.908, 0.933, 0.954, 0.988]], [2, [0.675, 0.646, 0.679, 0.654, 0.696]],
    [4, [0.475, 0.500, 0.475, 0.467, 0.458]], [6, [0.388, 0.396, 0.404, 0.396, 0.383]],
    [9, [0.333, 0.317, 0.333, 0.321, 0.342]]];
  // n, the speed 1/mean and its standard uncertainty sd/mean^2/sqrt(5), as lab_point of _f1_06.py
  var PTS = LAB.map(function (r) {
    var ts = r[1], k = ts.length, mean = 0, ss = 0, i;
    for (i = 0; i < k; i++) mean += ts[i] / k;
    for (i = 0; i < k; i++) ss += (ts[i] - mean) * (ts[i] - mean);
    return [r[0], 1 / mean, Math.sqrt(ss / (k - 1)) / (mean * mean) / Math.sqrt(k)];
  });

  function lg(x) { return Math.log(x) / Math.LN10; }
  var FIT = (function () {
    var xs = PTS.map(function (p) { return lg(p[0]); }), ys = PTS.map(function (p) { return lg(p[1]); });
    var n = xs.length, mx = 0, my = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < n; i++) { mx += xs[i] / n; my += ys[i] / n; }
    for (i = 0; i < n; i++) { sxx += (xs[i] - mx) * (xs[i] - mx); sxy += (xs[i] - mx) * (ys[i] - my); }
    return [sxy / sxx, my - sxy / sxx * mx];
  })();
  var V1 = PTS[0][1];
  function fitLine(n) { return Math.pow(10, FIT[1]) * Math.pow(n, FIT[0]); }
  function acosh(x) { return Math.log(x + Math.sqrt(x * x - 1)); }
  function fallTime(y, vt) { return vt / G * acosh(Math.exp(G * y / (vt * vt))); }
  function lastMetre(n) { var vt = VT1 * Math.sqrt(n); return 1 / (fallTime(2, vt) - fallTime(1, vt)); }

  function f(x) { return Number(x).toFixed(2); }
  function X(n) { return PX0 + (PX1 - PX0) * (lg(n) - XA) / (XB - XA); }
  function Y(s) { return PYB - (PYB - PYT) * (lg(s) - YA) / (YB - YA); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function circle(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vt = VT1 * Math.sqrt(v.n), s = lastMetre(v.n), frac = s / vt;
      return { n: v.n, vt: vt, v: s, frac: frac, at1: Math.sqrt(1 - Math.exp(-2 * G / (vt * vt))), len: vt * vt / (2 * G),
        slope: FIT[0], say: frac >= 0.998 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the wall, the floor and the strips at 1.00 m and 2.00 m, 82 px/m
      var FL = 206, U = 82, WX = 22, CX = 92;
      out.push('<rect class="fill-grid" x="' + (WX - 8) + '" y="' + (FL - 2.1 * U) + '" width="8" height="' + f(2.1 * U) + '"/>');
      out.push(ln("line", WX, FL - 2.1 * U, WX, FL, ' style="stroke-width:1"'), ln("line", WX - 8, FL, 132, FL, ' style="stroke-width:1"'));
      [1, 2].forEach(function (h) {
        out.push('<rect class="fill-a" x="' + WX + '" y="' + f(FL - h * U - 1.5) + '" width="9" height="3"/>');
        out.push(tx("num", WX + 12, FL - h * U + 3.5, t.num(h, 2) + " m", "start"));
      });
      // the stack of n nested cases, its bottom at the strip at 1.00 m: one case, and a rim more for each case on it
      var yb = FL - U, top = 9 + 1.3 * (v.n - 1);
      out.push('<polygon class="soft" points="' + f(CX - 8) + "," + f(yb) + " " + f(CX + 8) + "," + f(yb) + " " +
        f(CX + 13) + "," + f(yb - 9) + " " + f(CX - 13) + "," + f(yb - 9) + '"/>');
      for (var i = 1; i < v.n; i++) out.push(ln("muted", CX - 13, yb - 9 - 1.3 * i, CX + 13, yb - 9 - 1.3 * i));
      out.push(tx("lab", CX, yb - top - 6, it("n") + " = " + t.num(v.n, 0)));
      // the speed at the strip and the mark of v_t
      var va = m.at1 * m.vt, ax = CX + 18, a2 = yb + 12 * va, h = Math.min(5, 12 * va);
      out.push(ln("force", ax, yb, ax, a2 - h), '<polygon class="force head" points="' + f(ax) + "," + f(a2) + " " +
        f(ax - 2.6) + "," + f(a2 - h) + " " + f(ax + 2.6) + "," + f(a2 - h) + '"/>');
      out.push(ln("muted", ax - 5, yb + 12 * m.vt, ax + 5, yb + 12 * m.vt));
      out.push(tx("lab", ax - 5, yb + 6 * va + 4, it("v"), "end"), tx("lab", ax + 7, yb + 12 * m.vt + 4, it("v") + sub("t"), "start"));
      // the graph, as the still
      [1, 2, 4, 6, 9].forEach(function (n) {
        out.push(ln("grid", X(n), PYT, X(n), PYB), tx("num", X(n), PYB + 14, t.num(n, 0)));
      });
      [1, 2, 3].forEach(function (s) {
        out.push(ln("grid", PX0, Y(s), PX1, Y(s)), tx("num", PX0 - 4, Y(s) + 3.5, t.num(s, 0), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 9, it("v") + " (m/s)", "start"));
      out.push(tx("lab", PX1, PYB + 30, it("n"), "end"));
      out.push(ln("ref", X(0.9), Y(V1 * Math.sqrt(0.9)), X(11), Y(V1 * Math.sqrt(11))));
      out.push(ln("path", X(0.9), Y(fitLine(0.9)), X(11), Y(fitLine(11)), ' style="stroke-width:1.2"'));
      var curve = [];
      for (var k = 0; k <= 60; k++) {
        var n = 0.9 * Math.pow(12 / 0.9, k / 60);
        curve.push(f(X(n)) + "," + f(Y(lastMetre(n))));
      }
      out.push('<polyline class="muted" points="' + curve.join(" ") + '"/>');
      PTS.forEach(function (p) {
        out.push(ln("line", X(p[0]), Y(p[1] - p[2]), X(p[0]), Y(p[1] + p[2]), ' style="stroke-width:1"'));
        out.push(circle("dot", X(p[0]), Y(p[1]), 2.4));
      });
      out.push(tx("lab a", X(2) + 6, Y(fitLine(2)) + 14, en ? "fit" : "đường khớp", "start"));
      out.push(tx("lab", X(5) - 6, Y(V1 * Math.sqrt(5)) - 8, en ? "slope 1/2" : "độ dốc 1/2", "end"));
      out.push(tx("lab", PX1 - 2, PYB - 6, en ? "simulated readings" : "số đọc mô phỏng", "end"));
      // the stack of the reader on the curve of the law
      out.push('<circle class="path" cx="' + f(X(v.n)) + '" cy="' + f(Y(m.v)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
