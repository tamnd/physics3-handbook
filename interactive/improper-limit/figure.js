/* F3, chapter 3, fig:itg-power-tails. The power x^-p and its area from 1 to X, (X^(1-p) - 1)/(1 - p), or ln X for
   p = 1 (eq:itg-power), as in the still program figs/F3/f3-03-power-tails.py. (a) The curves from x = 1 on linear
   axes: the three of the still picture, p = 1/2, 1 and 2, in grey, the p of the slider in the accent colour, with
   its area from 1 to X shaded (to the edge of the graph when X is larger). (b) The area from 1 to X against log10 X,
   cut at the area 8, with the limit 1/(p - 1) dashed for p > 1 and a dot at the X of the slider. */
phbFigure("improper-limit", (function () {
  var W = 600, H = 240, YB = 186, YT = 30, AX0 = 44, AX1 = 280, BX0 = 350, BX1 = 584, XM = 12.5, AM = 8;
  var STILL = [0.5, 1, 2];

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
  function ax(x) { return AX0 + (AX1 - AX0) * x / XM; }
  function ay(y) { return YB - (YB - YT) * y / 1.05; }
  function bx(u) { return BX0 + (BX1 - BX0) * u / 3; }
  function by(A) { return YB - (YB - YT) * A / AM; }
  function one(p) { return Math.abs(p - 1) < 1e-9; }
  function area(p, X) { return one(p) ? Math.log(X) : (Math.pow(X, 1 - p) - 1) / (1 - p); }
  function curveA(p, x1) {                       // x^-p from 1 to x1 on the graph (a)
    var pts = [], k;
    for (k = 0; k <= 120; k++) { var x = 1 + (x1 - 1) * k / 120; pts.push([ax(x), ay(Math.pow(x, -p))]); }
    return pts;
  }
  function curveB(p) {                           // the area against log10 X, cut at AM
    var pts = [], k, u, A, u0, A0;
    for (k = 0; k <= 300; k++) {
      u = 3 * k / 300; A = area(p, Math.pow(10, u));
      if (A > AM) { pts.push([bx(u0 + (u - u0) * (AM - A0) / (A - A0)), by(AM)]); break; }
      pts.push([bx(u), by(A)]); u0 = u; A0 = A;
    }
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var X = Math.pow(10, v.u), A = area(v.p, X), r = { X: X, A: A };
      if (v.p > 1 && !one(v.p)) { r.lim = 1 / (v.p - 1); r.pc = 100 * A / r.lim; r.say = "conv"; }
      else r.say = one(v.p) ? "div1" : "div";
      return r;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var X = m.X, xe = Math.min(X, XM), pa = curveA(v.p, xe);
      // (a) the curves and the shaded area
      if (xe > 1) out.push('<polygon class="fill-soft" points="' + f(ax(1)) + "," + f(ay(0)) + " " +
        pa.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + " " + f(ax(xe)) + "," + f(ay(0)) + '"/>');
      out.push(ln("axis", AX0, YB, AX1, YB), ln("axis", AX0, YB, AX0, YT - 6));
      [0, 1, 5, 10].forEach(function (x) {
        out.push(ln("tick", ax(x), YB, ax(x), YB + 4), tx("num", ax(x), YB + 14, String(x)));
      });
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", AX0 - 4, ay(y), AX0, ay(y)), tx("num", AX0 - 7, ay(y) + 3.5, t.num(y, 1), "end"));
      });
      STILL.forEach(function (p) { out.push(poly("muted", curveA(p, XM))); });
      out.push(poly("path", curveA(v.p, XM)));
      if (X <= XM) out.push(ln("ref", ax(X), YB, ax(X), ay(Math.pow(X, -v.p)) - 8), tx("lab", ax(X), ay(Math.pow(X, -v.p)) - 12, it("X")));
      else out.push(tx("lab", AX1, YB - 30, it("X") + " = " + t.num(X, X < 100 ? 1 : 0) + " →", "end"));
      out.push(tx("lab", AX1 + 8, YB + 4, it("x"), "start"));
      out.push(tx("lab", AX0 + 6, YT - 2, it("x") + '<tspan class="sup" dy="-4">−' + t.num(v.p, 1) + '</tspan>', "start"));
      // (b) the area against log10 X
      out.push(ln("axis", BX0, YB, BX1, YB), ln("axis", BX0, YB, BX0, YT - 6));
      [[0, "1"], [1, "10"], [2, "100"], [3, "1000"]].forEach(function (q) {
        out.push(ln("tick", bx(q[0]), YB, bx(q[0]), YB + 4), tx("num", bx(q[0]), YB + 14, q[1]));
      });
      [0, 2, 4, 6, 8].forEach(function (A) {
        out.push(ln("tick", BX0 - 4, by(A), BX0, by(A)), tx("num", BX0 - 7, by(A) + 3.5, String(A), "end"));
      });
      STILL.forEach(function (p) { out.push(poly("muted", curveB(p))); });
      out.push(tx("num", bx(Math.log10(25)) + 6, by(AM) + 4, it("p") + " = " + t.num(0.5, 1), "start"));
      out.push(tx("num", bx(2.5) - 4, by(2.5 * Math.LN10) - 6, it("p") + " = 1", "end"));
      out.push(tx("num", bx(2.5), by(1) + 14, it("p") + " = 2"));
      if (m.lim !== undefined && m.lim <= AM) {
        out.push(ln("ref", BX0, by(m.lim), BX1, by(m.lim)));
        out.push(tx("lab", BX1, by(m.lim) - 6, "1/(" + it("p") + " − 1)", "end"));
      }
      out.push(poly("path", curveB(v.p)));
      if (m.A <= AM) out.push(circ("dot-a", bx(v.u), by(m.A), 3.6));
      else out.push(tx("lab a", bx(v.u) + (v.u > 2.6 ? 4 : 0), by(AM) - 6, "↑ " + t.num(m.A, 1), v.u > 2.6 ? "end" : "middle"));
      out.push(tx("lab", BX1, YB - 6, it("X"), "end"));
      out.push(tx("lab", (AX0 + AX1) / 2, 228, vi ? "(a) các đường cong" : "(a) the curves"));
      out.push(tx("lab", (BX0 + BX1) / 2, 228, vi ? "(b) diện tích từ 1 đến " + it("X") : "(b) the area from 1 to " + it("X")));
      return out.join("");
    },
  };
})());
