/* B1, chapter 8, fig:srf-tea-cup. A cut through a stirred cup of tea along its axis: radius R = 4.0 cm, depth
   H = 6.0 cm, nu = 1.00e-6 m^2/s, rho = 998.2 kg/m^3, g = 9.81 m/s^2. The reader sets the stir rate at the moment
   the spoon stops (turns/s, Omega0 = 2 pi times it) and the time t since then. The spin is taken to fall as
   Omega = Omega0 exp(-t/tau), with the scale tau = H/sqrt(nu Omega0) of ex:srf-spin-down. The layer at the bottom
   is delta = sqrt(nu/Omega) thick (eq:srf-layer), the rim moves at Omega R, the surface dips in the middle by
   dz = Omega^2 R^2/(2 g) (eq:srf-dip), and the pressure at the bottom is higher at the wall by rho g dz. The
   surface is the paraboloid with this dip and the mean depth H, drawn to scale (30 px for each centimetre). The
   four arrows of each half are the secondary loop (in along the bottom, up at the middle, out under the surface, down the wall);
   their length follows Omega. The leaves follow a smooth rule chosen to show the drift, not a model: a leaf that
   starts at r0 is at r0 exp(-phi/40) after the tea has turned phi = Omega0 tau (1 - exp(-t/tau)) radians, and the
   leaves near the middle pile up. The plot on the right is Omega against t. */
