/* F4, chapter 4, fig:dlt-narrow-pulses. The Gaussian pulse delta_eps(x) = exp(-x^2/2 eps^2)/(eps sqrt(2 pi)) of
   eq:dlt-families, with the area 1 for every eps, and its running area from -infinity to x (a trapezoid sum on the
   drawing grid), against x from -3 to 3. The muted curves are the pulse and the area for eps = 1, the widest of the
   still picture figs/F4/f4-04-narrow-pulses.py; the dashed curve is cos x, and the dashed step is Theta(x). The
   integral of the pulse against cos x is exp(-eps^2/2), which tends to cos 0 = 1 as eps shrinks. */
phbFigure("narrow-pulses", (function () {
  var W = 400, H = 220, N = 601;
  var AX0 = 34, AX1 = 190, BX0 = 236, BX1 = 392, Y0 = 186, Y1 = 22;
  var AY0 = -1, AY1 = 4.2, BY1 = 1.15;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function AX(x) { return AX0 + (AX1 - AX0) * (x + 3) / 6; }
  function AY(y) { return Y0 - (Y0 - Y1) * (Math.min(AY1, y) - AY0) / (AY1 - AY0); }
  function BX(x) { return BX0 + (BX1 - BX0) * (x + 3) / 6; }
  function BY(y) { return Y0 - (Y0 - Y1) * y / BY1; }
  function pulse(x, e) { return Math.exp(-x * x / (2 * e * e)) / (e * Math.sqrt(2 * Math.PI)); }
  function curves(e) {
    var a = [], b = [], s = 0, i, x, y, py = 0;
    for (i = 0; i < N; i++) {
      x = -3 + 6 * i / (N - 1);
      y = pulse(x, e);
      if (i) s += 0.5 * (y + py) * 6 / (N - 1);
      py = y;
      a.push([AX(x), AY(y)]);
      b.push([BX(x), BY(s)]);
    }
    return { a: a, b: b };
  }
  var REF = curves(1);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = Math.max(0.1, Math.min(1, v.eps));
      return { eps: e, peak: 1 / (e * Math.sqrt(2 * Math.PI)), cosint: Math.exp(-e * e / 2),
               say: e <= 0.2 ? "narrow" : "wide" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var c = curves(m.eps), cs = [], i, x;
      // panel (a): the pulse, the pulse for eps = 1 and cos x
      out.push(ln("grid", AX0, AY(0), AX1, AY(0)));
      out.push(ln("axis", AX0, Y0, AX1, Y0), ln("axis", AX(0), Y0, AX(0), Y1 - 6));
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (k) {
        out.push(ln("tick", AX(k), Y0, AX(k), Y0 + 4), tx("num", AX(k), Y0 + 14, t.num(k, 0)));
      });
      [1, 2, 3, 4].forEach(function (k) {
        out.push(ln("tick", AX(0) - 3, AY(k), AX(0), AY(k)), tx("num", AX(0) - 5, AY(k) + 3, t.num(k, 0), "end"));
      });
      for (i = 0; i <= 120; i++) { x = -3 + 6 * i / 120; cs.push([AX(x), AY(Math.cos(x))]); }
      out.push(poly("alt", cs), poly("muted", REF.a), poly("path", c.a));
      out.push(tx("lab", AX(0) + 6, Y1 - 4, it("δ") + sb(it("ε")), "start"));
      out.push(tx("lab", AX(2.1), AY(Math.cos(2.1)) + 16, "cos " + it("x")));
      out.push(tx("num", AX1, Y0 + 28, it("x"), "end"));
      // panel (b): the running areas and the step
      out.push(ln("axis", BX0, Y0, BX1, Y0), ln("axis", BX(0), Y0, BX(0), Y1 - 6));
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (k) {
        out.push(ln("tick", BX(k), Y0, BX(k), Y0 + 4), tx("num", BX(k), Y0 + 14, t.num(k, 0)));
      });
      [0.5, 1].forEach(function (k) {
        out.push(ln("tick", BX(0) - 3, BY(k), BX(0), BY(k)), tx("num", BX(0) - 5, BY(k) + 3, t.num(k, 1), "end"));
      });
      out.push('<polyline class="ref" points="' + f(BX(-3)) + "," + f(BY(0)) + " " + f(BX(0)) + "," + f(BY(0)) + " " +
        f(BX(0)) + "," + f(BY(1)) + " " + f(BX(3)) + "," + f(BY(1)) + '"/>');
      out.push(poly("muted", REF.b), poly("path", c.b));
      out.push(tx("lab", BX(0) + 6, Y1 - 4, vi ? "diện tích" : "area", "start"));
      out.push(tx("num", BX1, Y0 + 28, it("x"), "end"));
      out.push(tx("lab a", AX1, Y1 + 10, it("ε") + " = " + t.num(m.eps, 3), "end"));
      return out.join("");
    },
  };
})());
