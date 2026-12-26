/* S15, chapter 5, fig:pwr-lab-plot (04-pwr-stairs-lab.md), the moving version of the still
   figs/S15/s15-05-lab-plot.py, with the climber of figs/S15/s15-05-lab-setup.py. The simulated lab of _s15_05b.py
   (LAB_*): a pupil of 55.0 kg climbs 16 steps, each 0.170 m high, so Delta h = 2.72 m and the gain in U_g is
   m g Delta h = 1467.6 J. The slider T sets the pace, the time of one climb at a steady pace, 8.0 s in the text; the
   slider s sets the typical size of the scatter of the times, 0.25 s in the text. The five times keep the pattern of
   the simulated readings: each differs from T by its offset in the text (8.19 s - 8.0 s and so on) times s / 0.25,
   and is rounded to 0.01 s, so the start values give the five times of tbl:pwr-lab-times. Then the method of the
   text (S14 sec:msr-how-sure): the mean, half the range rounded to one figure (always tenths of a second here, from
   0.1 s to 0.5 s), the mean rounded to the same place, t, and P = m g Delta h / t with the same relative
   uncertainty. The result P +- Delta P is rounded so that Delta P has one figure (1 W or more at every setting).
   The times are counted in hundredths of a second as whole numbers, so that the roundings do not depend on the
   last bit of a float. The drawing: left, the flight of 16 steps to scale with the climber on the seventh step and
   the dimension Delta h; middle, (a) the times of the five climbs against the number of the climb, the dashed mean
   and the bracket of the range, on a window 1.6 s high about the mean; right, (b) the power of each climb, the
   dashed result and the band of its uncertainty, on a window that has the same share of the power as the window
   of the times has of t, so that the two plots show the same relative spread. */
