/* F2, chapter 6, fig:prp-power-rule. The power rule as a slope on log-log axes, computed from a formula, not simulated.
   The reader sets the power p of y = x^p, from -3 to 3, and the relative standard uncertainty u_r(x). (a) y = x^p from
   x = 0.5 to 2 on log axes (base 2, y from 1/8 to 8) is a straight line of slope p through (1, 1); the lines for
   p = 1/2, 1 and 2 of the still picture are drawn dashed behind it. A band of +-u_r(x) about x = 1 goes up to the line
   and across: on the line it is +-|p| u_r(x) of y (eq:prp-power), and the steps of the curve itself are
   (1 + u_r)^p - 1 and 1 - (1 - u_r)^p. (b) The V of u_r(y)/u_r(x) = |p| against p from -3 to 3, with the present p
   marked; for u_r(x) = 1 percent its value is |p| percent, as in panel (b) of the still picture. At p = 2 and
   u_r(x) = 5 percent the figure is the steepest line of panel (a) of figs/F2/f2-06-power-rule.py: +-10 percent. */
phbFigure("power-rule", (function () {
  var W = 400, H = 240;
  var AX0 = 40, AX1 = 190, AY0 = 200, AY1 = 30;      // panel (a): log2 x from -1 to 1, log2 y from -3 to 3
  var BX0 = 236, BX1 = 390, BY0 = 200, BY1 = 30;     // panel (b): p from -3 to 3, |p| from 0 to 3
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
  function AX(lx) { return AX0 + (AX1 - AX0) * (lx + 1) / 2; }                 // lx = log2 x
  function AY(ly) { return AY0 - (AY0 - AY1) * (Math.max(-3, Math.min(3, ly)) + 3) / 6; }  // ly = log2 y
  function BX(p) { return BX0 + (BX1 - BX0) * (p + 3) / 6; }
  function BY(q) { return BY0 - (BY0 - BY1) * q / 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = Math.max(-3, Math.min(3, v.p)), ur = Math.max(0, v.ur), r = ur / 100;
      return {
        p: p, ur: ur, ury: Math.abs(p) * ur,
        hi: 100 * Math.abs(Math.pow(1 + r, p) - 1), lo: 100 * Math.abs(1 - Math.pow(1 - r, p)),
        say: ur === 0 ? "none" : p === 0 ? "flat" : p > 0 ? "up" : "down",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = m.p, r = m.ur / 100;
      // (a) the axes, with ticks at powers of 2
      out.push(tx("lab", 8, 16, "(a) " + it("y") + " = " + it("x") + '<tspan class="sup" dy="-4">' + it("p") +
        '</tspan><tspan dy="4">' + (vi ? ", trục logarit" : ", log axes") + "</tspan>", "start"));
      out.push(ln("axis", AX0, AY0, AX1, AY0), ln("axis", AX0, AY0, AX0, AY1));
      [[-1, t.num(0.5, 1)], [0, "1"], [1, "2"]].forEach(function (k) {
        out.push(ln("tick", AX(k[0]), AY0, AX(k[0]), AY0 + 4), tx("num", AX(k[0]), AY0 + 15, k[1]));
      });
      [[-3, "1/8"], [-2, "1/4"], [-1, "1/2"], [0, "1"], [1, "2"], [2, "4"], [3, "8"]].forEach(function (k) {
        out.push(ln("tick", AX0 - 4, AY(k[0]), AX0, AY(k[0])),
          tx("num", AX0 - 6, AY(k[0]) + 3.5, k[1], "end"));
      });
      out.push(tx("lab", AX1, AY0 + 30, it("x"), "end"));
      // the three lines of the still picture, dashed, and the present line in the accent
      [0.5, 1, 2].forEach(function (q) { out.push(ln("ref", AX(-1), AY(-q), AX(1), AY(q))); });
      // the line runs from x = 0.5 to 2, cut where it leaves y = 1/8 .. 8
      var la = Math.max(-1, p !== 0 ? -3 / Math.abs(p) : -1), lb = -la;
      out.push(ln("path", AX(la), AY(p * la), AX(lb), AY(p * lb)));
      out.push(tx("lab a", AX(lb) + (p >= 0 ? -2 : 2), AY(p * lb) + (p >= 0 ? -6 : 14),
        it("p") + " = " + t.num(p, 2), "end"));
      if (r > 0) {
        // the band of x about 1, up to the line and across: the band of y on the line
        var x1 = Math.log2(1 - r), x2 = Math.log2(1 + r);
        out.push(rect("fill-soft", AX(x1), AY0 - 5, AX(x2) - AX(x1), 5));
        var y1 = p * x1, y2 = p * x2, ya = Math.min(y1, y2), yb = Math.max(y1, y2);
        out.push(rect("fill-soft", AX0 + 1, AY(yb), 7, AY(ya) - AY(yb)));
        out.push(ln("muted", AX(x1), AY0, AX(x1), AY(y1)), ln("muted", AX(x2), AY0, AX(x2), AY(y2)));
        out.push(ln("muted", AX(x1), AY(y1), AX0, AY(y1)), ln("muted", AX(x2), AY(y2), AX0, AY(y2)));
      }
      out.push(tx("num", AX0 + 6, AY1 + 22, it("u") + '<tspan class="sub" dy="2">r</tspan><tspan dy="-2">(' +
        it("y") + ") = " + t.num(m.ury, 2) + " %</tspan>", "start"));
      // (b) the V of |p| against p, in units of u_r(x)
      out.push(tx("lab", BX0 - 22, 16, "(b) " + it("u") + '<tspan class="sub" dy="2">r</tspan><tspan dy="-2">(' +
        it("y") + ") / " + it("u") + '</tspan><tspan class="sub" dy="2">r</tspan><tspan dy="-2">(' + it("x") +
        ")</tspan>", "start"));
      out.push(ln("axis", BX0, BY0, BX1, BY0), ln("axis", BX(0), BY0, BX(0), BY1));
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (q) {
        out.push(ln("tick", BX(q), BY0, BX(q), BY0 + 4), tx("num", BX(q), BY0 + 15, t.num(q, 0)));
      });
      [1, 2, 3].forEach(function (q) {
        out.push(ln("grid", BX0, BY(q), BX1, BY(q)), tx("num", BX0 - 4, BY(q) + 3.5, t.num(q, 0), "end"));
      });
      out.push('<polyline class="line" points="' + f(BX(-3)) + "," + f(BY(3)) + " " + f(BX(0)) + "," + f(BY(0)) + " " +
        f(BX(3)) + "," + f(BY(3)) + '"/>');
      out.push(ln("muted", BX(p), BY0, BX(p), BY(Math.abs(p))));
      out.push('<circle class="dot-a" cx="' + f(BX(p)) + '" cy="' + f(BY(Math.abs(p))) + '" r="3.5"/>');
      out.push(tx("lab", BX1, BY0 + 30, it("p"), "end"));
      return out.join("");
    },
  };
})());
