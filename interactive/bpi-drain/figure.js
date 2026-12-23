/* F1, chapter 5, fig:bpi-lab-loglog. The lab of the draining bottles (lab:bpi-draining-bottles) with its simulated
   readings, as figs/F1/f1-05-lab-loglog.py: the mean drain time from h_1 = 200 mm to h_2 = 100 mm against the
   diameter d of the hole, on log-log axes, d from 2.5 to 8 mm and t_d from 12 to 120 s, with the line of the fit by
   least squares to the logarithms (slope -1.96, figs/F1/_f1_05.py) and the dashed line of slope -2 of eq:bpi-drain
   through the point of 4 mm, t_d = 47.9 s (4 mm/d)^2. The reader sets d and the time t since the level passed the
   upper mark. A ring moves on the dashed line. On the left the bottle stands upside down with the cap at the bottom,
   to the scale 0.5 px/mm (inner diameter D = 88 mm), with the two marks, and the hole drawn 1.5 px/mm wide. Its
   level falls as eq:bpi-drain gives: sqrt(h) falls at a steady rate, from sqrt(h_1) at t = 0 to sqrt(h_2) at
   t = t_d, and on to 0. At the start values, 4 mm and t = 0, the graph is the still picture with the ring on the
   point of 4 mm, and the level is at the upper mark. */
