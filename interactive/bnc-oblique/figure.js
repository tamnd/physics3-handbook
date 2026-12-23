/* B1, chapter 3, fig:bnc-three-spins. An oblique bounce of a model solid ball with e = 0.75, by the rules of the
   section on spin and angle and of figs/B1/b1-03-three-spins.py. The ball arrives at v_x = 20 m/s along the floor;
   the reader sets the speed v_y down, the spin a = R omega (positive for topspin) and the coefficient of sliding
   friction mu. The bottom of the ball slides at u = v_x - a (eq:bnc-slip-speed). If |u| <= (7/2) mu (1 + e) v_y
   (eq:bnc-roll-condition) the ball rolls when it leaves, at v_x' = a' = (5 v_x + 2 a)/7 (eq:bnc-roll-speed);
   otherwise it slides through the contact and leaves with v_x' = v_x - s mu (1 + e) v_y and
   a' = a + (5/2) s mu (1 + e) v_y, s the sign of u (eq:bnc-slide). It leaves at e v_y up. The readout gives the
   angles in and out, v_x' and a'. The arrows have lengths in proportion to the speeds; the arcs round the ball show
   the spin before (left) and after (right), with spans that grow with |a|; the dashed line is the bounce with no
   spin. With v_y = 6 m/s and mu = 0.6, a = 0, 30 and -20 m/s are the three panels of the still picture. */