phbFigure("pwr-stairs", (function () {
  var M = 55.0, G = 9.81, N = 16, STEP = 0.170, DX = 0.28, SIG = 0.25, D = [0.19, 0.33, -0.19, -0.21, 0.09];
  var DH = N * STEP, E = M * G * DH, TOL = 1e-9;
  var SW = 560, SH = 246, FY = 194, YT = 44, SC = 25, SX = 12;
  var AX = 226, BX = 424, CW = 25, PH = FY - YT;
  var WORDS = {
    times: ["(a) the times", "(a) các thời gian"],
    power: ["(b) the power", "(b) công suất"],
    climb: ["climb", "lần leo"],
    mean: ["mean", "trung bình"],
    range: ["range", "khoảng"],
    result: ["result", "kết quả"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function pl(c, p, extra) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(c, x2, y2, ux, uy) {
    var h = 6, w = 2.8, bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function r5(x) { return Math.floor(x + 0.5); }      // rounds half up, the same in the checks of python3
  // the axes of a plot from x0 with the window lo..hi, its ticks at v0, v0 + dv, ..., and its name
  function axes(out, x0, lo, hi, v0, dv, dg, name, unit, t) {
    var Y = function (q) { return FY - PH * (q - lo) / (hi - lo); }, v, n;
    out.push(pl("axis", [[x0, YT - 6], [x0, FY], [x0 + 6 * CW, FY]]));
    for (v = v0; v <= hi + TOL; v += dv) {
      out.push(ln("tick", x0 - 4, Y(v), x0, Y(v)));
      out.push(tx("num", x0 - 6, Y(v) + 3.5, t.num(v, dg), "end"));
    }
    for (n = 1; n <= 5; n++) {
      out.push(ln("tick", x0 + (n + 0.5) * CW - CW, FY, x0 + (n + 0.5) * CW - CW, FY + 4));
      out.push(tx("num", x0 + (n - 0.5) * CW, FY + 14, String(n), "middle"));
    }
    out.push(tx("lab", x0 + 6, YT - 4, it(name) + " (" + unit + ")"));
    return Y;
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var k = v.s / SIG, cs = D.map(function (d) { return r5(100 * (v.T + d * k)); });
      var sum = cs.reduce(function (a, b) { return a + b; }, 0);
      var rng = Math.max.apply(null, cs) - Math.min.apply(null, cs);
      var dt = r5(rng / 20) / 10, tr = r5(sum / 50) / 10;          // half the range to tenths, the mean to tenths
      var P = E / tr, rel = dt / tr, dP = P * rel;
      var p = Math.pow(10, Math.floor(Math.log10(dP))), dPr = r5(dP / p) * p;
      if (dPr >= 10 * p - TOL) p *= 10;
      var Pr = r5(P / p) * p, say;
      if (Math.abs(tr - 8) < TOL) say = "lab";
      else say = tr < 8 ? "faster" : "slower";
      return { T: v.T, s: v.s, t1: cs[0] / 100, t2: cs[1] / 100, t3: cs[2] / 100, t4: cs[3] / 100, t5: cs[4] / 100,
        dh: DH, E: E, mean: sum / 500, half: rng / 200, tr: tr, dt: dt, rel: 100 * rel, P: P, dP: dP, Pr: Pr, dPr: dPr,
        say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, i, ts = [m.t1, m.t2, m.t3, m.t4, m.t5];
      // the flight of 16 steps to scale, with a landing, on the floor
      var dx = SC * DX, dy = SC * STEP, run = N * dx, top = FY - N * dy, pts = [[SX, FY]];
      for (i = 0; i < N; i++) pts.push([SX + i * dx, FY - (i + 1) * dy], [SX + (i + 1) * dx, FY - (i + 1) * dy]);
      pts.push([SX + run + 14, top], [SX + run + 14, FY]);
      out.push('<path class="ground" d="M' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" L") +
        ' Z"/>');
      out.push(ln("line", 2, FY, SX + run + 22, FY));
      // the climber on the seventh step, 1.6 m tall, leaning into the climb
      var fx = SX + 6.5 * dx, fy = FY - 7 * dy, h = 1.6 * SC, hip = [fx, fy - 0.48 * h], nk = [fx + 3, fy - 0.78 * h];
      out.push(pl("line", [[fx - 3, fy], hip, [fx + dx + 1, fy - dy]]));
      out.push(pl("line", [hip, nk]));
      out.push(pl("line", [[fx + 4, fy - 0.42 * h], [nk[0], nk[1] + 2], [fx - 5, fy - 0.5 * h]]));
      out.push(circ("body", nk[0], nk[1] - 0.11 * h, 0.11 * h));
      // the height of the flight, a dimension with two heads
      var xd = SX + run + 24;
      out.push(ln("line", xd, FY - 6, xd, top + 6, ' style="stroke-width:1"'));
      out.push(head("fill-ink head", xd, top, 0, -1) + head("fill-ink head", xd, FY, 0, 1));
      out.push(tx("lab", xd + 5, (FY + top) / 2 - 2, "\u0394" + it("h")));
      out.push(tx("lab", xd + 5, (FY + top) / 2 + 12, t.num(m.dh, 2) + " m"));
      out.push(tx("lab", SX, FY + 18, it("m") + " = " + t.num(M, 1) + " kg"));
      // (a) the times, on a window 1.6 s high about the mean, with ticks every 0.4 s
      var c = r5(5 * m.mean) / 5, Yt = axes(out, AX, c - 0.8, c + 0.8, c - 0.8, 0.4, 1, "t", "s", t);
      var X = function (n) { return AX + (n - 0.5) * CW; };
      out.push(ln("ref", AX, Yt(m.mean), X(5.5), Yt(m.mean)));
      out.push(tx("lab", AX + 3, Yt(m.mean) + 12, WORDS.mean[vi]));
      var lo = Math.min.apply(null, ts), hi = Math.max.apply(null, ts), xb = X(5.35);
      out.push(pl("line", [[xb - 4, Yt(lo)], [xb, Yt(lo)], [xb, Yt(hi)], [xb - 4, Yt(hi)]], ' style="stroke-width:1"'));
      out.push(tx("lab", xb + 4, (Yt(lo) + Yt(hi)) / 2 + 4, WORDS.range[vi]));
      ts.forEach(function (q, j) { out.push(circ("dot", X(j + 1), Yt(q), 2.4)); });
      out.push(tx("lab", AX + 3 * CW, SH - 6, WORDS.times[vi], "middle"));
      out.push(tx("num", AX + 3 * CW, FY + 27, WORDS.climb[vi], "middle"));
      // (b) the power of each climb, the result and the band of its uncertainty; the window has the share 0.8 s / t
      var H = m.P * 0.8 / m.tr, step = [1, 2, 5, 10, 20, 50, 100].filter(function (q) { return 2 * H / q <= 5; })[0];
      var plo = m.P - H, phi = m.P + H, Yp = axes(out, BX, plo, phi, Math.ceil(plo / step) * step, step, 0, "P", "W", t);
      var Xp = function (n) { return BX + (n - 0.5) * CW; };
      out.push(rect("fill-grid", BX + 1, Yp(m.Pr + m.dPr), 6 * CW - 1, Yp(m.Pr - m.dPr) - Yp(m.Pr + m.dPr)));
      out.push(ln("ref", BX, Yp(m.Pr), Xp(5.5), Yp(m.Pr)));
      out.push(tx("lab", BX + 3, Yp(m.Pr) - 4, WORDS.result[vi]));
      ts.forEach(function (q, j) { out.push(circ("dot", Xp(j + 1), Yp(E / q), 2.4)); });
      out.push(tx("lab", BX + 3 * CW, SH - 6, WORDS.power[vi], "middle"));
      out.push(tx("num", BX + 3 * CW, FY + 27, WORDS.climb[vi], "middle"));
      return out.join("");
    }
  };
})());
