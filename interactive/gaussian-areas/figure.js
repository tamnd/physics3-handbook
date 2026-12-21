/* F3, chapter 3, fig:itg-normal-areas. The normal distribution p(u) = exp(-u^2/2)/sqrt(2 pi) with u = (x - mu)/sigma,
   and the area within k standard deviations of the mean, erf(k/sqrt 2), as in the still program
   figs/F3/f3-03-normal-areas.py. The grey bands and arrows are those of the still picture, k = 1, 2 and 3; the band
   and the arrow of the slider are in the accent colour. erf is summed from its series of positive terms,
   erf(z) = 2/sqrt(pi) exp(-z^2) sum 2^n z^(2n+1)/(1 3 5 ... (2n+1)), good to about 1e-15 here. */
phbFigure("gaussian-areas", (function () {
  var W = 600, H = 236, GX0 = 40, GX1 = 560, YB = 128, YT = 22, PM = 0.45;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function head(c, x, y, dir) {
    return '<polygon class="' + c + (c === "force" ? " head" : "") + '" points="' + f(x) + "," + f(y) + " " +
      f(x - 6 * dir) + "," + f(y - 3) + " " + f(x - 6 * dir) + "," + f(y + 3) + '"/>';
  }
  function both(c, h, x1, x2, y) { return ln(c, x1 + 5, y, x2 - 5, y) + head(h, x1, y, -1) + head(h, x2, y, 1); }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(u) { return GX0 + (GX1 - GX0) * (u + 4) / 8; }
  function Y(p) { return YB - (YB - YT) * p / PM; }
  function p(u) { return Math.exp(-u * u / 2) / Math.sqrt(2 * Math.PI); }
  function erf(z) {
    var s = 0, term = z, n = 0;
    while (n < 400) { s += term; n++; term *= 2 * z * z / (2 * n + 1); if (term < 1e-18 * s) break; }
    return 2 / Math.sqrt(Math.PI) * Math.exp(-z * z) * s;
  }
  function band(c, k) {
    var pts = [f(X(-k)) + "," + f(YB)], i;
    for (i = 0; i <= 160; i++) { var u = -k + 2 * k * i / 160; pts.push(f(X(u)) + "," + f(Y(p(u)))); }
    pts.push(f(X(k)) + "," + f(YB));
    return '<polygon class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pc = 100 * erf(v.k / Math.SQRT2), out = 100 - pc;
      var r = Math.abs(v.k - Math.round(v.k)) < 1e-9 && v.k >= 1 && v.k <= 3;
      return { k: v.k, pc: pc, out: out, N: 100 / out, say: r ? "rule" : "any" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, pts = [];
      out.push(band("fill-grid", 3));
      out.push(band("fill-soft", v.k));
      out.push(ln("ref", X(-v.k), YB, X(-v.k), Y(p(v.k))), ln("ref", X(v.k), YB, X(v.k), Y(p(v.k))));
      for (i = 0; i <= 200; i++) { var u = -4 + 8 * i / 200; pts.push(f(X(u)) + "," + f(Y(p(u)))); }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("axis", GX0, YB, GX1, YB));
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (k) {
        var s = k === 0 ? it("μ") : it("μ") + (k < 0 ? " − " : " + ") + (Math.abs(k) === 1 ? "" : Math.abs(k)) + it("σ");
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 14, s));
      });
      out.push(tx("lab", GX1 + 8, YB + 4, it("x"), "start"));
      // the arrows of the still picture and of the slider
      [[1, "68,27"], [2, "95,45"], [3, "99,73"]].forEach(function (q, j) {
        var y = 154 + 18 * j, s = t.lang === "vi" ? q[1] : q[1].replace(",", ".");
        out.push(both("tick", "fill-ink", X(-q[0]), X(q[0]), y), tx("num", X(q[0]) + 10, y + 3.5, s + " %", "start"));
      });
      var ya = 214;
      out.push(both("force", "force", X(-v.k), X(v.k), ya));
      if (X(v.k) + 62 < W) out.push(tx("lab a", X(v.k) + 10, ya + 4, t.num(m.pc, 2) + " %", "start"));
      else out.push(tx("lab a", X(0), ya - 6, t.num(m.pc, 2) + " %"));
      return out.join("");
    },
  };
})());
