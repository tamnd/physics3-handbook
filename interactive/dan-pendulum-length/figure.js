/* F1, chapter 4, fig:dan-lab-loglog. The lab of the pendulum (lab:dan-pendulum-exponent) with its simulated
   readings, as figs/F1/f1-04-lab-loglog.py: the mean of three times of 10 swings over 10, against the length, on
   log-log axes, L from 0.15 to 2 m and T from 0.8 to 3 s, with the line of the fit by least squares to the logarithms
   (slope 0.497, figs/F1/_f1_04.py) and a dotted guide to its period T_1 = 2.012 s at 1 m. The reader sets the length
   L. On the left the pendulum hangs from the edge of a shelf, to the scale 90 px/m, drawn at the end of a swing of
   10 degrees, with the other end in grey and the arc between them dashed. On the graph a ring moves along the line of
   the fit, T = T_1 (L/1 m)^0.497. The model gives T on the line, the time of 10 swings and the law of the text,
   2 pi sqrt(L/g) with g = 9.80665 m/s^2. At the start value, 1 m, the graph is the still picture with the ring at
   T_1. */
phbFigure("dan-pendulum-length", (function () {
  var W = 340, H = 236, PX0 = 156, PX1 = 330, PYT = 26, PYB = 198, G = 9.80665;
  var XA = Math.log(0.15) / Math.LN10, XB = Math.log(2) / Math.LN10, YA = Math.log(0.8) / Math.LN10, YB = Math.log(3) / Math.LN10;
  var SX = 64, SY = 30, U = 90, AMP = 10 * Math.PI / 180;
  // L (m) and three times of 10 swings (s): the simulated readings of the text
  var LAB = [[0.2, [9.09, 9.08, 9.05]], [0.5, [14.14, 14.15, 14.21]], [0.8, [17.94, 17.92, 18.03]],
    [1.1, [21.2, 21.1, 21.05]], [1.5, [24.71, 24.69, 24.7]]];
  var PTS = LAB.map(function (r) { return [r[0], Math.round((r[1][0] + r[1][1] + r[1][2]) / 3 * 100) / 1000]; });

  function lg(x) { return Math.log(x) / Math.LN10; }
  var FIT = (function () {
    var xs = PTS.map(function (p) { return lg(p[0]); }), ys = PTS.map(function (p) { return lg(p[1]); });
    var n = xs.length, mx = 0, my = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < n; i++) { mx += xs[i] / n; my += ys[i] / n; }
    for (i = 0; i < n; i++) { sxx += (xs[i] - mx) * (xs[i] - mx); sxy += (xs[i] - mx) * (ys[i] - my); }
    return [sxy / sxx, my - sxy / sxx * mx];
  })();
  var T1 = Math.pow(10, FIT[1]);
  function line(L) { return T1 * Math.pow(L, FIT[0]); }

  function f(x) { return Number(x).toFixed(2); }
  function X(L) { return PX0 + (PX1 - PX0) * (lg(L) - XA) / (XB - XA); }
  function Y(T) { return PYB - (PYB - PYT) * (lg(T) - YA) / (YB - YA); }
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
      var T = line(v.L);
      return { T: T, t10: 10 * T, Tg: 2 * Math.PI * Math.sqrt(v.L / G), n: FIT[0], T1: T1, g: 4 * Math.PI * Math.PI / (T1 * T1),
        say: v.L < 0.2 - 1e-9 || v.L > 1.5 + 1e-9 ? "outside" : "inside" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the pendulum: the shelf, the thread and the nut at the two ends of a swing of 10 degrees
      out.push('<rect class="ground" x="' + (SX - 40) + '" y="' + (SY - 8) + '" width="80" height="8"/>');
      var r = U * v.L, bx = SX + r * Math.sin(AMP), by = SY + r * Math.cos(AMP), gx = SX - r * Math.sin(AMP);
      var arc = [];
      for (var i = 0; i <= 24; i++) {
        var a = -AMP + 2 * AMP * i / 24;
        arc.push(f(SX + r * Math.sin(a)) + "," + f(SY + r * Math.cos(a)));
      }
      out.push('<polyline class="ref" points="' + arc.join(" ") + '"/>');
      out.push(ln("muted", SX, SY, gx, by), circle("muted", gx, by, 4.5));
      out.push(ln("line", SX, SY, bx, by), '<circle class="body" cx="' + f(bx) + '" cy="' + f(by) + '" r="4.5"/>');
      out.push(circle("dot", SX, SY, 1.8));
      out.push(tx("lab", SX + r * Math.sin(AMP) / 2 + 7, SY + r / 2 + 4, it("L"), "start"));
      out.push(ln("muted", SX, SY, SX, SY + Math.min(r, 40), ' stroke-dasharray="1.2 2.4" stroke-linecap="round"'));
      out.push(tx("lab", SX - 16, SY + Math.min(54, r + 14), "10°", "end"));
      // the graph, as the still
      [0.2, 0.5, 1, 2].forEach(function (L) {
        out.push(ln("grid", X(L), PYT, X(L), PYB), tx("num", X(L), PYB + 14, t.num(L, L < 1 ? 1 : 0)));
      });
      [1, 1.5, 2, 3].forEach(function (T) {
        out.push(ln("grid", PX0, Y(T), PX1, Y(T)), tx("num", PX0 - 4, Y(T) + 3.5, t.num(T, T === 1.5 ? 1 : 0), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 9, it("T") + " (s)", "start"));
      out.push(tx("lab", PX1, PYB + 30, it("L") + " (m)", "end"));
      out.push(ln("path", X(0.17), Y(line(0.17)), X(1.9), Y(line(1.9)), ' style="stroke-width:1.2"'));
      var dots = ' stroke-dasharray="1.2 2.4" stroke-linecap="round"';
      out.push(ln("muted", X(1), PYB, X(1), Y(T1), dots), ln("muted", PX0, Y(T1), X(1), Y(T1), dots));
      out.push(tx("lab", PX0 + 4, Y(T1) - 5, it("T") + sub("1"), "start"));
      PTS.forEach(function (p) { out.push(circle("dot", X(p[0]), Y(p[1]), 2.6)); });
      out.push(tx("lab a", X(1.5) - 8, Y(line(1.5)) - 9, en ? "fit" : "đường khớp", "end"));
      out.push(tx("lab", PX1 - 2, PYB - 6, en ? "simulated readings" : "số đọc mô phỏng", "end"));
      // the length of the reader on the line
      out.push('<circle class="path" cx="' + f(X(v.L)) + '" cy="' + f(Y(m.T)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
