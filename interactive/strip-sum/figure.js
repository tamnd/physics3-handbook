/* F3, chapter 3, fig:itg-strips. The force F = kx of the spring of ex:itg-spring, k = 200 N/m, from 0 to 0.10 m, and
   n strips of the width h = 0.10/n with the height F at the place s of each strip (s = 0 the left edge, s = 1 the
   right edge), as in the still program figs/F3/f3-03-strips.py. Left, the strips under the line, with a dot where the
   height is taken when the strips are wide. Right, the sum W_n of the strips against n for the s of the slider, with
   the exact work 1 J dashed and the n of the slider in the accent colour. The sum of the strips is
   k h^2 (n(n - 1)/2 + s n) = 1 + (2s - 1)/n joules. */
phbFigure("strip-sum", (function () {
  var K = 200, X1 = 0.10;
  var W = 600, H = 236, AX0 = 50, AX1 = 286, YB = 190, YT = 34;         // the graph of F against x
  var BX0 = 360, BX1 = 584;                                               // the graph of W_n against n

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ax(x) { return AX0 + (AX1 - AX0) * x / 0.11; }
  function ay(F) { return YB - (YB - YT) * F / 22; }
  function bx(n) { return BX0 + (BX1 - BX0) * n / 52; }
  function by(w) { return YB - (YB - YT) * w / 2.1; }
  function sum(n, s) {
    var h = X1 / n, w = 0;
    for (var i = 0; i < n; i++) w += K * (i + s) * h * h;
    return w;
  }
  function clean(x) { return Math.abs(x) < 1e-12 ? 0 : x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = sum(v.n, v.s), e = clean(w - 1);
      return { W: e === 0 ? 1 : w, err: e, say: Math.abs(v.s - 0.5) < 1e-9 ? "exact" : v.s < 0.5 ? "below" : "above" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = Math.round(v.n), h = X1 / n, i;
      // (a) the strips, the line and the dots where the height is taken
      for (i = 0; i < n; i++) {
        var F = K * (i + v.s) * h;
        if (F > 0) out.push(rect(n <= 20 ? "soft" : "fill-soft", ax(i * h), ay(F), ax(h) - AX0, YB - ay(F)));
      }
      out.push(ln("axis", AX0, YB, AX1, YB), ln("axis", AX0, YB, AX0, YT - 6));
      [0, 0.05, 0.1].forEach(function (x) {
        out.push(ln("tick", ax(x), YB, ax(x), YB + 4), tx("num", ax(x), YB + 14, t.num(x, 2)));
      });
      [0, 10, 20].forEach(function (F) {
        out.push(ln("tick", AX0 - 4, ay(F), AX0, ay(F)), tx("num", AX0 - 7, ay(F) + 3.5, String(F), "end"));
      });
      out.push(ln("line", ax(0), ay(0), ax(X1), ay(K * X1)));
      if (n <= 16) for (i = 0; i < n; i++) out.push(circ("dot-a", ax((i + v.s) * h), ay(K * (i + v.s) * h), 2));
      out.push(tx("lab", AX1, YB - 6, it("x") + " (m)", "end"), tx("lab", AX0 + 6, YT - 2, it("F") + " (N)", "start"));
      out.push(tx("lab", ax(X1) - 4, ay(K * X1) - 6, it("F") + " = " + it("kx"), "end"));
      // (b) the sum against n
      out.push(ln("axis", BX0, YB, BX1, YB), ln("axis", BX0, YB, BX0, YT - 6));
      [1, 10, 20, 30, 40, 50].forEach(function (k) {
        out.push(ln("tick", bx(k), YB, bx(k), YB + 4), tx("num", bx(k), YB + 14, String(k)));
      });
      [0, 0.5, 1, 1.5, 2].forEach(function (w) {
        out.push(ln("tick", BX0 - 4, by(w), BX0, by(w)), tx("num", BX0 - 7, by(w) + 3.5, t.num(w, 1), "end"));
      });
      out.push(ln("ref", BX0, by(1), BX1, by(1)), tx("lab", BX1, by(1) - 6, (t.lang === "vi" ? "công đúng" : "exact work") + ", 1 J", "end"));
      for (i = 1; i <= 50; i++) out.push(circ("fill-ink", bx(i), by(1 + (2 * v.s - 1) / i), 1.4));
      out.push(circ("dot-a", bx(n), by(m.W), 3.6));
      out.push(tx("lab", BX1, YB - 6, it("n"), "end"), tx("lab", BX0 + 6, YT - 2, it("W") + '<tspan class="sub it" dy="3">n</tspan><tspan dx="1.5" dy="-3"> (J)</tspan>', "start"));
      out.push(tx("lab", (AX0 + AX1) / 2, 226, t.lang === "vi" ? "(a) " + n + " dải" : "(a) " + n + (n === 1 ? " strip" : " strips")));
      out.push(tx("lab", (BX0 + BX1) / 2, 226, t.lang === "vi" ? "(b) tổng theo số dải" : "(b) the sum against the number of strips"));
      return out.join("");
    },
  };
})());
