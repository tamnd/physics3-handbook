/* R1, chapter 5, fig:std-order. The order of two pairs of events in a frame S' that moves at beta c, as
   figs/R1/r1-05-order.py and der:std-order, on the diagram of the Earth in years and light years. O is the departure
   at the origin, E = (5, 3) the explosion of ex:std-star, in the elsewhere of O (s^2 = -16), and L = (3, 5), in the
   future of O (s^2 = 16). The x' axis of S' is ct = beta x and its ct' axis x = beta ct. The dashed lines through E
   and L, parallel to the x' axis, are lines of one time of S'; they cross the ct' axis at ct'_E and ct'_L
   (eq:lrt-boost). E comes after O for beta < 0.6, at once at 0.6 and before O above it; L comes after O at every
   speed below c. Both axes use one scale, 30 px per year, so that light runs at 45 degrees. The start value is the
   ship of ex:std-star, 0.8c, where ct'_E = -5/3 years. */
phbFigure("std-order", (function () {
  var W = 470, H = 290;
  var X0 = 62, Y0 = 238, K = 30;                             // the origin in px, and px per year
  var XL = -1.5, XR = 8.0, YB = -1.5, YT = 7.0;              // the window of the diagram, in light years and years
  var EX = 5, ECT = 3, LX = 3, LCT = 5;
  var WORDS = {
    en: { at: "S′ at ", rest: "S′ at rest", after: "E after O", once: "E at once with O", before: "E before O", Lafter: "L after O" },
    vi: { at: "S′ ở ", rest: "S′ đứng yên", after: "E sau O", once: "E cùng lúc với O", before: "E trước O", Lafter: "L sau O" },
  };
  function f(x) { return Number(x).toFixed(2); }
  function px(x) { return X0 + K * x; }
  function py(ct) { return Y0 - K * ct; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function clip(p, d) {
    var lo = -1e9, hi = 1e9, i, a = [p[0], p[1]], e = [d[0], d[1]], mn = [XL, YB], mx = [XR, YT];
    for (i = 0; i < 2; i++) {
      if (Math.abs(e[i]) < 1e-12) {
        if (a[i] < mn[i] || a[i] > mx[i]) { return null; }
      } else {
        var s1 = (mn[i] - a[i]) / e[i], s2 = (mx[i] - a[i]) / e[i];
        lo = Math.max(lo, Math.min(s1, s2));
        hi = Math.min(hi, Math.max(s1, s2));
      }
    }
    return lo < hi ? [lo, hi] : null;
  }
  function inside(x, ct) { return x >= XL && x <= XR && ct >= YB && ct <= YT; }
  function seg(c, p, q) {
    var r = clip(p, [q[0] - p[0], q[1] - p[1]]);
    if (!r) { return ""; }
    var a = Math.max(r[0], 0), b = Math.min(r[1], 1);
    if (a >= b) { return ""; }
    return ln(c, px(p[0] + a * (q[0] - p[0])), py(p[1] + a * (q[1] - p[1])),
      px(p[0] + b * (q[0] - p[0])), py(p[1] + b * (q[1] - p[1])));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b);
      var ctpE = g * (ECT - b * EX), ctpL = g * (LCT - b * LX);
      return {
        gamma: g, ctpE: ctpE, xpE: g * (EX - b * ECT), ctpL: ctpL, xpL: g * (LX - b * LCT), gapE: Math.abs(ctpE),
        say: Math.abs(ctpE) < 1e-9 ? "once" : (ctpE > 0 ? "after" : "before"),
      };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, b = v.beta, g = m.gamma;
      var n = function (x, d) {                               // a true minus, and no minus before a zero
        var s = t.num(x, d);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(seg("ref", [-5, -5], [10, 10]), seg("ref", [5, -5], [-5, 5]));
      out.push(arrow("axis", "fill-ink", px(XL), py(0), px(XR) + 4, py(0)));
      out.push(arrow("axis", "fill-ink", px(0), py(YB), px(0), py(YT) - 4));
      out.push(tx("lab", px(XR) + 4, py(0) + 16, it("x"), "middle"));
      out.push(tx("lab", px(0) - 6, py(YT) + 12, it("ct"), "end"));
      for (k = 1; k <= 7; k++) {
        out.push(ln("tick", px(k), py(0), px(k), py(0) + 4), tx("num", px(k), py(0) + 15, n(k, 0)));
        if (k <= 6) { out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, n(k, 0), "end")); }
      }
      // the lines of one time of S' through E and L, to the ct' axis
      var fE = [b * g * m.ctpE, g * m.ctpE], fL = [b * g * m.ctpL, g * m.ctpL];
      out.push(seg("alt", [EX, ECT], fE), seg("alt", [LX, LCT], fL));
      // the axes of S'
      var rt = clip([0, 0], [b, 1]), rx = clip([0, 0], [1, b]);
      out.push(ln("path", px(b * rt[0]), py(rt[0]), px(b * (rt[1] - 0.3)), py(rt[1] - 0.3)));
      out.push(arrow("path", "fill-a", px(b * (rt[1] - 0.3)), py(rt[1] - 0.3), px(b * rt[1]), py(rt[1])));
      out.push(ln("path", px(rx[0]), py(b * rx[0]), px(rx[1] - 0.3), py(b * (rx[1] - 0.3))));
      out.push(arrow("path", "fill-a", px(rx[1] - 0.3), py(b * (rx[1] - 0.3)), px(rx[1]), py(b * rx[1])));
      // the label of ct', clear of its arrow head, of the label ct and of the numbers on the ct axis
      var tipx = px(b * rt[1]), tipy = py(rt[1]), ctp = it("ct") + "′";
      if (b > 0.5) { out.push(tx("lab a", tipx - 10 * b - 9, tipy + 10, ctp, "end")); }
      else if (b >= 0) { out.push(tx("lab a", tipx + 8, tipy + 10, ctp, "start")); }
      else if (rt[1] > YT - 1e-9) { out.push(tx("lab a", px(0) + 8, tipy + 10, ctp, "start")); }
      else { out.push(tx("lab a", tipx + 4, tipy - 6, ctp, "start")); }
      var ex = px(rx[1]), ey = py(b * rx[1]), xl;               // where the x' axis leaves the window
      if (b * rx[1] > YT - 1e-9) { xl = tx("lab a", ex - 8, ey + 12, it("x") + "′", "end"); }
      else if (b * rx[1] < YB + 1e-9) { xl = tx("lab a", ex + 6, ey - 4, it("x") + "′", "start"); }
      else { xl = tx("lab a", ex, ey + (b < 0 && ey + 14 < H - 4 ? 14 : -8), it("x") + "′", "end"); }
      out.push(xl);
      if (inside(fE[0], fE[1])) { out.push(circ("dot-a", px(fE[0]), py(fE[1]), 2.5)); }
      if (inside(fL[0], fL[1])) { out.push(circ("dot-a", px(fL[0]), py(fL[1]), 2.5)); }
      // the events
      out.push(circ("dot", px(0), py(0), 3.5), tx("lab", px(0) - 7, py(0) + 15, it("O"), "end"));
      out.push(circ("dot", px(EX), py(ECT), 4), tx("lab", px(EX) + 7, py(ECT) + 15, it("E"), "start"));
      out.push(circ("dot", px(LX), py(LCT), 4), tx("lab", px(LX) - 7, py(LCT) - 6, it("L"), "end"));
      // the numbers at the right
      var xr = 336, st = m.say === "once" ? w.once : (m.say === "after" ? w.after : w.before);
      out.push(tx("lab a", xr, 40, b === 0 ? w.rest : w.at + n(b, 2) + it("c"), "start"));
      out.push(tx("lab", xr, 68, it("ct") + "′(" + it("E") + ") = " + n(m.ctpE, 2), "start"));
      out.push(tx("lab", xr, 86, it("x") + "′(" + it("E") + ") = " + n(m.xpE, 2), "start"));
      out.push(tx("lab", xr, 114, it("ct") + "′(" + it("L") + ") = " + n(m.ctpL, 2), "start"));
      out.push(tx("lab", xr, 132, it("x") + "′(" + it("L") + ") = " + n(m.xpL, 2), "start"));
      out.push(tx("lab a", xr, 160, st, "start"));
      out.push(tx("lab a", xr, 178, w.Lafter, "start"));
      return out.join("");
    },
  };
})());
