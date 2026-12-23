/* B1, chapter 3, fig:bnc-percussion. A uniform rod of length L held by a hand that lets it turn, as in
   ex:bnc-rod-percussion. The reader sets the point of the hit s and the place of the hand p, both from the handle
   end in units of L. With the hand at p the centre of mass is d = L/2 - p from the hand and I_P = m L^2/12 + m d^2
   (eq:parallel-axis), so a hit at q = s - p from the hand gives the hand the impulse J_P = J (m d q/I_P - 1)
   (eq:bnc-hand-impulse), and the centre of percussion lies at q_c = I_P/(m d) from the hand (eq:bnc-percussion).
   The vibration is the free bar of figs/B1/b1-03-bat-mode.py: a hit at s starts the first bending mode in
   proportion to its shape y(s) = cosh(b s) + cos(b s) - S (sinh(b s) + sin(b s)), bL = 4.7300, which has its nodes
   at 0.224 L from each end; the readout gives |y(s)|/y(0), the vibration as a fraction of that from a hit at the
   end. Top: the rod with the hand, the impulses, the centre of percussion, the nodes and the mode shape (far
   larger than it is). Bottom: J_P/J and the vibration against s/L. With the hand at the end it is the still
   picture: q_c = 2L/3, and J_P = -0.25 J at the middle and +0.5 J at the far end. */