phbFigure("srf-tea-cup", (function () {
  var NU = 1.00e-6, RHO = 998.2, G = 9.81, R = 0.04, HD = 0.06, PHI0 = 40;
  var W = 480, H = 280, XC = 178, BOT = 250, PX = 3000, RP = R * PX, HP = HD * PX, RIM = BOT - HP - 36;
  var LEAVES = [-0.92, -0.74, -0.55, -0.36, 0.28, 0.47, 0.66, 0.85];
  var GX0 = 366, GX1 = 462, GY0 = 210, GY1 = 70, TMAX = 90, OMAX = 13;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(x0, y0, x1, y1) {   // an arrow from (x0, y0) to (x1, y1) in the accent colour
    var L = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), ux = (x1 - x0) / L, uy = (y1 - y0) / L;
    var bx = x1 - 6 * ux, by = y1 - 6 * uy;
    return ln("force", x0, y0, bx, by) + '<polygon class="force head" points="' + f(x1) + "," + f(y1) + " " +
      f(bx - 3.2 * uy) + "," + f(by + 3.2 * ux) + " " + f(bx + 3.2 * uy) + "," + f(by - 3.2 * ux) + '"/>';
  }
  function GX(s) { return GX0 + (GX1 - GX0) * s / TMAX; }
  function GY(o) { return GY0 - (GY0 - GY1) * o / OMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var om0 = 2 * Math.PI * v.n0, tau = HD / Math.sqrt(NU * om0), om = om0 * Math.exp(-v.t / tau);
      var dz = om * om * R * R / (2 * G);
      return { om: om, tau: tau, delta: Math.sqrt(NU / om) * 1000, rim: om * R, dz: dz * 1000, dp: RHO * G * dz,
               turned: om0 * tau * (1 - Math.exp(-v.t / tau)) };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var dzp = m.dz / 1000 * PX, ytop = BOT - HP, pts = [], x, y;
      // the tea, under the surface z(r) = H - dz/2 + dz (r/R)^2
      for (k = 0; k <= 40; k++) {
        x = -1 + k / 20;
        pts.push(f(XC + x * RP) + "," + f(ytop + dzp / 2 - dzp * x * x));
      }
      out.push('<polygon class="fill-soft" points="' + f(XC - RP) + "," + f(BOT) + " " + pts.join(" ") + " " +
        f(XC + RP) + "," + f(BOT) + '"/>');
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", XC - RP, ytop, XC + RP, ytop));
      out.push('<polyline class="line" points="' + f(XC - RP) + "," + f(RIM) + " " + f(XC - RP) + "," + f(BOT) + " " +
        f(XC + RP) + "," + f(BOT) + " " + f(XC + RP) + "," + f(RIM) + '"/>');
      // the main spin: out of the page on the left, into it on the right
      out.push('<circle class="body" cx="' + f(XC - RP + 16) + '" cy="' + f(ytop + 30) + '" r="6"/>');
      out.push('<circle class="dot" cx="' + f(XC - RP + 16) + '" cy="' + f(ytop + 30) + '" r="1.8"/>');
      out.push('<circle class="body" cx="' + f(XC + RP - 16) + '" cy="' + f(ytop + 30) + '" r="6"/>');
      out.push(ln("line", XC + RP - 20, ytop + 26, XC + RP - 12, ytop + 34),
        ln("line", XC + RP - 20, ytop + 34, XC + RP - 12, ytop + 26));
      // the secondary loop, one in each half, as long as Omega allows
      var L = 48 * m.om / (4 * Math.PI);
      if (L > 4) {
        [-1, 1].forEach(function (s) {
          var xw = XC + s * (RP - 12), xm = XC + s * 14, yb = BOT - 10, yt = ytop + 26, xh = (xw + xm) / 2;
          var yh = (yb + yt) / 2 + 12;
          out.push(arrow(xh + s * L / 2, yb, xh - s * L / 2, yb));
          out.push(arrow(xm, yh + L / 2, xm, yh - L / 2));
          out.push(arrow(xh - s * L / 2, yt, xh + s * L / 2, yt));
          out.push(arrow(xw, yh - L / 2, xw, yh + L / 2));
        });
      }
      // the leaves, by the illustrative rule of the header
      var shrink = Math.exp(-m.turned / PHI0), near = 1 - shrink;
      LEAVES.forEach(function (r0, i) {
        var lx = XC + r0 * shrink * (RP - 8), ly = BOT - 2.5 - near * (i % 4) * 4.5;
        out.push('<ellipse class="fill-ink" cx="' + f(lx) + '" cy="' + f(ly) + '" rx="4.5" ry="1.8"/>');
      });
      // the dip and the sizes
      if (dzp > 3) {
        out.push(ln("ref", XC - 30, ytop + dzp / 2, XC + 30, ytop + dzp / 2));
      }
      out.push(tx("lab", XC, RIM - 8, "Δ" + it("z") + " = " + t.num(m.dz, 2) + " mm"));
      out.push(tx("lab", XC - RP - 6, ytop + 4, it("H"), "end"));
      out.push(tx("num", XC - RP - 6, ytop + 16, t.num(6, 1) + " cm", "end"));
      out.push(ln("tick", XC, BOT + 6, XC + RP, BOT + 6), tx("num", XC + RP / 2, BOT + 19, it("R") + " = " +
        t.num(4, 1) + " cm"));
      // Omega against t
      out.push(ln("axis", GX0, GY0, GX1, GY0), ln("axis", GX0, GY0, GX0, GY1 - 8));
      for (k = 0; k <= TMAX; k += 30) {
        out.push(ln("tick", GX(k), GY0, GX(k), GY0 + 4), tx("num", GX(k), GY0 + 15, t.num(k, 0)));
      }
      for (k = 0; k <= 10; k += 5) {
        out.push(ln("tick", GX0 - 4, GY(k), GX0, GY(k)), tx("num", GX0 - 7, GY(k) + 3.5, t.num(k, 0), "end"));
      }
      var om0 = 2 * Math.PI * v.n0, cur = [];
      for (k = 0; k <= 60; k++) {
        cur.push(f(GX(k * 1.5)) + "," + f(GY(om0 * Math.exp(-k * 1.5 / m.tau))));
      }
      out.push('<polyline class="path" points="' + cur.join(" ") + '"/>');
      out.push('<circle class="dot" cx="' + f(GX(v.t)) + '" cy="' + f(GY(m.om)) + '" r="3"/>');
      out.push(tx("lab", GX0 - 4, GY1 - 16, it("Ω") + " (rad/s)", "start"));
      out.push(tx("lab", GX1, GY0 + 30, it("t") + " (s)", "end"));
      return out.join("");
    },
  };
})());
