/* F4, chapter 6, fig:pde-ground-wave. The yearly wave of temperature in the ground, the round model of Lincoln 11 SW,
   Nebraska: T = 12.9 C + 11.3 K exp(-z/d) cos(w (t - 207 d) - z/d), with d = 4.2 m and w = 2 pi/365.25 per day.
   The reader sets the depth z from 0 to 15 m. The swing falls as exp(-z/d) and the peak comes z/(d w) days later.
   (a) T in C against the day t, 0 to 366 d and 0 to 26 C: the surface (dashed) and the depth z (accent).
   (b) The envelope 12.9 C +- 11.3 K exp(-z/d) against z, 0 to 15 m, the mean (dotted) and a bar at z (accent).
   Computed from a formula, not simulated. At the start, z = 3.0 m, the figure is the still picture
   figs/F4/f4-06-ground-wave.py: the swing 5.53 K and the lag 41.5 d. */
phbFigure("pde-ground", (function () {
  var W = 400, H = 240;
  var TB = 12.9, A0 = 11.3, D = 4.2, DAY = 207, P = 365.25, WD = 2 * Math.PI / P, ZMAX = 15;
  var AX0 = 40, AX1 = 228, AT = 30, AB = 196, XM = 366, YM = 26;     // (a)
  var BX0 = 280, BX1 = 388, BT = 30, BB = 196;                       // (b)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function clamp(z) { return Math.max(0, Math.min(ZMAX, z)); }
  function PX(t) { return AX0 + (AX1 - AX0) * t / XM; }
  function PY(y) { return AB - (AB - AT) * y / YM; }
  function QX(z) { return BX0 + (BX1 - BX0) * z / ZMAX; }
  function temp(z, t) { return TB + A0 * Math.exp(-z / D) * Math.cos(WD * (t - DAY) - z / D); }
  function year(z) {
    var n = 366, pts = [], k, t;
    for (k = 0; k <= n; k++) {
      t = P * k / n;
      pts.push(f(PX(t)) + "," + f(PY(temp(z, t))));
    }
    return pts.join(" ");
  }
  function env(s) {
    var n = 150, pts = [], k, z;
    for (k = 0; k <= n; k++) {
      z = ZMAX * k / n;
      pts.push(f(QX(z)) + "," + f(PY(TB + s * A0 * Math.exp(-z / D))));
    }
    return pts.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = clamp(v.z), s = A0 * Math.exp(-z / D);
      return { swing: s, lag: z / (D * WD), say: z > 0 ? "below" : "surface" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var z = clamp(v.z);
      // (a) a year at the surface and at the depth z
      [10, 20].forEach(function (y) {
        out.push(ln("grid", AX0, PY(y), AX1, PY(y)), tx("num", AX0 - 4, PY(y) + 3.5, String(y), "end"));
      });
      out.push(tx("num", AX0 - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", AX0, AB, AX1, AB), ln("axis", AX0, AB, AX0, AT));
      [0, 120, 240, 360].forEach(function (t) {
        out.push(ln("tick", PX(t), AB, PX(t), AB - 4), tx("num", PX(t), AB + 13, String(t)));
      });
      out.push(tx("lab", AX1, AB + 27, it("t") + " (d)", "end"), tx("lab", AX0 + 6, AT - 6, it("T") + " (°C)", "start"));
      out.push('<polyline class="ref" points="' + year(0) + '"/>');
      out.push('<polyline class="path" points="' + year(z) + '"/>');
      // (b) the envelope against the depth
      [10, 20].forEach(function (y) {
        out.push(ln("grid", BX0, PY(y), BX1, PY(y)), tx("num", BX0 - 4, PY(y) + 3.5, String(y), "end"));
      });
      out.push(tx("num", BX0 - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", BX0, BB, BX1, BB), ln("axis", BX0, BB, BX0, BT));
      [0, 5, 10, 15].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, String(x)));
      });
      out.push(tx("lab", BX1, BB + 27, it("z") + " (m)", "end"), tx("lab", BX0 + 6, BT - 6, it("T") + " (°C)", "start"));
      out.push(ln("ref", BX0, PY(TB), BX1, PY(TB)));
      out.push('<polyline class="line" points="' + env(1) + '"/>', '<polyline class="line" points="' + env(-1) + '"/>');
      out.push('<line class="path" x1="' + f(QX(z)) + '" y1="' + f(PY(TB - m.swing)) + '" x2="' + f(QX(z)) +
        '" y2="' + f(PY(TB + m.swing)) + '"/>');
      out.push('<circle class="dot-a" cx="' + f(QX(z)) + '" cy="' + f(PY(TB + m.swing)) + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(QX(z)) + '" cy="' + f(PY(TB - m.swing)) + '" r="3"/>');
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("z") + " = " + tr.num(z, 1) + " m", "end"));
      return out.join("");
    },
  };
})());
