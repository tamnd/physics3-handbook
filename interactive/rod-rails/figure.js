/* E1, chapter 10, fig:far-rod-rails. A rod slides at the speed v on rails l = 0.20 m apart, joined by a resistor R,
   in a uniform field B into the page, as in the still program figs/E1/e1-10-rod-rails.py. The emf is B l v
   (eq:far-motional), the current I = B l v / R, the force on the rod F = I l B = B^2 l^2 v / R against v
   (eq:far-rod-force) and the power F v = I^2 R (eq:far-rod-power). For a rod of mass m = 0.10 kg that coasts, the
   time constant is tau = m R / (B^2 l^2) (eq:far-coast). Left, the top view: the crosses of the field, drawn larger
   for a larger B, the current, which goes round against the turn of a clock for v to the right and the other way
   for v to the left, and the force on the rod. Right, the force F_x on the rod against v for B = 0.25, 0.5, 0.75 and
   1.0 T at the R of the slider (grey), with the line of the live B in the accent colour. The start values are those
   of ex:far-rails: B = 0.50 T, R = 0.50 ohm, v = 2.0 m/s. */
phbFigure("rod-rails", (function () {
  var ELL = 0.20, MASS = 0.10;
  var W = 470, H = 236, RX0 = 44, RX1 = 292, RT = 60, RB = 160, XR = 200;   // the rails, the resistor and the rod
  var GX0 = 334, GX1 = 456, GYM = 112, GK = 76, FMAX = 0.2;                  // the graph of F_x against v
  function gx(v) { return (GX0 + GX1) / 2 + (GX1 - GX0) / 2 * v / 4; }
  function gy(F) { return GYM - GK * F / FMAX; }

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
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function cross(x, y, r) {                    // the field into the page
    var d = 0.62 * r;
    return circ("soft", x, y, r) + ln("soft", x - d, y - d, x + d, y + d) + ln("soft", x - d, y + d, x + d, y - d);
  }
  // the line F_x(v) = -B^2 l^2 v / R, cut to the box of the graph
  function fline(c, B, R) {
    var k = B * B * ELL * ELL / R, vm = Math.min(4, FMAX / k);
    return ln(c, gx(-vm), gy(k * vm), gx(vm), gy(-k * vm));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.B * ELL * Math.abs(v.v), I = e / v.R;
      return { emf: e, I: I, F: I * ELL * v.B, P: e * I, tau: MASS * v.R / (v.B * v.B * ELL * ELL),
        say: v.v > 0 ? "right" : v.v < 0 ? "left" : "rest" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j, s = v.v > 0 ? 1 : v.v < 0 ? -1 : 0;
      // the area of the circuit, the field, the rails, the resistor and the rod
      out.push('<rect class="fill-grid" x="' + RX0 + '" y="' + RT + '" width="' + (XR - RX0) + '" height="' + (RB - RT) + '"/>');
      var r = 2.5 + 4 * v.B;
      for (k = 0; k < 6; k++) {
        var xc = 72 + 40 * k;
        [32, 85, 110, 135, 188].forEach(function (y) {
          if (Math.abs(xc - XR) > 20 && !(y === 32 && k === 0) && !(y === 110 && xc > XR)) out.push(cross(xc, y, r));
        });
      }
      out.push(tx("lab vel a", 72 + 12, 24, "B", "start"));
      out.push(ln("line", RX0, RT, RX1, RT), ln("line", RX0, RB, RX1, RB));
      var zz = [f(RX0) + "," + f(RT)], z0 = RT + 26;
      zz.push(f(RX0) + "," + f(z0));
      for (j = 0; j < 8; j++) zz.push(f(RX0 + (j % 2 ? -7 : 7)) + "," + f(z0 + 6 * j + 3));
      zz.push(f(RX0) + "," + f(z0 + 48), f(RX0) + "," + f(RB));
      out.push(poly("line", zz), tx("lab it", RX0 - 12, z0 + 28, "R", "end"));
      out.push('<rect class="fill-ink" x="' + (XR - 2.5) + '" y="' + (RT - 10) + '" width="5" height="' + (RB - RT + 20) + '"/>');
      // the dimensions l and x
      out.push(ln("tick", RX1 + 10, RT, RX1 + 10, RB), tx("lab it", RX1 + 16, (RT + RB) / 2 + 4, "ℓ", "start"));
      out.push(ln("tick", RX0, 210, XR, 210), ln("tick", RX0, 206, RX0, 214), ln("tick", XR, 206, XR, 214));
      out.push(tx("lab it", (RX0 + XR) / 2, 224, "x"));
      // the speed, the current and the force: the current goes up the rod for v to the right
      if (s !== 0) {
        out.push(arrow("vel", XR + 6, 98, XR + 6 + 12 * v.v + 6 * s, 98));
        out.push(tx("lab vel", XR + 6 + 12 * v.v + 6 * s + 6 * s, 102, "v", s > 0 ? "start" : "end"));
        out.push(arrow("vel", XR - 10 * s, 110 + 14 * s, XR - 10 * s, 110 - 14 * s), tx("lab it", XR - 16 * s, 114, "I", s > 0 ? "end" : "start"));
        out.push(arrow("vel", 150 + 14 * s, RT - 10, 150 - 14 * s, RT - 10), arrow("vel", 150 - 14 * s, RB + 10, 150 + 14 * s, RB + 10));
        out.push(arrow("vel", RX0 - 14, RT + 14 - 8 * s, RX0 - 14, RT + 14 + 8 * s));
        out.push(arrow("force", XR - 4, 146, XR - 4 - 36 * s, 146), tx("lab vel a", XR - 4 - 36 * s - 4 * s, 150, "F", s > 0 ? "end" : "start"));
      }
      // the graph of F_x against v
      out.push(ln("axis", GX0, GYM, GX1, GYM), ln("axis", gx(0), gy(-FMAX) - 4, gx(0), gy(FMAX) - 6));
      [-4, -2, 2, 4].forEach(function (u) {
        out.push(ln("tick", gx(u), GYM, gx(u), GYM + 4), tx("num", gx(u), GYM + 14, String(u).replace("-", "−")));
      });
      [-0.2, -0.1, 0.1, 0.2].forEach(function (F) {
        out.push(ln("grid", GX0, gy(F), GX1, gy(F)), tx("num", GX0 - 4, gy(F) + 3.5, t.num(F, 1).replace("-", "−"), "end"));
      });
      out.push(tx("lab", GX1, GYM - 6, '<tspan class="it">v</tspan> (m/s)', "end"));
      out.push(tx("lab", gx(0) + 6, gy(FMAX) - 8, '<tspan class="it">F</tspan><tspan class="sub it" dy="3">x</tspan><tspan dx="3" dy="-3">(N)</tspan>', "start"));
      [0.25, 0.5, 0.75, 1].forEach(function (B) { out.push(fline("muted", B, v.R)); });
      out.push(fline("path", v.B, v.R));
      var Fx = -v.B * v.B * ELL * ELL * v.v / v.R;
      if (Math.abs(Fx) <= FMAX) out.push(circ("dot-a", gx(v.v), gy(Fx), 3.4));
      out.push(tx("num", GX0, 222, '<tspan class="it">B</tspan> = ' + t.num(v.B, 2) + " T, " +
        '<tspan class="it">R</tspan> = ' + t.num(v.R, 2) + " Ω", "start"));
      return out.join("");
    },
  };
})());
