/* R1, chapter 7, fig:fvc-hyperbola. The four-velocity divided by c of a body that moves along x at the speed u, with
   U^1/c across and U^0/c up, on one scale, as figs/R1/r1-07-hyperbola.py. The arrow runs from the origin to
   (beta gamma, gamma) (eq:fvc-u-components); its tip slides up the hyperbola (U^0/c)^2 - (U^1/c)^2 = 1
   (eq:fvc-u-norm) toward the dashed ray of light, which it never reaches. The norm stays 1 at every speed. The start
   value is 0.6c, with the tip at (0.75, 1.25). */
phbFigure("fvc-hyperbola", (function () {
  var W = 460, H = 250;
  var X0 = 50, Y0 = 212, K = 48;                             // the origin in px, and px per unit of U/c
  var XM = 3.3, YM = 3.45;                                   // the ends of the diagram in units of U/c
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // an arrow from (x1, y1) to (x2, y2) in px with a head of 7 px; the line in the class c, the head in h
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function px(x) { return X0 + K * x; }
  function py(y) { return Y0 - K * y; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), bg = b * g;
      var say = b === 0 ? "rest" : (b >= 0.9 - 1e-9 ? "fast" : "move");
      return { u: b, gamma: g, bg: bg, norm: g * g - bg * bg, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the ray of light U^0 = U^1, and the hyperbola of norm 1 from (0, 1) to the top of the diagram
      out.push(ln("ref", px(0), py(0), px(XM), py(XM)));
      var pts = [], s;
      for (k = 0; k <= 80; k++) {
        s = Math.asinh(Math.sqrt(YM * YM - 1)) * k / 80;
        pts.push(f(px(Math.sinh(s))) + "," + f(py(Math.cosh(s))));
      }
      out.push('<polyline class="line" fill="none" points="' + pts.join(" ") + '"/>');
      // the axes, with their names and ticks
      var xe = px(XM) + 16, ye = py(YM) - 14;
      out.push(arrow("axis", "fill-ink", X0 - 8, Y0, xe, Y0), arrow("axis", "fill-ink", X0, Y0 + 8, X0, ye));
      out.push(tx("lab", xe + 5, Y0 + 4, it("U") + "¹/" + it("c"), "start"));
      out.push(tx("lab", X0 + 7, ye + 8, it("U") + "⁰/" + it("c"), "start"));
      for (k = 1; k <= 3; k++) {
        out.push(ln("tick", px(k), Y0, px(k), Y0 + 4), tx("num", px(k), Y0 + 15, n(k, 0)));
        out.push(ln("tick", X0 - 4, py(k), X0, py(k)), tx("num", X0 - 7, py(k) + 3.5, n(k, 0), "end"));
      }
      // the four-velocity, and its name above the hyperbola to the right of the tip
      var tx0 = px(m.bg), ty0 = py(m.gamma), ue = m.bg + 28 / K, rise = K * (Math.sqrt(1 + ue * ue) - m.gamma);
      out.push(arrow("path", "fill-a", X0, Y0, tx0, ty0));
      out.push(tx("lab a", tx0 + 6, ty0 - rise - 5, it("U") + "/" + it("c"), "start"));
      // the numbers at the right
      var xr = 290, y = 40;
      var rows = [
        ["lab a", it("u") + " = " + n(m.u, 2) + it("c")],
        ["lab", it("γ") + " = " + n(m.gamma, 3)],
        null,
        ["lab", it("U") + "⁰/" + it("c") + " = " + it("γ") + " = " + n(m.gamma, 3)],
        ["lab", it("U") + "¹/" + it("c") + " = " + it("βγ") + " = " + n(m.bg, 3)],
        null,
        ["lab a", "(" + it("U") + "⁰/" + it("c") + ")² − (" + it("U") + "¹/" + it("c") + ")² = " + n(m.norm, 3)],
      ];
      rows.forEach(function (r) {
        y += r ? 18 : 8;
        if (r) { out.push(tx(r[0], xr, y, r[1], "start")); }
      });
      return out.join("");
    },
  };
})());
