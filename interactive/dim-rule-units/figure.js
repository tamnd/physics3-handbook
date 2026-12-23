/* F1, chapter 3, fig:dim-lab-rule. The stopping distances of the Highway Code (data/S14/highway-code-stopping)
   against the speed, with the curve of the rule d = v + v^2/20 (d in feet, v in mph) and its first term, dashed, as
   figs/F1/f1-03-lab-rule.py. The reader picks the units of the axes: feet and mph, metres and m/s, or metres and
   km/h, and whether the rule keeps its two constants with their units (ex:dim-rule-constants: 1 ft/mph = 0.682 s
   and 0.05 ft/mph^2 = 0.07626 s^2/m) or keeps only the bare numbers 1 and 1/20 (sec The answer to the prediction).
   In feet the dots are the column in feet and in metres the column in metres. The readouts give the two constants
   in the units of the axes and the largest gap between the rule and the six rows. At the start values, feet and
   mph, the graph is the still picture. */
phbFigure("dim-rule-units", (function () {
  var W = 340, H = 252, PX0 = 56, PX1 = 320, PYT = 26, PYB = 196;
  var FT = 0.3048, MPH = 1609.344 / 3600, KMH = 1 / 3.6;
  // (speed mph, stopping distance m, stopping distance ft): the six rows of highway-code-stopping
  var ROWS = [[20, 12, 40], [30, 23, 75], [40, 36, 118], [50, 53, 175], [60, 73, 240], [70, 96, 315]];
  // the units of the axes: the speed unit in m/s, the distance unit in m, the end of the speed axis and its step
  // and the end of the distance axis and its step; a rule that leaves the top of the axes stops there
  var U = [{ v: MPH, d: FT, vu: "mph", du: "ft", vmax: 80, vstep: 20, dmax: 350, dstep: 100 },
    { v: 1, d: 1, vu: "m/s", du: "m", vmax: 40, vstep: 10, dmax: 120, dstep: 20 },
    { v: KMH, d: 1, vu: "km/h", du: "m", vmax: 140, vstep: 20, dmax: 120, dstep: 20 }];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '"' + (extra || "") + ' points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  // the constants of d = c1 v + c2 v^2 in the units of the axes: from ft/mph, or the bare numbers
  function consts(v) {
    var u = U[v.u];
    if (v.bare === 1) return [1, 0.05];
    return [FT / MPH * u.v / u.d, 0.05 * FT / (MPH * MPH) * u.v * u.v / u.d];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = U[v.u], c = consts(v), gap = 0;
      ROWS.forEach(function (r) {
        var s = r[0] * MPH / u.v, d = c[0] * s + c[1] * s * s, table = v.u === 0 ? r[2] : r[1];
        gap = Math.max(gap, Math.abs(d - table));
      });
      return { c1: c[0], c2: c[1], gap: gap,
        say: v.u === 0 ? "right-ft" : v.bare === 1 ? "wrong-m" : "right-m" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", u = U[v.u], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var dmax = u.dmax, dstep = u.dstep, k, i;
      function X(s) { return PX0 + (PX1 - PX0) * s / u.vmax; }
      function Y(d) { return PYB - (PYB - PYT) * d / dmax; }
      for (k = 0; k <= u.vmax + 1e-9; k += u.vstep) out.push(ln("axis", X(k), PYB, X(k), PYB + 4), tx("num", X(k), PYB + 15, String(k)));
      for (i = 0; i * dstep <= dmax + 1e-9; i++) {
        out.push(ln("grid", PX0, Y(i * dstep), PX1, Y(i * dstep)), tx("num", PX0 - 4, Y(i * dstep) + 3.5, t.num(i * dstep, 0), "end"));
      }
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 - 4, PYT - 10, it("d") + " (" + u.du + ")", "start"));
      out.push(tx("lab", PX1, PYB + 32, it("v") + " (" + u.vu + ")", "end"));
      // the first term, dashed, and the rule
      var send = Math.min(u.vmax, dmax / m.c1);
      out.push(ln("ref", X(0), Y(0), X(send), Y(m.c1 * send)));
      var pts = [];
      for (i = 0; i <= 120; i++) {
        var s = u.vmax * i / 120, d = m.c1 * s + m.c2 * s * s;
        if (d > dmax) break;
        pts.push([X(s), Y(d)]);
      }
      out.push(poly("path", pts, ' style="stroke-width:1.5"'));
      // the six rows of the table
      ROWS.forEach(function (r) {
        var s = r[0] * MPH / u.v;
        out.push('<circle class="dot" cx="' + f(X(s)) + '" cy="' + f(Y(v.u === 0 ? r[2] : r[1])) + '" r="2.6"/>');
      });
      // the names: the rule beside its curve, the first term under its end
      var last = pts[pts.length - 1];
      out.push(tx("lab a", last[0] - 6, Math.max(last[1], PYT + 8) + 4, en ? "rule" : "quy tắc", "end"));
      out.push(tx("lab", X(send) - 2, Y(m.c1 * send) + 14, en ? "first term" : "số hạng đầu", "end"));
      return out.join("");
    },
  };
})());
