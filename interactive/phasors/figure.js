/* E1, chapter 11, fig:lac-phasors. (a) A phasor of length A at the angle wt + phi, with phi = 20 degrees as in the
   still program figs/E1/e1-11-phasors.py: the reader turns it by wt, and its shadow on the real axis, A cos(wt + phi),
   is the dot on the graph to the right. (b) The phasors of the series circuit of ex:lac-driven (V0 = 1.0 V,
   R = 10 ohm, L = 10 mH, C = 1.0 uF, from figs/E1/_e1_11_ac.py) at the frequency f that the reader sets. The current
   phasor lies on the real axis (not to the scale of the voltages); V_R = I0 R lies along it, V_L = I0 wL a quarter
   turn ahead and V_C = I0/(wC) a quarter turn behind, tip to tail, and their sum is the phasor V of the source, of
   length V0 at the angle phi = atan(X/R). The voltages are drawn to the scale of the bar of 1 V, which changes so that
   the largest of V_L, V_C and V0 fits. At the start values, wt = 30 degrees and f = 2.00 kHz, the figure is the still
   picture. */
phbFigure("phasors", (function () {
  var V0 = 1.0, RR = 10, LL = 10e-3, CC = 1.0e-6, PHI = 20 * Math.PI / 180;
  var W = 470, H = 230, CX = 62, CY = 112, A = 44;                     // (a): the circle of the phasor
  var GX0 = 128, GX1 = 262;                                            // (a): the graph against wt, 0 to 2 pi
  var BX = 336, BY = 116, BS = 92;                                     // (b): the origin and the largest arrow, px

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  function arrow(c, x1, y1, x2, y2, hc) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, 0.7 * n), w = 3.6 * h / 7, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + (hc || headClass(c)) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function arc(c, x, y, r, a0, a1) {                    // angles in radians, counterclockwise on the page
    var p = [], k, a;
    for (k = 0; k <= 30; k++) { a = a0 + (a1 - a0) * k / 30; p.push(f(x + r * Math.cos(a)) + "," + f(y - r * Math.sin(a))); }
    return poly(c, p);
  }
  function hat(s, sub) {                                 // a phasor: V with a hat, and a subscript
    return '<tspan class="it">' + s + '̂</tspan>' + (sub ? '<tspan class="sub it" dy="3">' + sub + "</tspan>" : "");
  }

  function circuit(fk) {
    var w = 2 * Math.PI * fk * 1000, XL = w * LL, XC = 1 / (w * CC), X = XL - XC, Z = Math.sqrt(RR * RR + X * X);
    var I0 = V0 / Z;
    return { XL: XL, XC: XC, Z: Z, phi: Math.atan2(X, RR) * 180 / Math.PI, I0: I0 * 1000, VR: I0 * RR, VL: I0 * XL, VC: I0 * XC };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = circuit(v.f);
      c.say = c.phi > 0 ? "lag" : "lead";
      return c;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // (a) the turning phasor and its shadow
      var th = v.wt * Math.PI / 180 + PHI, tx1 = CX + A * Math.cos(th), ty1 = CY - A * Math.sin(th);
      out.push(arrow("axis", CX - A - 8, CY, CX + A + 14, CY), arrow("axis", CX, CY + A + 8, CX, CY - A - 18));
      out.push(tx("num", CX + A + 14, CY + 13, "Re", "end"), tx("num", CX + 5, CY - A - 12, "Im", "start"));
      out.push('<circle class="alt" cx="' + CX + '" cy="' + CY + '" r="' + A + '"/>');
      out.push(ln("ref", tx1, ty1, tx1, CY), ln("path", CX, CY, tx1, CY));
      out.push(arrow("force", CX, CY, tx1, ty1));
      out.push(arc("muted", CX, CY, 12, 0, th % (2 * Math.PI)));
      out.push(tx("lab it a", CX + 0.55 * A * Math.cos(th) - 9 * Math.sin(th), CY - 0.55 * A * Math.sin(th) - 9 * Math.cos(th) + 4, "A"));
      out.push(tx("num", 8, 14, "(a)", "start"));
      out.push(tx("lab", 8, H - 10, '<tspan class="it">ωt</tspan> + <tspan class="it">φ</tspan> = ' + t.num(v.wt + 20, 0) + "°", "start"));
      out.push(ln("axis", GX0, CY, GX1 + 8, CY), ln("axis", GX0, CY + A + 6, GX0, CY - A - 10));
      out.push(tx("lab it", GX1 + 8, CY - 6, "ωt", "end"));
      [[1, "π"], [2, "2π"]].forEach(function (p) {
        var x = GX0 + (GX1 - GX0) * p[0] / 2;
        out.push(ln("tick", x, CY - 3, x, CY + 3), tx("num", x, CY + 14, p[1]));
      });
      out.push(tx("num", GX0 - 4, CY - A + 3.5, '<tspan class="it">A</tspan>', "end"), tx("num", GX0 - 4, CY + A + 3.5, '−<tspan class="it">A</tspan>', "end"));
      var pts = [], x;
      for (k = 0; k <= 120; k++) { x = 2 * Math.PI * k / 120; pts.push(f(GX0 + (GX1 - GX0) * k / 120) + "," + f(CY - A * Math.cos(x + PHI))); }
      out.push(poly("path", pts), circ("dot-a", GX0 + (GX1 - GX0) * v.wt / 360, CY - A * Math.cos(th), 3.4));
      // (b) the phasors of the circuit, to the scale of the bar of 1 V
      var s = BS / Math.max(m.VL, m.VC, V0), xr = BX + s * m.VR, d = 12, yl = BY - s * m.VL, yc = yl + s * m.VC;
      out.push(arrow("axis", BX - 20, BY, 456, BY), tx("num", 456, BY + 13, "Re", "end"));
      out.push(arrow("force", BX, BY, BX + 64, BY), tx("lab a", BX + 64, BY - 6, hat("I"), "end"));
      var ph = Math.atan2(BY - yc, xr - BX), up = ph >= 0;
      out.push(arrow("muted", BX, BY, xr, BY, "fill-ink"));
      out.push(up ? tx("lab", BX + 2, BY + 18, hat("V", "R"), "middle") : tx("lab", BX - 6, BY + 14, hat("V", "R"), "end"));
      out.push(arrow("muted", xr, BY, xr, yl, "fill-ink"), ln("ref", xr, yl, xr + d, yl), arrow("muted", xr + d, yl, xr + d, yc, "fill-ink"));
      out.push(ln("ref", xr + d, yc, xr, yc));
      out.push((BY - yl < 24 ? tx("lab", xr - 4, yl - 6, hat("V", "L"), "end") : tx("lab", xr - 6, BY - 0.75 * (BY - yl) + 4, hat("V", "L"), "end")), tx("lab", xr + d + 6, up ? (yl + yc) / 2 + 4 : Math.max(yc + 2, BY + 15), hat("V", "C"), "start"));
      out.push(arrow("line", BX, BY, xr, yc, "fill-ink"));
      if (up) out.push(tx("lab", BX + 0.35 * (xr - BX) - 9 * Math.sin(ph) - 2, BY + 0.35 * (yc - BY) - 9 * Math.cos(ph) + 4, hat("V"), "end"));
      else out.push(tx("lab", xr, yc + 16, hat("V"), "middle"));
      out.push(arc("muted", BX, BY, 18, Math.min(0, ph), Math.max(0, ph)));
      var pm = up ? ph / 2 : ph / 5, pr = up ? 30 : 48;
      out.push(tx("lab it", BX + pr * Math.cos(pm) + 2, up ? BY - pr * Math.sin(pm) + 4 : Math.max(BY - pr * Math.sin(pm) + 4, BY + 16), "φ", "start"));
      out.push(ln("line", 452 - s, 62, 452, 62), ln("line", 452 - s, 58, 452 - s, 66), ln("line", 452, 58, 452, 66));
      out.push(tx("num", 452 - s - 5, 65.5, "1 V", "end"));
      out.push(tx("num", 288, 14, "(b)", "start"));
      out.push(tx("lab", 310, 14, '<tspan class="it">f</tspan> = ' + t.num(v.f, 2) + " kHz", "start"));
      return out.join("");
    },
  };
})());
