/* F1, chapter 4, fig:dan-water-waves. The speed of waves on water deeper than half a wavelength, eq:dan-water:
   v^2 = g lambda/(2 pi) + 2 pi gamma_s/(rho lambda), with g = 9.80665 m/s^2, gamma_s = 0.0728 N/m and rho = 998 kg/m^3
   (figs/F1/_f1_04.py), on log-log axes as figs/F1/f1-04-water-waves.py: lambda from 1 mm to 100 m, v from 0.1 to
   30 m/s. The dashed grey lines are the two terms by themselves, the ripples sqrt(2 pi gamma_s/(rho lambda)) of
   slope -1/2 and the gravity waves sqrt(g lambda/(2 pi)) of slope 1/2; the curve in the accent is the full relation,
   with its lowest point, lambda = 17.1 mm and v = 0.231 m/s, marked. The reader sets the wavelength through
   lg(lambda/1 m). A ring on the curve and two small dots on the dashed lines mark it, on a dotted vertical line, and
   the bar over the graph splits v^2 into its two terms. At the start value, 1 m, the graph is the still picture with the ring at 1 m. */
phbFigure("dan-water-waves", (function () {
  var W = 340, H = 264, PX0 = 46, PX1 = 330, PYT = 56, PYB = 226;
  var XA = -3, XB = 2, YA = -1, YB = Math.log(30) / Math.LN10;
  var G = 9.80665, GAM = 0.0728, RHO = 998;
  var LAMX = 2 * Math.PI * Math.sqrt(GAM / (RHO * G));

  function f(x) { return Number(x).toFixed(2); }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function X(x) { return PX0 + (PX1 - PX0) * (x - XA) / (XB - XA); }
  function Y(y) { return PYB - (PYB - PYT) * (y - YA) / (YB - YA); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function grav(lam) { return Math.sqrt(G * lam / (2 * Math.PI)); }
  function rip(lam) { return Math.sqrt(2 * Math.PI * GAM / (RHO * lam)); }
  function speed(lam) { return Math.sqrt(G * lam / (2 * Math.PI) + 2 * Math.PI * GAM / (RHO * lam)); }
  // a line or curve v(lambda) in the box, from lg lambda = x1 to x2
  function curve(c, fn, x1, x2, n) {
    var p = [];
    for (var i = 0; i <= n; i++) {
      var x = x1 + (x2 - x1) * i / n, y = lg(fn(Math.pow(10, x)));
      if (y >= YA - 1e-9 && y <= YB + 1e-9) p.push(f(X(x)) + "," + f(Y(y)));
    }
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
  }
  function circle(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lam = Math.pow(10, v.e), vg = grav(lam), vr = rip(lam), s = speed(lam);
      return { lam: lam, lammm: 1000 * lam, v: s, vg: vg, vr: vr, pg: 100 * vg * vg / (s * s),
        lamx: 1000 * LAMX, vmin: speed(LAMX), say: Math.abs(100 * vg * vg / (s * s) - 50) < 0.6 ? "equal" :
          vg > vr ? "gravity" : "ripple" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the axes, as the still
      var xt = [[-3, "1 mm"], [-2, "1 cm"], [-1, "10 cm"], [0, "1 m"], [1, "10 m"], [2, "100 m"]];
      xt.forEach(function (p) { out.push(ln("grid", X(p[0]), PYT, X(p[0]), PYB), tx("num", p[0] === 2 ? PX1 + 6 : X(p[0]), PYB + 13, p[1], p[0] === 2 ? "end" : "middle")); });
      [0.1, 0.3, 1, 3, 10, 30].forEach(function (y) {
        out.push(ln("grid", PX0, Y(lg(y)), PX1, Y(lg(y))),
          tx("num", PX0 - 4, Y(lg(y)) + 3.5, t.num(y, y < 1 ? 1 : 0), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 6, en ? "speed (m/s)" : "tốc độ (m/s)", "start"));
      out.push(tx("lab", PX1, PYB + 28, en ? "wavelength" : "bước sóng", "end"));
      // the two terms, dashed, and the full relation with its lowest point
      out.push(curve("alt", rip, XA, lg(2 * Math.PI * GAM / (RHO * 0.01)), 2));
      out.push(curve("alt", grav, lg(2 * Math.PI * 0.01 / G), XB, 2));
      out.push(curve("path", speed, XA, XB, 200));
      out.push(circle("dot-a", X(lg(LAMX)), Y(lg(speed(LAMX))), 2.8));
      out.push(tx("lab", PX0 + 6, Y(lg(1.1)) + 4,
        (en ? "ripples, slope " : "gợn sóng, độ dốc ") + "−1/2", "start"));
      out.push(tx("lab", X(1) - 10, Y(lg(grav(10))) + 2,
        (en ? "gravity waves, slope " : "sóng trọng lực, độ dốc ") + "1/2", "end"));
      // the wavelength of the reader: the dotted line, the dots on the two terms and the ring on the curve
      var x = v.e, yv = lg(m.v);
      out.push(ln("muted", X(x), PYB, X(x), Y(Math.max(yv, lg(m.vg), lg(m.vr), YA))
        , ' stroke-dasharray="1.2 2.4" stroke-linecap="round"'));
      [m.vg, m.vr].forEach(function (s) { if (lg(s) >= YA && lg(s) <= YB) out.push(circle("dot", X(x), Y(lg(s)), 2.2)); });
      out.push('<circle class="path" cx="' + f(X(x)) + '" cy="' + f(Y(yv)) + '" r="4.2"/>');
      // the bar of v^2: the gravity term and the ripple term, with their shares
      var bx = PX0, bw = PX1 - PX0, by = 8, bh = 10, gw = bw * m.pg / 100;
      out.push('<rect class="fill-a" x="' + f(bx) + '" y="' + by + '" width="' + f(gw) + '" height="' + bh + '"/>');
      out.push('<rect class="fill-grid" x="' + f(bx + gw) + '" y="' + by + '" width="' + f(bw - gw) + '" height="' + bh + '"/>');
      out.push('<rect class="muted" x="' + f(bx) + '" y="' + by + '" width="' + f(bw) + '" height="' + bh + '"/>');
      var pg = Math.round(m.pg), pr = 100 - pg;
      out.push(tx("lab a", bx, by + bh + 12, (en ? "gravity " : "trọng lực ") + pg + " %", "start"));
      out.push(tx("lab", bx + bw, by + bh + 12, (en ? "ripples " : "gợn sóng ") + pr + " %", "end"));
      out.push(tx("lab", bx - 5, by + bh - 1, it("v") + sup("2"), "end"));
      out.push(tx("lab", bx + bw / 2, by + bh + 12, it("λ") + " = " +
        (m.lam < 0.1 ? t.num(1000 * m.lam, m.lam < 0.01 ? 1 : 0) + " mm" : t.num(m.lam, m.lam < 1 ? 2 : m.lam < 10 ? 1 : 0) + " m")));
      return out.join("");
    },
  };
})());
