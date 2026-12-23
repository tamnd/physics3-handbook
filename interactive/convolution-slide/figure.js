/* F4, chapter 3, fig:ftr-convolution. Two rectangles of length tau = 1 and height 1 convolved. (a) The rectangle on
   |t| < 1/2 (ink) and a copy shifted by the t that the reader sets (accent); their overlap (shaded) has the area
   max(0, 1 - |t|). (b) The convolution, the overlap against the shift: the triangle 1 - |t| on |t| < 1 (ink), the
   part already swept from the left (accent) and the point for the shift (dot). At the start, t = 0.4 tau, the figure is
   panels (a) and (b) of the still picture figs/F4/f4-03-convolution.py, with the overlap 0.6 tau. Panel (c) of
   the still picture, the transforms, does not depend on the shift and is left out. Computed from a formula. */
phbFigure("convolution-slide", (function () {
  var W = 400, H = 200;
  var AX0 = 30, AX1 = 194, BX0 = 230, BX1 = 392, Y0 = 166, Y1 = 26, YM = 1.3;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function AX(x) { return AX0 + (AX1 - AX0) * (x + 2) / 4; }
  function BX(x) { return BX0 + (BX1 - BX0) * (x + 1.6) / 3.2; }
  function Y(y) { return Y0 - (Y0 - Y1) * y / YM; }
  function tri(s) { return Math.max(0, 1 - Math.abs(s)); }
  function shift(v) { return Math.max(-1.5, Math.min(1.5, v.shift)); }
  function rect(X, c, x0) {
    return poly(c, [[X(-2), Y(0)], [X(x0 - 0.5), Y(0)], [X(x0 - 0.5), Y(1)], [X(x0 + 0.5), Y(1)], [X(x0 + 0.5), Y(0)],
      [X(2), Y(0)]]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shift(v), a = tri(s);
      return { shift: s, area: a, say: a > 0 ? "overlap" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = m.shift, lo = Math.max(-0.5, s - 0.5), hi = Math.min(0.5, s + 0.5), swept = [], whole = [], i, x;
      // panel (a): the rectangle, the shifted copy and their overlap
      if (hi > lo) {
        out.push('<rect class="fill-soft" x="' + f(AX(lo)) + '" y="' + f(Y(1)) + '" width="' + f(AX(hi) - AX(lo)) +
          '" height="' + f(Y(0) - Y(1)) + '"/>');
      }
      out.push(ln("axis", AX0, Y0, AX1, Y0), ln("axis", AX0, Y0, AX0, Y1 - 6));
      [-2, -1, 0, 1, 2].forEach(function (k) {
        out.push(ln("tick", AX(k), Y0, AX(k), Y0 + 4), tx("num", AX(k), Y0 + 14, t.num(k, 0)));
      });
      out.push(ln("tick", AX0 - 3, Y(1), AX0, Y(1)), tx("num", AX0 - 5, Y(1) + 3, t.num(1, 0), "end"));
      out.push(rect(AX, "line", 0), rect(AX, "path", s));
      out.push(tx("num", AX1, Y0 + 28, it("t") + "/" + it("τ"), "end"));
      out.push(tx("lab a", AX1, Y1 - 6, (vi ? "độ dịch " : "shift ") + it("t") + " = " + t.num(s, 2) + it("τ"),
        "end"));
      // panel (b): the triangle, the part swept so far and the point for the shift
      for (i = 0; i <= 64; i++) {
        x = -1.6 + 3.2 * i / 64;
        whole.push([BX(x), Y(tri(x))]);
        if (x < s) swept.push([BX(x), Y(tri(x))]);
      }
      swept.push([BX(s), Y(tri(s))]);
      out.push(ln("axis", BX0, Y0, BX1, Y0), ln("axis", BX0, Y0, BX0, Y1 - 6));
      [-1, 0, 1].forEach(function (k) {
        out.push(ln("tick", BX(k), Y0, BX(k), Y0 + 4), tx("num", BX(k), Y0 + 14, t.num(k, 0)));
      });
      out.push(ln("tick", BX0 - 3, Y(1), BX0, Y(1)), tx("num", BX0 - 5, Y(1) + 3, it("τ"), "end"));
      out.push(poly("line", whole), poly("path", swept));
      out.push('<circle class="dot-a" cx="' + f(BX(s)) + '" cy="' + f(Y(tri(s))) + '" r="3"/>');
      out.push(tx("lab", BX0 + 6, Y1 - 6, vi ? "phần chồng nhau" : "overlap", "start"));
      out.push(tx("num", BX1, Y0 + 28, it("t") + "/" + it("τ"), "end"));
      return out.join("");
    },
  };
})());