phbFigure("bnc-sweet-spot", (function () {
  function bisect(g, a, b) {
    var ga = g(a), k, m;
    for (k = 0; k < 200; k++) {
      m = (a + b) / 2;
      if ((g(m) > 0) === (ga > 0)) { a = m; ga = g(m); } else b = m;
    }
    return (a + b) / 2;
  }
  var BL = bisect(function (z) { return Math.cos(z) * Math.cosh(z) - 1; }, 4, 5);
  var SG = (Math.cosh(BL) - Math.cos(BL)) / (Math.sinh(BL) - Math.sin(BL));
  function shape(x) { var z = BL * x; return Math.cosh(z) + Math.cos(z) - SG * (Math.sinh(z) + Math.sin(z)); }
  var NODE = bisect(shape, 0.05, 0.4), Y0 = shape(0);
  var W = 480, H = 262, XA = 50, XB = 430, RY = 66, JS = 38;                 // the rod from XA to XB at RY
  var P = [[46, 214], [286, 466]], YT = 160, YB = 228;                          // the two plots
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function RX(s) { return XA + (XB - XA) * s; }
  function varrow(x, y0, y1, c) {      // a vertical arrow from y0 to y1
    var d = y1 > y0 ? 1 : -1, hc = c === "force" ? "fill-a" : "fill-ink";
    return ln(c, x, y0, x, y1 - 5 * d) +
      '<path class="' + hc + '" d="M ' + f(x) + " " + f(y1) + " l -3.5 " + f(-8 * d) + " h 7 z\"/>";
  }
  function solve(s, p) {
    var d = 0.5 - p, ip = 1 / 12 + d * d;
    return { jp: d * (s - p) / ip - 1, sc: p + ip / d, vib: Math.abs(shape(s)) / Y0 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = solve(v.s, v.p);
      return { jp: r.jp, sc: r.sc, vib: r.vib, say: Math.abs(r.jp) < 0.008 ? "at" : r.jp < 0 ? "back" : "forward" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var pts = [];
      // the first mode, its size in proportion to the vibration of this hit, then the rod and the hand
      for (k = 0; k <= 60; k++) pts.push(f(RX(k / 60)) + "," + f(RY - 12 * m.vib * shape(k / 60) / Y0));
      if (m.vib > 0.02) out.push('<polyline class="alt" points="' + pts.join(" ") + '"/>');
      out.push('<rect class="body" x="' + XA + '" y="' + (RY - 4) + '" width="' + (XB - XA) + '" height="8"/>');
      out.push('<rect class="fill-ink" x="' + f(RX(v.p) - 2) + '" y="' + (RY - 11) + '" width="16" height="22" rx="5"/>');
      out.push(tx("num", RX(v.p) + 6, RY - 16, vi ? "tay" : "hand"));
      [NODE, 1 - NODE].forEach(function (x) { out.push('<circle class="dot" cx="' + f(RX(x)) + '" cy="' + RY + '" r="2.5"/>'); });
      out.push(tx("num", RX(1 - NODE), RY - 16, vi ? "nút" : "node"));
      // the centre of percussion, a mark under the rod when it lies on it
      if (m.sc <= 1) {
        var cx = RX(m.sc);
        out.push('<path class="fill-a" d="M ' + f(cx) + " " + (RY + 5) + " l -5 9 h 10 z\"/>");
        var left = RX(v.s) >= cx;                // the label on the side away from the arrow of the ball
        out.push(tx("lab a", cx + (left ? -8 : 8), RY + 17, it("q") + sub("c"), left ? "end" : "start"));
      }
      // the ball pushes up at s; the hand pushes back or forward
      out.push(varrow(RX(v.s), RY + 10 + JS, RY + 6, "vel"));
      out.push(tx("lab", RX(v.s), RY + 23 + JS, it("J")));
      var hx = RX(v.p) + 6, L = JS * Math.abs(m.jp);
      if (L > 4) {
        out.push(m.jp > 0 ? varrow(hx, RY + 12 + L, RY + 12, "force") : varrow(hx, RY + 12, RY + 12 + L, "force"));
        out.push(tx("lab a", hx + 7, RY + 16 + L / 2, it("J") + sub("P"), "start"));
      }
      // J_P/J and the vibration against s/L
      var PY = function (j) { return YB - (YB - YT) * (j + 1.5) / 2; };
      var QY = function (a) { return YB - (YB - YT) * a; };
      function px(i, s) { return P[i][0] + (P[i][1] - P[i][0]) * s; }
      for (k = 0; k <= 4; k++) out.push(ln("grid", P[0][0], PY(-1.5 + 0.5 * k), P[0][1], PY(-1.5 + 0.5 * k)));
      for (k = 0; k <= 2; k++) out.push(ln("grid", P[1][0], QY(0.5 * k), P[1][1], QY(0.5 * k)));
      [-1, -0.5, 0, 0.5].forEach(function (j) {
        out.push(tx("num", P[0][0] - 4, PY(j) + 3.5, j ? t.num(j, j === -1 ? 0 : 1) : "0", "end"));
      });
      for (k = 0; k <= 2; k++) out.push(tx("num", P[1][0] - 4, QY(0.5 * k) + 3.5, k ? t.num(0.5 * k, 1) : "0", "end"));
      for (var i = 0; i < 2; i++) {
        for (k = 0; k <= 4; k++) {
          out.push(ln("tick", px(i, k / 4), YB, px(i, k / 4), YB + 3));
          out.push(tx("num", px(i, k / 4), YB + 13, k % 2 ? t.num(k / 4, 2) : t.num(k / 4, k ? 1 : 0)));
        }
        out.push(ln("axis", P[i][0], YB, P[i][1], YB), ln("axis", P[i][0], YB, P[i][0], YT - 6));
        out.push(tx("num", P[i][1], YB + 28, it("s") + "/" + it("L"), "end"));
      }
      out.push(ln("muted", P[0][0], PY(0), P[0][1], PY(0)));
      out.push(ln("path", px(0, 0), PY(solve(0, v.p).jp), px(0, 1), PY(solve(1, v.p).jp)));
      var vb = [];
      for (k = 0; k <= 100; k++) vb.push(f(px(1, k / 100)) + "," + f(QY(Math.abs(shape(k / 100)) / Y0)));
      out.push('<polyline class="path" points="' + vb.join(" ") + '"/>');
      out.push('<circle class="dot" cx="' + f(px(0, v.s)) + '" cy="' + f(PY(m.jp)) + '" r="3.5"/>');
      out.push('<circle class="dot" cx="' + f(px(1, v.s)) + '" cy="' + f(QY(m.vib)) + '" r="3.5"/>');
      out.push(tx("num", P[0][0] + 4, YT - 10, it("J") + sub("P") + "/" + it("J"), "start"));
      out.push(tx("num", P[1][0] + 4, YT - 10, vi ? "rung" : "vibration", "start"));
      return out.join("");
    },
  };
})());
