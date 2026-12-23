/* F1, chapter 6, fig:smy-walk-run. The speed of the change from a walk to a run against the acceleration of
   gravity, as figs/F1/f1-06-walk-run.py: g from 0 to 10 m/s^2 across and v from 0 to 3.2 m/s up, the curve
   v = sqrt(Fr g L) for Fr = 0.5 (accent) and for Fr = 1 (dashed), the means of the nine people of Kram, Domingo and
   Ferris (1997) in simulated gravity (dots) and the mean of the eight people of De Witt and colleagues (2014) in the
   gravity of the Moon, with a bar of one standard deviation (hollow dot), from figs/F1/_f1_06.py. The reader sets g
   and the length L of the leg. The two curves are drawn for that L, and a ring moves along the curve of Fr = 0.5 to
   the g of the reader, with a smaller ring on the curve of Fr = 1 while it is in the frame. At the upper left the walker is a pendulum upside
   down, as fig:smy-walk-pendulum: the leg of length L, 50 px/m, the arc of the hip and an arrow of the speed at
   Fr = 0.5, 12 px for 1 m/s. The model gives v at Fr = 0.5 and at Fr = 1 (eq:smy-walk-limit) and g over the 9.81
   m/s^2 of the tests. At the start values, g = 9.81 m/s^2 and L = 0.89 m, the graph is the still picture with the
   ring at 2.09 m/s. */
phbFigure("smy-walk-run", (function () {
  var W = 340, H = 236, PX0 = 40, PX1 = 290, PYT = 20, PYB = 198, GX = 10, VY = 3.2, G_KRAM = 9.81;
  // the fraction of 9.81 m/s^2 and the mean speed (m/s) of the change, Kram, Domingo and Ferris (1997), Table 1
  var KRAM = [[1.0, 1.98], [0.8, 1.84], [0.6, 1.65], [0.5, 1.55], [0.4, 1.39], [0.2, 1.18], [0.1, 0.97]];
  var G_MOON = 1.62, DEWITT_V = 1.42, DEWITT_SD = 0.24;
  var FX = 92, FY = 84, U = 50, AMP = 25 * Math.PI / 180, VPX = 12;

  function f(x) { return Number(x).toFixed(2); }
  function X(g) { return PX0 + (PX1 - PX0) * g / GX; }
  function Y(v) { return PYB - (PYB - PYT) * v / VY; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function circle(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y, x2) {
    var h = Math.min(5, x2 - x1), bx = x2 - h;
    return ln(c, x1, y, bx, y) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y) + " " + f(bx) + "," +
      f(y - 2.6) + " " + f(bx) + "," + f(y + 2.6) + '"/>';
  }
  function speed(fr, g, L) { return Math.sqrt(fr * g * L); }
  // the curve of one Fr for the leg L, up to the top of the frame, and the point where it ends
  function curve(fr, L) {
    var gEnd = Math.min(GX, VY * VY / (fr * L)), pts = [];
    for (var i = 0; i <= 80; i++) {
      var g = gEnd * i / 80;
      pts.push(f(X(g)) + "," + f(Y(speed(fr, g, L))));
    }
    return { pts: pts.join(" "), x: X(gEnd), y: Y(speed(fr, gEnd, L)) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { v: speed(0.5, v.g, v.L), v1: speed(1, v.g, v.L), gr: v.g / G_KRAM,
        say: v.g < 0.4 * G_KRAM - 1e-9 ? "low" : "kram" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 2, 4, 6, 8, 10].forEach(function (g) {
        out.push(ln("grid", X(g), PYT, X(g), PYB), tx("num", X(g), PYB + 14, t.num(g, 0)));
      });
      [0, 1, 2, 3].forEach(function (s) {
        out.push(ln("grid", PX0, Y(s), PX1, Y(s)), tx("num", PX0 - 4, Y(s) + 3.5, t.num(s, 0), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 8, it("v") + " (m/s)", "start"));
      out.push(tx("lab", PX1, PYB + 30, it("g") + " (m/s" + sup("2") + ")", "end"));
      // the two curves for the leg of the reader
      var c1 = curve(1, v.L), c5 = curve(0.5, v.L);
      out.push('<polyline class="alt" points="' + c1.pts + '"/>');
      out.push('<polyline class="path" style="stroke-width:1.2" points="' + c5.pts + '"/>');
      out.push(tx("lab", c1.x + 5, c1.y + 4, "Fr = " + t.num(1, 0), "start"));
      out.push(tx("lab a", c5.x + 5, c5.y + 4, "Fr = " + t.num(0.5, 1), "start"));
      // the readings of the tests
      KRAM.forEach(function (p) { out.push(circle("dot", X(p[0] * G_KRAM), Y(p[1]), 2.6)); });
      out.push(ln("line", X(G_MOON), Y(DEWITT_V - DEWITT_SD), X(G_MOON), Y(DEWITT_V + DEWITT_SD), ' style="stroke-width:1"'));
      out.push('<circle class="body" style="stroke-width:1" cx="' + f(X(G_MOON)) + '" cy="' + f(Y(DEWITT_V)) + '" r="2.8"/>');
      out.push(tx("lab", X(G_MOON), Y(DEWITT_V + DEWITT_SD) - 5, en ? "Moon" : "Mặt Trăng"));
      // the walker: a pendulum upside down on the foot
      var r = U * v.L, hy = FY - r, arc = [];
      for (var i = 0; i <= 20; i++) {
        var a = -AMP + 2 * AMP * i / 20;
        arc.push(f(FX + r * Math.sin(a)) + "," + f(FY - r * Math.cos(a)));
      }
      out.push(ln("line", FX - 16, FY, FX + 16, FY, ' style="stroke-width:1"'));
      out.push('<polyline class="ref" points="' + arc.join(" ") + '"/>');
      out.push(ln("line", FX, FY, FX, hy), '<circle class="body" cx="' + f(FX) + '" cy="' + f(hy) + '" r="4"/>');
      out.push(arrow("force", FX + 6, hy, FX + 6 + VPX * m.v));
      out.push(tx("lab", FX - 5, FY - r / 2 + 4, it("L"), "end"));
      // the gravity of the reader on the curves
      out.push(ln("muted", X(v.g), Y(m.v), X(v.g), Y(Math.min(m.v1, VY)), ' stroke-dasharray="1.2 2.4" stroke-linecap="round"'));
      if (m.v1 <= VY) out.push(circle("muted", X(v.g), Y(m.v1), 3));
      out.push('<circle class="path" cx="' + f(X(v.g)) + '" cy="' + f(Y(m.v)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