phbFigure("bpi-drain", (function () {
  var W = 340, H = 236, PX0 = 160, PX1 = 330, PYT = 22, PYB = 196, H1 = 200, H2 = 100;
  var XA = Math.log(2.5) / Math.LN10, XB = Math.log(8) / Math.LN10, YA = Math.log(12) / Math.LN10, YB = Math.log(120) / Math.LN10;
  var BX = 62, BY = 192, S = 0.5, HD = 44, NECK = 60, TOPH = 290, CAP = 14;
  // d (mm) and three drain times (s): the simulated readings of the text
  var LAB = [[3, [80.9, 79.6, 81.8]], [4, [47.9, 48.6, 47.3]], [5, [29.4, 28.9, 29.8]], [6, [21.3, 20.8, 21.1]]];
  var PTS = LAB.map(function (r) { return [r[0], Math.round((r[1][0] + r[1][1] + r[1][2]) / 3 * 10) / 10]; });
  var T4 = PTS[1][1];

  function lg(x) { return Math.log(x) / Math.LN10; }
  var FIT = (function () {
    var xs = PTS.map(function (p) { return lg(p[0]); }), ys = PTS.map(function (p) { return lg(p[1]); });
    var n = xs.length, mx = 0, my = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < n; i++) { mx += xs[i] / n; my += ys[i] / n; }
    for (i = 0; i < n; i++) { sxx += (xs[i] - mx) * (xs[i] - mx); sxy += (xs[i] - mx) * (ys[i] - my); }
    return [sxy / sxx, my - sxy / sxx * mx];
  })();
  function line(d) { return Math.pow(10, FIT[1]) * Math.pow(d, FIT[0]); }
  function td(d) { return T4 * (4 / d) * (4 / d); }

  function f(x) { return Number(x).toFixed(2); }
  function X(d) { return PX0 + (PX1 - PX0) * (lg(d) - XA) / (XB - XA); }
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
  // the half width (px) of the bottle at the height y (mm) above the hole: the neck widens from the cap to D
  function half(y) { return y >= NECK ? HD / 2 : CAP / 2 + (HD / 2 - CAP / 2) * y / NECK; }
  function by(y) { return BY - S * y; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = td(v.d), q = Math.sqrt(H1) - (Math.sqrt(H1) - Math.sqrt(H2)) * v.t / T, h = q > 0 ? q * q : 0;
      return { td: T, h: h, tfit: line(v.d), slope: FIT[0], say: v.t < T ? "above" : "passed" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y;
      // the water, then the bottle, the marks, the cap with its hole and the jet
      if (m.h > 0) {
        var pl = [], pr = [];
        for (y = 0; y <= m.h + 1e-9; y += Math.max(m.h / 12, 1e-6)) { pl.push(f(BX - half(y)) + "," + f(by(y))); pr.unshift(f(BX + half(y)) + "," + f(by(y))); }
        pl.push(f(BX - half(m.h)) + "," + f(by(m.h))); pr.unshift(f(BX + half(m.h)) + "," + f(by(m.h)));
        out.push('<polygon class="fill-grid" points="' + pl.concat(pr).join(" ") + '"/>');
        out.push(ln("line", BX - half(m.h), by(m.h), BX + half(m.h), by(m.h), ' style="stroke-width:1"'));
      }
      var side = [];
      [0, NECK / 2, NECK, TOPH].forEach(function (yy) { side.push([half(yy), by(yy)]); });
      out.push('<polyline class="line" points="' + side.map(function (p) { return f(BX - p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      out.push('<polyline class="line" points="' + side.map(function (p) { return f(BX + p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      [[H1, "1"], [H2, "2"]].forEach(function (k) {
        out.push(ln("line", BX + HD / 2 - 6, by(k[0]), BX + HD / 2 + 4, by(k[0]), ' style="stroke-width:1"'));
        out.push(tx("lab", BX + HD / 2 + 8, by(k[0]) + 4, it("h") + sub(k[1]), "start"));
      });
      var hw = 1.5 * v.d / 2;
      out.push('<rect class="fill-ink" x="' + f(BX - CAP / 2 - 2) + '" y="' + BY + '" width="' + f(CAP / 2 + 2 - hw) + '" height="5"/>');
      out.push('<rect class="fill-ink" x="' + f(BX + hw) + '" y="' + BY + '" width="' + f(CAP / 2 + 2 - hw) + '" height="5"/>');
      if (m.h > 0) {
        out.push('<rect class="fill-grid" x="' + f(BX - hw * 0.8) + '" y="' + (BY + 5) + '" width="' + f(1.6 * hw) + '" height="30"/>');
      }
      out.push(tx("lab", BX - CAP / 2 - 8, BY + 8, it("d"), "end"));
      out.push(tx("lab", BX, by(TOPH) - 8, it("D") + " = 88 mm"));
      // the graph, as the still
      [3, 4, 5, 6, 8].forEach(function (d) { out.push(ln("grid", X(d), PYT, X(d), PYB), tx("num", X(d), PYB + 14, String(d))); });
      [20, 50, 100].forEach(function (s) { out.push(ln("grid", PX0, Y(s), PX1, Y(s)), tx("num", PX0 - 4, Y(s) + 3.5, String(s), "end")); });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 8, it("t") + sub("d", " (s)"), "start"));
      out.push(tx("lab", PX1, PYB + 30, it("d") + " (mm)", "end"));
      out.push(ln("muted", X(2.7), Y(td(2.7)), X(7.5), Y(td(7.5)), ' stroke-dasharray="4 3"'));
      out.push(ln("path", X(2.7), Y(line(2.7)), X(7.5), Y(line(7.5)), ' style="stroke-width:1.2"'));
      PTS.forEach(function (p) { out.push('<circle class="dot" cx="' + f(X(p[0])) + '" cy="' + f(Y(p[1])) + '" r="2.6"/>'); });
      out.push(tx("lab a", X(5) + 6, Y(line(5)) - 8, en ? "fit" : "đường khớp", "start"));
      out.push(tx("lab", X(3) + 2, Y(td(3)) + 64, (en ? "slope " : "độ dốc ") + "−2", "start"));
      out.push(tx("lab", PX0 + 4, PYB - 6, en ? "simulated readings" : "số đọc mô phỏng", "start"));
      // the hole of the reader on the line of slope -2
      out.push('<circle class="path" cx="' + f(X(v.d)) + '" cy="' + f(Y(m.td)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
