/* F3, chapter 3, fig:itg-error-step. The three rules for the integral of e^(-x^2) from 0 to 2 with n strips,
   h = 2/n, as in figs/F3/_f3_03.py and the still program figs/F3/f3-03-error-step.py. I = (sqrt(pi)/2) erf 2 is the
   value of the still program, 0.8820813907624215. (a) The curve, the midpoint strips (shaded) and the trapezoid
   chords (dashed). (b) log10 |error| against log10 h for n = 2, 4, ..., 64: midpoint ink, trapezoid grey dashed,
   Simpson accent; the dots of the still picture at n = 2, 4, 8, 16, 32, 64, and the large dots at the n of the
   slider. The decimals that a rule gets right are floor(-log10 |error|). */
phbFigure("numerical-rules", (function () {
  var I = 0.8820813907624215;
  var W = 600, H = 244, YB = 192, YT = 30, AX0 = 44, AX1 = 270, BX0 = 360, BX1 = 584;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, p) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function g(x) { return Math.exp(-x * x); }
  function mid(n) { var h = 2 / n, s = 0; for (var i = 0; i < n; i++) s += g(h * (i + 0.5)); return h * s; }
  function trap(n) {
    var h = 2 / n, s = 0, i;
    for (i = 0; i < n; i++) s += h * (g(h * i) + g(h * (i + 1))) / 2;
    return s;
  }
  function simp(n) {
    var h = 2 / n, s = g(0) + g(2), i;
    for (i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * g(h * i);
    return h / 3 * s;
  }
  function ax(x) { return AX0 + (AX1 - AX0) * x / 2.1; }
  function ay(y) { return YB - (YB - YT) * y / 1.05; }
  function bx(l) { return BX0 + (BX1 - BX0) * (l + 1.6) / 1.7; }
  function by(l) { return YB - (YB - YT) * (l + 9) / 8; }
  function digits(v) { return Math.floor(-Math.log10(Math.abs(v - I))); }
  var RULES = [[mid, "line", "fill-ink"], [trap, "alt", "fill-ink"], [simp, "path", "dot-a"]];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var M = mid(v.n), T = trap(v.n), S = simp(v.n);
      return { n: v.n, M: M, T: T, S: S, dM: digits(M), dT: digits(T), dS: digits(S), say: v.n === 2 ? "two" : "any" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var n = Math.round(v.n), h = 2 / n, i, pts = [];
      // (a) the midpoint strips, the trapezoid chords and the curve
      for (i = 0; i < n; i++) {
        var y = g(h * (i + 0.5));
        out.push('<rect class="' + (n <= 16 ? "soft" : "fill-soft") + '" x="' + f(ax(h * i)) + '" y="' + f(ay(y)) +
          '" width="' + f(ax(h) - AX0) + '" height="' + f(YB - ay(y)) + '"/>');
      }
      for (i = 0; i <= n; i++) pts.push([ax(h * i), ay(g(h * i))]);
      out.push(poly("alt", pts));
      for (pts = [], i = 0; i <= 120; i++) pts.push([ax(2 * i / 120), ay(g(2 * i / 120))]);
      out.push(poly("line", pts));
      out.push(ln("axis", AX0, YB, AX1, YB), ln("axis", AX0, YB, AX0, YT - 6));
      [0, 0.5, 1, 1.5, 2].forEach(function (x) {
        out.push(ln("tick", ax(x), YB, ax(x), YB + 4), tx("num", ax(x), YB + 14, t.num(x, x % 1 ? 1 : 0)));
      });
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", AX0 - 4, ay(y), AX0, ay(y)), tx("num", AX0 - 7, ay(y) + 3.5, t.num(y, 1), "end"));
      });
      out.push(tx("lab", AX1 + 8, YB + 4, it("x"), "start"));
      out.push(tx("lab", AX0 + 6, YT - 2, it("e") + '<tspan class="sup" dy="-4">−' + it("x") + '²</tspan>', "start"));
      // (b) the errors against h on log-log axes
      [-9, -7, -5, -3, -1].forEach(function (l) {
        out.push(ln("grid", BX0, by(l), BX1, by(l)), ln("tick", BX0 - 4, by(l), BX0, by(l)));
        out.push(tx("num", BX0 - 7, by(l) + 3.5, "10" + '<tspan class="sup" dy="-4">' + String(l).replace("-", "−") + "</tspan>", "end"));
      });
      [[-1.5, 0.03], [-1, 0.1], [-0.5, 0.3], [0, 1]].forEach(function (q) {
        out.push(ln("grid", bx(q[0]), YB, bx(q[0]), YT), ln("tick", bx(q[0]), YB, bx(q[0]), YB + 4));
        out.push(tx("num", bx(q[0]), YB + 14, t.num(q[1], q[1] < 1 ? (q[1] < 0.1 ? 2 : 1) : 0)));
      });
      out.push(ln("axis", BX0, YB, BX1, YB), ln("axis", BX0, YB, BX0, YT));
      RULES.forEach(function (r) {
        var p = [], k;
        for (k = 2; k <= 64; k += 2) p.push([bx(Math.log10(2 / k)), by(Math.log10(Math.abs(r[0](k) - I)))]);
        out.push(poly(r[1], p));
        for (k = 2; k <= 64; k *= 2) out.push(circ(r[2], bx(Math.log10(2 / k)), by(Math.log10(Math.abs(r[0](k) - I))), 1.8));
      });
      var lh = bx(Math.log10(h));
      out.push(ln("ref", lh, YB, lh, YT));
      RULES.forEach(function (r) { out.push(circ(r[2], lh, by(Math.log10(Math.abs(r[0](n) - I))), 3.6)); });
      out.push(tx("lab", BX1 + 8, YB + 4, it("h"), "start"));
      out.push(tx("lab", BX0 + 6, YT - 6, "|" + (vi ? "sai số" : "error") + "|", "start"));
      out.push(tx("lab", bx(Math.log10(0.0625)) + 4, by(Math.log10(Math.abs(mid(32) - I))) + 16, vi ? "điểm giữa" : "midpoint", "start"));
      out.push(tx("lab", bx(Math.log10(0.125)) - 6, by(Math.log10(Math.abs(trap(16) - I))) - 8, vi ? "hình thang" : "trapezoid", "end"));
      out.push(tx("lab", bx(Math.log10(0.125)) - 6, by(Math.log10(Math.abs(simp(16) - I))) + 14, "Simpson", "end"));
      out.push(tx("lab", (AX0 + AX1) / 2, 234, vi ? "(a) " + n + " dải" : "(a) " + n + " strips"));
      out.push(tx("lab", (BX0 + BX1) / 2, 234, vi ? "(b) sai số theo bước " + it("h") : "(b) the error against the step " + it("h")));
      return out.join("");
    },
  };
})());
