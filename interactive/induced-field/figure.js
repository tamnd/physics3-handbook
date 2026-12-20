/* E1, chapter 10, fig:far-solenoid-e. The solenoid of ex:far-solenoid: radius R = 5.0 cm and n = 1000 turns per metre.
   The reader sets the rate dI/dt of its current and the distance r from the axis. The field inside grows at
   dB/dt = mu_0 n dI/dt, and the induced field goes round the axis with the size (r/2) dB/dt inside (eq:far-e-inside)
   and R^2 dB/dt / (2r) outside (eq:far-e-outside), as solenoid_e in figs/E1/_e1_10.py. Left, the end of the
   solenoid as in the still program figs/E1/e1-10-solenoid-e.py: B out of the page, the grey circles at 0.4, 0.8,
   1.4 and 2.0 R with eight arrows each, and the circle of radius r with its arrows in the accent colour. The arrows
   go clockwise while B grows and the other way while it falls, with lengths in proportion to E. Right, E against r
   for |dI/dt| = 5, 10, 15 and 20 A/s (grey) and for the live rate (accent). At the start values, r = 2.0 cm and
   10 A/s, E = 0.13 mV/m, the number of the example. */
phbFigure("induced-field", (function () {
  var MU0 = 1.25663706127e-6, NT = 1000, RS = 5.0;                       // R in cm
  var W = 470, H = 252, CX = 122, CY = 126, PC = 8.6, LK = 30 / 0.6283;   // px per cm; arrow px per mV/m
  var GX0 = 290, GX1 = 452, GY0 = 216, GY1 = 40, EM = 0.7;               // the graph: r 0 to 12 cm, E 0 to 0.7 mV/m
  function gx(r) { return GX0 + (GX1 - GX0) * r / 12; }
  function gy(e) { return GY0 - (GY0 - GY1) * e / EM; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, 0.6 * n), w = 3.2 * h / 6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }

  function eField(r, dBdt) { return (r < RS ? r / 2 : RS * RS / (2 * r)) / 100 * dBdt * 1000; }  // r in cm; mV/m
  // eight arrows on the circle of radius r (cm), each of the length L (px), turned by the sign s (1: clockwise)
  function ring(c, r, L, s, a0) {
    var out = "", k, a, px, py, tx0, ty0;
    for (k = 0; k < 8; k++) {
      a = a0 + k * Math.PI / 4;
      px = CX + PC * r * Math.cos(a); py = CY + PC * r * Math.sin(a);
      tx0 = -Math.sin(a) * s; ty0 = Math.cos(a) * s;
      out += arrow(c, px - tx0 * L / 2, py - ty0 * L / 2, px + tx0 * L / 2, py + ty0 * L / 2);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dB = MU0 * NT * v.dI, E = eField(v.r, Math.abs(dB)), say;
      if (v.dI === 0) say = "steady";
      else say = (v.dI > 0 ? "grow" : "fall") + (v.r <= RS ? "-in" : "-out");
      return { dB: dB * 1000, E: E, emf: E * 2 * Math.PI * v.r / 100 * 1000, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s = v.dI > 0 ? 1 : v.dI < 0 ? -1 : 0;
      var dB = Math.abs(m.dB) / 1000;
      // the winding, the field out of the page, the radius R
      out.push(circ("line", CX, CY, PC * RS));
      var dots = [[0, 0]];
      for (k = 0; k < 8; k++) dots.push([3 * Math.cos(k * Math.PI / 4), 3 * Math.sin(k * Math.PI / 4)]);
      dots.forEach(function (d) {
        out.push(circ("soft", CX + PC * d[0], CY + PC * d[1], 4.2), circ("dot-a", CX + PC * d[0], CY + PC * d[1], 1.3));
      });
      out.push(ln("muted", CX, CY, CX + PC * RS, CY), tx("lab it", CX + PC * RS + 4, CY - 4, "R", "start"));
      [0.4, 0.8, 1.4, 2.0].forEach(function (q) {
        out.push(circ("muted", CX, CY, PC * RS * q));
        if (s !== 0) out.push(ring("vel", RS * q, LK * eField(RS * q, dB), s, Math.PI / 8));
      });
      out.push(circ("path", CX, CY, PC * v.r));
      if (s !== 0) out.push(ring("force", v.r, LK * m.E, s, 0));
      out.push(circ("soft", 14, 16, 5.5), circ("dot-a", 14, 16, 1.6), tx("lab vel", 24, 20, "B", "start"));
      out.push(tx("lab", 8, 40, s > 0 ? "d<tspan class=\"it\">B</tspan>/d<tspan class=\"it\">t</tspan> &gt; 0" :
        s < 0 ? "d<tspan class=\"it\">B</tspan>/d<tspan class=\"it\">t</tspan> &lt; 0" :
        "d<tspan class=\"it\">B</tspan>/d<tspan class=\"it\">t</tspan> = 0", "start"));
      out.push(tx("lab", 8, H - 8, '<tspan class="it">r</tspan> = ' + t.num(v.r, 1) + " cm", "start"));
      // the graph of E against r
      out.push(ln("axis", GX0, GY0, GX1, GY0), ln("axis", GX0, GY0, GX0, GY1 - 6));
      [0, 5, 10].forEach(function (r) {
        out.push(ln("tick", gx(r), GY0, gx(r), GY0 + 4), tx("num", gx(r), GY0 + 14, String(r)));
      });
      [0.2, 0.4, 0.6].forEach(function (e) {
        out.push(ln("grid", GX0, gy(e), GX1, gy(e)), tx("num", GX0 - 4, gy(e) + 3.5, t.num(e, 1), "end"));
      });
      out.push(tx("lab", GX1, GY0 + 28, '<tspan class="it">r</tspan> (cm)', "end"));
      out.push(tx("lab", GX0 + 6, GY1 - 8, '<tspan class="it">E</tspan> (mV/m)', "start"));
      out.push(ln("ref", gx(RS), GY0, gx(RS), GY1), tx("lab it", gx(RS) + 5, GY0 - 6, "R", "start"));
      var pts, r;
      [5, 10, 15, 20].forEach(function (d) {
        pts = [];
        for (k = 0; k <= 120; k++) { r = 12 * k / 120; pts.push(f(gx(r)) + "," + f(gy(eField(r, MU0 * NT * d)))); }
        out.push(poly("muted", pts));
      });
      pts = [];
      for (k = 0; k <= 120; k++) { r = 12 * k / 120; pts.push(f(gx(r)) + "," + f(gy(eField(r, dB)))); }
      out.push(poly("path", pts), circ("dot-a", gx(v.r), gy(m.E), 3.4));
      return out.join("");
    },
  };
})());
