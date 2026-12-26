/* R1, chapter 1, fig:gal-lab-speed and lab:gal-cable. A Raspberry Pi Pico sends one edge into a short cable of 1 m
   and a long cable of length L; the signal moves at u = f c, where f is the velocity factor, and the board counts in
   steps of 8 ns from the first arrival to the second. The reader sets L and f. Top: the two cables to scale, 3.1 px
   for 1 m. Middle: the two arrivals on a time axis of 0.45 px for 1 ns, over the ticks of the counting clock. Bottom:
   the share of runs that read each whole count. The edges fall at random places inside a count, so a delay of n
   counts reads floor(n) + 1 in the fraction n - floor(n) of the runs. The start values, 50 m and 0.667, are those of
   the lab (ex:gal-cable-delay and ex:gal-lab-speed): 245.0 ns, 30.63 counts, kappa = 2.25. */
phbFigure("gal-cable", (function () {
  var W = 400, H = 240, C = 0.299792458, TICK = 8, XC = 50, KC = 3.1, XT = 50, KT = 0.45;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function dot(c, x, y) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="3"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dl = v.L - 1, t = dl / (v.f * C), n = t / TICK, lo = Math.floor(n);
      return { dl: dl, t: t, n: n, kappa: 1 / (v.f * v.f), lo: lo, hi: lo + 1, plo: Math.round(100 * (1 - (n - lo))),
        say: v.f === 1 ? "light" : "cable" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // top: the board and the two cables, to scale
      out.push(rect("body", 12, 24, 30, 46), tx("num", 27, 82, "Pico"));
      out.push(ln("path", 42, 36, XC + KC * 1, 36), dot("dot", XC + KC * 1, 36),
        tx("num", XC + KC + 7, 39.5, t.num(1, 0) + " m", "start"));
      out.push(ln("path", 42, 58, XC + KC * v.L, 58), dot("dot-a", XC + KC * v.L, 58));
      out.push(tx("num", Math.min(XC + KC * v.L + 7, W - 40), v.L > 88 ? 50 : 61.5, t.num(v.L, 0) + " m", "start"));
      out.push(tx("num", 12, 14, (vi ? "hệ số vận tốc " : "velocity factor ") + t.num(v.f, 3), "start"));
      // middle: the time axis, the ticks of the 8 ns clock and the two arrivals
      var ya = 128, t1 = 1 / (v.f * C), t2 = v.L / (v.f * C);
      for (k = 0; k * TICK <= 700; k++) out.push(ln("grid", XT + KT * TICK * k, ya - 6, XT + KT * TICK * k, ya));
      out.push(ln("axis", XT, ya, XT + KT * 700, ya));
      for (k = 0; k <= 700; k += 100) {
        out.push(ln("tick", XT + KT * k, ya, XT + KT * k, ya + 4), tx("num", XT + KT * k, ya + 15, t.num(k, 0)));
      }
      out.push(tx("num", XT + KT * 700, ya + 28, vi ? "thời gian (ns)" : "time (ns)", "end"));
      out.push(dot("dot", XT + KT * t1, ya - 3), dot("dot-a", XT + KT * t2, ya - 3));
      out.push(ln("ref", XT + KT * t1, ya - 16, XT + KT * t2, ya - 16));
      out.push(tx("lab a", Math.max(XT + KT * (t1 + t2) / 2, 95), ya - 22, it("t") + " = " + t.num(m.t, 1) + " ns"));
      // bottom: the share of runs at each whole count, and the mean
      var yb = 222, hb = 52, xl = 190, xh = 250;
      [[xl, m.lo, m.plo], [xh, m.hi, 100 - m.plo]].forEach(function (b) {
        out.push(rect("fill-a", b[0] - 18, yb - hb * b[2] / 100, 36, hb * b[2] / 100));
        out.push(tx("num", b[0], yb + 12, t.num(b[1], 0)));
        out.push(tx("num", b[0], yb - hb * b[2] / 100 - 4, t.num(b[2], 0) + " %"));
      });
      out.push(ln("axis", 150, yb, 290, yb));
      var xm = xl + (xh - xl) * (m.n - m.lo);
      out.push(ln("ref", xm, yb - hb - 12, xm, yb));
      out.push(tx("lab", xm + 4, yb - hb - 14, t.num(m.n, 2), "start"));
      out.push(tx("num", 296, yb + 12, vi ? "số đếm" : "count", "start"));
      out.push(tx("num", 140, yb - 30, vi ? "phần số lần chạy" : "share of runs", "end"));
      return out.join("");
    },
  };
})());