phbFigure("bnc-oblique", (function () {
  var E = 0.75, VX = 20;
  var W = 480, H = 180, BX = 240, GY = 144, R = 26, SC = 6;      // the ball at (BX, GY - R), SC px per m/s
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(x, y, ux, uy, c) {    // an arrow head at (x, y) pointing along the unit vector (ux, uy)
    return '<path class="' + c + '" d="M ' + f(x) + " " + f(y) + " L " + f(x - 8 * ux - 3.5 * uy) + " " +
      f(y - 8 * uy + 3.5 * ux) + " L " + f(x - 8 * ux + 3.5 * uy) + " " + f(y - 8 * uy - 3.5 * ux) + ' Z"/>';
  }
  function arrow(x1, y1, x2, y2, c) {
    var L = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / L, uy = (y2 - y1) / L;
    return ln(c, x1, y1, x2 - 6 * ux, y2 - 6 * uy) + head(x2, y2, ux, uy, c);
  }
  function bounce(vy, a, mu) {
    var u = VX - a, lim = 3.5 * mu * (1 + E) * vy, s;
    if (Math.abs(u) <= lim) return { vx: (5 * VX + 2 * a) / 7, a: (5 * VX + 2 * a) / 7, u: u, lim: lim, roll: true };
    s = u > 0 ? 1 : -1;
    return { vx: VX - s * mu * (1 + E) * vy, a: a + 2.5 * s * mu * (1 + E) * vy, u: u, lim: lim, roll: false };
  }
  function deg(y, x) { return Math.atan2(y, x) * 180 / Math.PI; }
  function spin(a, left, c) {   // a curved arrow round the ball, clockwise (forward) for a > 0
    if (Math.abs(a) < 1e-9) return "";
    var span = (8 + 1.4 * Math.min(Math.abs(a), 45)) * Math.PI / 180, mid = (left ? 125 : 55) * Math.PI / 180;
    var r = R + 8, cy = GY - R, a0 = mid + span / 2, a1 = mid - span / 2, p = [], k;
    if (a < 0) { var tmp = a0; a0 = a1; a1 = tmp; }
    for (k = 0; k <= 24; k++) {
      var th = a0 + (a1 - a0) * k / 24;
      p.push(f(BX + r * Math.cos(th)) + "," + f(cy - r * Math.sin(th)));
    }
    var d = a1 > a0 ? 1 : -1, ux = -Math.sin(a1) * d, uy = -Math.cos(a1) * d;   // the direction of motion at the end
    return '<polyline class="' + c + '" fill="none" style="stroke-width:1.4" points="' + p.join(" ") + '"/>' +
      head(BX + r * Math.cos(a1), cy - r * Math.sin(a1), ux, uy, c === "path" ? "fill-a" : "fill-ink");
  }
  function angle(x, y, th0, th1, r, lab, c, anchor) {   // an arc at (x, y) from th0 to th1 (radians, y up)
    var p = [], k;
    for (k = 0; k <= 16; k++) {
      var th = th0 + (th1 - th0) * k / 16;
      p.push(f(x + r * Math.cos(th)) + "," + f(y - r * Math.sin(th)));
    }
    var tm = (th0 + th1) / 2, sm = 14 * Math.PI / 180;   // a small angle: the label above the arrow
    if (Math.abs(th1 - th0) < sm) tm = th1 + (th1 > th0 ? 1 : -1) * 9 * Math.PI / 180;
    return '<polyline class="muted" fill="none" points="' + p.join(" ") + '"/>' +
      tx("lab" + c, x + (r + 6) * Math.cos(tm), y - (r + 6) * Math.sin(tm) + 4, lab, anchor);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = bounce(v.vy, v.a, v.mu);
      return { ain: deg(v.vy, VX), vxo: b.vx, ao: b.a, aout: deg(E * v.vy, b.vx), us: Math.abs(b.u), lim: b.lim,
        say: Math.abs(b.u) < 1e-9 ? "still" : b.roll ? "roll" : "slide" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var b = bounce(v.vy, v.a, v.mu), b0 = bounce(v.vy, 0, v.mu), cy = GY - R;
      out.push('<rect class="ground" x="10" y="' + GY + '" width="460" height="10"/>');
      // the bounce with no spin, dashed, then the ball, the arrows in and out, and the spin before and after
      var x1 = BX + R + 3, y1 = GY - 6, th = Math.atan2(E * v.vy, b.vx), th0 = Math.atan2(E * v.vy, b0.vx);
      var Lo = SC * Math.sqrt(b.vx * b.vx + E * E * v.vy * v.vy), L0 = SC * Math.sqrt(b0.vx * b0.vx + E * E * v.vy * v.vy);
      if (Math.abs(v.a) > 1e-9) out.push(ln("ref", x1, y1, x1 + L0 * Math.cos(th0), y1 - L0 * Math.sin(th0)));
      out.push('<circle class="body" cx="' + BX + '" cy="' + f(cy) + '" r="' + R + '"/>');
      out.push(ln("muted", BX - R * 0.6, cy, BX + R * 0.6, cy), ln("muted", BX, cy - R * 0.6, BX, cy + R * 0.6));
      var x2 = BX - R - 3, ti = Math.atan2(v.vy, VX), Li = SC * Math.sqrt(VX * VX + v.vy * v.vy);
      out.push(arrow(x2 - Li * Math.cos(ti), y1 - Li * Math.sin(ti), x2, y1, "vel"));
      out.push(arrow(x1, y1, x1 + Lo * Math.cos(th), y1 - Lo * Math.sin(th), "force"));
      out.push(ln("muted", x2, y1, x2 - 70, y1), ln("muted", x1, y1, x1 + 70, y1));
      out.push(angle(x2, y1, Math.PI, Math.PI - ti, 52, t.num(m.ain, 1) + "°", "", "end"));
      out.push(angle(x1, y1, 0, th, 52, t.num(m.aout, 1) + "°", " a", "start"));
      out.push(spin(v.a, true, "line"), spin(b.a, false, "path"));
      // the friction on the bottom of the ball, against its sliding
      if (Math.abs(b.u) > 1e-9) {
        var s = b.u > 0 ? -1 : 1;
        out.push(arrow(BX, GY + 4, BX + 24 * s, GY + 4, "vel"));
        out.push(tx("lab", BX + 14 * s, GY + 24, it("f")));
      }
      out.push(tx("num", 14, 18, vi ? "trước khi nảy" : "before the bounce", "start"));
      out.push(tx("num", 466, 18, vi ? "sau khi nảy" : "after the bounce", "end"));
      out.push(tx("lab", 466, 36, b.roll ? (vi ? "lăn khi rời sàn" : "rolls as it leaves") :
        (vi ? "trượt suốt lần tiếp xúc" : "slides through the contact"), "end"));
      return out.join("");
    },
  };
})());
