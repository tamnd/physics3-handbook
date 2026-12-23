/* M2, chapter 6, fig:weq-characteristics. The characteristics of the wave equation, x - vt = const and x + vt = const,
   for v = 1 m/s, as thin grey lines 0.6 m apart in the window -3 m < x < 3 m, 0 < t < 2.2 s. (a) The domain of
   dependence of the point (x0, t0): the triangle down to the interval from x0 - vt0 to x0 + vt0 (@eq:weq-dalembert).
   (b) The range of influence of the piece from x1 - 0.3 m to x1 + 0.3 m: the wedge between the lines that leave its
   ends. The point of (a) is drawn in (b) as well; it is in the wedge when the piece meets the interval, and the
   piece is first felt at x0 at the time (|x0 - x1| - 0.3 m)/v. The shaded areas are cut at the edges of the window.
   At the start values the picture is the still one, figs/M2/m2-06-characteristics.py. The names of the two ends go
   under the axis, as one name x0 ± vt0 when the two would touch. */
phbFigure("weq-characteristics", (function () {
  var D = 0.3, XL = -3, XR = 3, TT = 2.2;
  var W = 340, H = 200, PW = 136, PH = 108, AX = 20, BX = 186, YB = 142;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s, i) {
    return '<tspan class="it">' + s + "</tspan>" + (i ? '<tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>' : "");
  }
  // a polygon of (x, t) points cut to XL <= x <= XR (Sutherland and Hodgman, two edges)
  function clip(poly) {
    [[XL, 1], [XR, -1]].forEach(function (e) {
      var out = [], k;
      for (k = 0; k < poly.length; k++) {
        var a = poly[k], b = poly[(k + 1) % poly.length];
        var ia = (a[0] - e[0]) * e[1] >= 0, ib = (b[0] - e[0]) * e[1] >= 0;
        if (ia) out.push(a);
        if (ia !== ib) {
          var u = (e[0] - a[0]) / (b[0] - a[0]);
          out.push([e[0], a[1] + u * (b[1] - a[1])]);
        }
      }
      poly = out;
    });
    return poly;
  }
  function panel(x0) {
    var P = {};
    P.X = function (x) { return x0 + PW * (x - XL) / (XR - XL); };
    P.Y = function (tt) { return YB - PH * tt / TT; };
    P.poly = function (c, pts) {
      pts = clip(pts);
      return pts.length < 3 ? "" : '<polygon class="' + c + '" points="' + pts.map(function (p) {
        return f(P.X(p[0])) + "," + f(P.Y(p[1]));
      }).join(" ") + '"/>';
    };
    // a segment of a line in (x, t), cut to the window
    P.seg = function (c, xa, ta, xb, tb) {
      var lo = Math.max(XL, Math.min(xa, xb)), hi = Math.min(XR, Math.max(xa, xb));
      if (hi < lo) return "";
      function at(x) { return ta + (tb - ta) * (x - xa) / (xb - xa); }
      var p = xa === xb ? [xa, ta, xb, tb] : [lo, at(lo), hi, at(hi)];
      return ln(c, P.X(p[0]), P.Y(p[1]), P.X(p[2]), P.Y(p[3]));
    };
    P.frame = function (out) {
      var s, sg;
      for (s = -6; s <= 6.001; s += 0.6) {
        for (sg = -1; sg <= 1; sg += 2) {
          var ta = Math.max(0, Math.min((XL - s) / sg, (XR - s) / sg)), tb = Math.min(TT, Math.max((XL - s) / sg, (XR - s) / sg));
          if (tb > ta) out.push(ln("grid", P.X(s + sg * ta), P.Y(ta), P.X(s + sg * tb), P.Y(tb)));
        }
      }
      out.push(ln("axis", P.X(XL), YB, P.X(XR) + 6, YB), ln("axis", P.X(XL), YB, P.X(XL), P.Y(TT) - 6));
      out.push(tx("lab", P.X(XR) + 4, YB - 4, it("x"), "start"), tx("lab", P.X(XL) + 5, P.Y(TT) - 4, it("t"), "start"));
    };
    return P;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var reach = Math.max(0, Math.abs(v.x0 - v.x1) - D);
      return { lo: v.x0 - v.t0, hi: v.x0 + v.t0, reach: reach, say: reach <= v.t0 + 1e-9 ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = panel(AX), b = panel(BX), x0 = v.x0, t0 = v.t0, x1 = v.x1;
      var pt = it("x", "0") + ", " + it("t", "0");
      out.push(tx("num", W - 4, 12, it("v") + " = 1 m/s", "end"));
      // (a) the point and its interval
      a.frame(out);
      out.push(a.poly("fill-soft", [[x0, t0], [x0 - t0, 0], [x0 + t0, 0]]));
      out.push(a.seg("path", x0, t0, x0 - t0, 0), a.seg("path", x0, t0, x0 + t0, 0), a.seg("path", m.lo, 0, m.hi, 0));
      out.push('<circle class="dot-a" cx="' + f(a.X(x0)) + '" cy="' + f(a.Y(t0)) + '" r="2.8"/>');
      out.push(tx("lab", a.X(x0), a.Y(t0) - 9, "(" + pt + ")"));
      // the names of the ends under the axis, kept in the panel; one name x0 ± vt0 when they would touch
      var cl = Math.max(AX + 20, Math.min(AX + PW - 16, a.X(Math.max(XL, m.lo)))), cr = Math.max(AX + 20, Math.min(AX + PW - 14, a.X(Math.min(XR, m.hi))));
      if (cr - cl < 52) {
        out.push(tx("lab", (cl + cr) / 2, YB + 14, it("x", "0") + " ± " + it("vt", "0")));
      } else {
        out.push(tx("lab", cl, YB + 14, it("x", "0") + " − " + it("vt", "0")));
        out.push(tx("lab", cr, YB + 14, it("x", "0") + " + " + it("vt", "0")));
      }
      out.push(tx("lab", AX + PW / 2, YB + 50, t.lang === "vi" ? "(a) một điểm phụ thuộc vào đâu" : "(a) what a point depends on"));
      // (b) the piece and its wedge, with the point of (a)
      b.frame(out);
      out.push(b.poly("fill-soft", [[x1 - D, 0], [x1 + D, 0], [x1 + D + TT, TT], [x1 - D - TT, TT]]));
      out.push(b.seg("path", x1 - D, 0, x1 - D - TT, TT), b.seg("path", x1 + D, 0, x1 + D + TT, TT), b.seg("path", x1 - D, 0, x1 + D, 0));
      out.push('<circle class="dot" cx="' + f(b.X(x0)) + '" cy="' + f(b.Y(t0)) + '" r="2.4"/>');
      out.push(tx("lab", b.X(x0), b.Y(t0) - 9, "(" + pt + ")"));
      out.push(tx("lab", b.X(x1), YB + 14, it("x", "1")));
      out.push(tx("lab", BX + PW / 2, YB + 50, t.lang === "vi" ? "(b) một đoạn dây tác động tới đâu" : "(b) what a piece reaches"));
      return out.join("");
    },
  };
})());
