/* F2, chapter 6, fig:prp-tangent. The rule of one input as a tangent line, computed from a formula, not simulated.
   The reader picks one of four functions, y = x^2, sqrt x, 1/x or tan x (x in radians), and sets x and u(x). A band of
   half-width u(x) on the x axis goes up to the tangent at x and across to the y axis, where it is the band
   +-|f'(x)| u(x) of eq:prp-one-input (accent). The same band goes up to the curve and across, where it is the band from
   f(x - u) to f(x + u) (grey). The two steps of the curve, |f(x + u) - y| and |y - f(x - u)|, are compared with the
   tangent by the test of sec:prp-nonlinear: within 10 percent the rule holds. The axes are fixed for each function,
   and the band is cut where it would leave them (x - u >= 0.1, and x + u <= 1.52 rad for tan x). At y = x^2, x = 1
   and u = 0.25 the figure is panel (a) of the still picture figs/F2/f2-06-tangent.py: y = 1 with u(y) = 0.5, and the
   curve gives +0.5625 and -0.4375. */
phbFigure("tangent-line", (function () {
  var W = 360, H = 262, X0 = 46, X1 = 344, Y0 = 222, Y1 = 30;
  // each function: f, its slope, the largest x, the drawn ranges of x and y, their ticks, and its name
  var FN = [
    { f: function (x) { return x * x; }, d: function (x) { return 2 * x; }, xhi: 3, umax: null,
      xs: 3.5, ys: 12.25, xt: [0, 1, 2, 3], yt: [0, 4, 8, 12], name: "x²" },
    { f: Math.sqrt, d: function (x) { return 0.5 / Math.sqrt(x); }, xhi: 3, umax: null,
      xs: 3.5, ys: 2, xt: [0, 1, 2, 3], yt: [0, 0.5, 1, 1.5, 2], name: "√x" },
    { f: function (x) { return 1 / x; }, d: function (x) { return -1 / (x * x); }, xhi: 3, umax: null,
      xs: 3.5, ys: 10, xt: [0, 1, 2, 3], yt: [0, 2, 4, 6, 8, 10], name: "1/x" },
    { f: Math.tan, d: function (x) { var c = Math.cos(x); return 1 / (c * c); }, xhi: 1.45, umax: 1.52,
      xs: 1.6, ys: 20, xt: [0, 0.5, 1, 1.5], yt: [0, 5, 10, 15, 20], name: "tan x" },
  ];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(Math.max(0, w)) + '" height="' +
      f(Math.max(0, h)) + '"/>';
  }
  function pick(v) { return FN[Math.max(0, Math.min(3, Math.round(v.fn)))]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = pick(v);
      var xx = Math.max(0.2, Math.min(F.xhi, v.x)), uu = Math.max(0, v.u);
      uu = Math.min(uu, xx - 0.1);                       // x - u stays at 0.1 or more
      if (F.umax !== null) uu = Math.min(uu, F.umax - xx); // tan: x + u stays below 1.52 rad
      var cut = xx !== v.x || uu !== Math.max(0, v.u);
      var y = F.f(xx), uy = Math.abs(F.d(xx)) * uu;
      var up = Math.abs(F.f(xx + uu) - y), dn = Math.abs(y - F.f(xx - uu));
      var dev = uy > 0 ? 100 * Math.max(Math.abs(up - uy), Math.abs(dn - uy)) / uy : 0;
      return {
        xx: xx, uu: uu, y: y, uy: uy, up: up, dn: dn, dev: dev,
        say: cut ? "cut" : uu === 0 ? "zero" : dev <= 10 ? "agree" : "differ",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", F = pick(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(x) { return X0 + (X1 - X0) * x / F.xs; }
      function Y(y) { return Math.max(Y1 - 6, Math.min(Y0, Y0 - (Y0 - Y1) * y / F.ys)); }
      // the axes and their ticks
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      F.xt.forEach(function (x) { out.push(ln("tick", X(x), Y0, X(x), Y0 + 4), tx("num", X(x), Y0 + 15, t.num(x, x % 1 ? 1 : 0))); });
      F.yt.forEach(function (y) { out.push(ln("tick", X0 - 4, Y(y), X0, Y(y)), tx("num", X0 - 20, Y(y) + 3.5, t.num(y, y % 1 ? 1 : 0), "end")); });
      out.push(tx("lab", X1, Y0 + 30, it("x") + (F.name === "tan x" ? " (rad)" : ""), "end"));
      out.push(tx("lab", 8, 16, it("y") + " = " + (F.name === "√x" ? "√" + it("x") : F.name === "1/x" ? "1/" + it("x") :
        F.name === "tan x" ? "tan " + it("x") : it("x") + "²"), "start"));
      var x = m.xx, u = m.uu, y = m.y, s = F.d(x);
      // the band of x on the axis, and its edges going up
      out.push(rect("fill-soft", X(x - u), Y0 - 5, X(x + u) - X(x - u), 5));
      // the band from the curve (grey) and from the tangent (accent), as two strips beside the y axis
      var c1 = F.f(x - u), c2 = F.f(x + u), lo = Math.min(c1, c2), hi = Math.max(c1, c2);
      out.push(rect("fill-grid", X0 - 14, Y(hi), 6, Y(lo) - Y(hi)));
      out.push(rect("fill-soft", X0 - 7, Y(y + m.uy), 7, Y(y - m.uy) - Y(y + m.uy)));
      // the curve
      var pts = [], a = F.name === "1/x" ? 1 / F.ys : 0, n = 160;
      for (var i = 0; i <= n; i++) {
        var q = a + (F.xs - a) * i / n;
        if (F.name === "tan x" && Math.tan(q) > F.ys) break;
        if (F.name === "x²" && q * q > F.ys) break;
        pts.push(f(X(q)) + "," + f(Y(F.f(q))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      // the tangent at x, over the band and a little beyond
      var w = Math.max(2 * u, 0.15 * F.xs), ta = Math.max(0, x - w), tb = Math.min(F.xs, x + w);
      out.push(ln("path", X(ta), Y(y + s * (ta - x)), X(tb), Y(y + s * (tb - x))));
      if (u > 0) {
        // up to the tangent and across (accent, dashed through the class ref), up to the curve and across (grey)
        [-1, 1].forEach(function (k) {
          var xe = x + k * u, yt = y + s * k * u, yc = F.f(xe);
          out.push(ln("ref", X(xe), Y0, X(xe), Y(Math.max(yt, yc))));
          out.push(ln("muted", X(xe), Y(yc), X0 - 8, Y(yc)));
          out.push(ln("alt", X(xe), Y(yt), X0, Y(yt)));
        });
      }
      out.push('<circle class="dot-a" cx="' + f(X(x)) + '" cy="' + f(Y(y)) + '" r="3"/>');
      // the legend and the numbers, top right
      var LX = 196;
      out.push(rect("fill-soft", LX, 26, 10, 9), tx("num", LX + 14, 34, (vi ? "tiếp tuyến: ±" : "tangent: ±") +
        t.num(m.uy, 3), "start"));
      out.push(rect("fill-grid", LX, 42, 10, 9), tx("num", LX + 14, 50, (vi ? "đường cong: +" : "curve: +") +
        t.num(F.d(x) >= 0 ? m.up : m.dn, 3) + ", −" + t.num(F.d(x) >= 0 ? m.dn : m.up, 3), "start"));
      out.push(tx("num", LX, 66, it("y") + " = " + t.num(y, 3) + (vi ? ", độ lệch " : ", difference ") +
        t.num(m.dev, 1) + " %", "start"));
      return out.join("");
    },
  };
})());
