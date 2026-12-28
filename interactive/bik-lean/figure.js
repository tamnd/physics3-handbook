/* B1, chapter 5, fig:bik-lean-speed. A bicycle and its rider in a steady turn on a flat road, from behind, with the
   centre of the turn to the left. The lean is tan(phi) = v^2/(g R), eq:bik-lean: the function lean() of
   figs/B1/b1-05-lean-speed.py with g = 9.81 m/s^2. Left, the free-body diagram of fig:bik-turn-fbd: the line from the
   contact to the centre of mass leans by phi; the weight m g acts at the centre of mass, and the ground pushes on the
   contact with F_N = m g up and F_f = m g tan(phi) toward the centre. The arrows are drawn at 48 px for the weight,
   and at a smaller scale when the friction is more than twice the weight. Right, phi against v for the radius that
   the reader sets, with the dashed largest lean arctan(0.8) = 38.7 degrees (mu_s = 0.8, a model value). */
phbFigure("bik-lean", (function () {
  var G = 9.81, MU = 0.8, RAD = Math.PI / 180;
  var W = 360, H = 200, CX = 128, CY = 168, L = 96;
  var X0 = 214, X1 = 346, Y0 = 170, Y1 = 26, VMAX = 40, PMAX = 80;   // the plot: v to 40 km/h, phi to 80 degrees
  function PX(v) { return X0 + (X1 - X0) * v / VMAX; }
  function PY(p) { return Y0 - (Y0 - Y1) * p / PMAX; }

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
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function F(s) { return '<tspan class="it">F</tspan><tspan class="sub" dy="3">' + s + "</tspan>"; }
  function lean(vkmh, r) { var u = vkmh / 3.6; return Math.atan(u * u / (G * r)) / RAD; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = v.v / 3.6, t = u * u / (G * v.r);
      var say = v.v === 0 ? "still" : t <= MU ? "holds" : "slides";
      return { phi: Math.atan(t) / RAD, tan: t, rmin: u * u / (MU * G), pct: Math.round(100 * t), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var vi = t.lang === "vi", s = Math.sin(m.phi * RAD), c = Math.cos(m.phi * RAD);
      // the ground, hatched below
      for (k = 20; k <= 196; k += 12) out.push(ln("tick", k, CY, k - 5, CY + 7));
      out.push(ln("line", 14, CY, 200, CY));
      // the vertical through the contact, the bicycle and the rider as one line to the centre of mass, the angle
      var gx = CX - L * s, gy = CY - L * c;
      out.push(ln("ref", CX, CY, CX, CY - L - 8));
      out.push(ln("line", CX, CY, CX - (L + 14) * s, CY - (L + 14) * c));
      out.push(circ("dot", gx, gy, 3.2));
      if (m.phi > 2) {
        var a = Math.min(m.phi, 89) * RAD, r0 = 34;
        out.push('<path class="muted" d="M ' + f(CX) + " " + f(CY - r0) + " A " + r0 + " " + r0 + " 0 0 0 " +
          f(CX - r0 * Math.sin(a)) + " " + f(CY - r0 * Math.cos(a)) + '"/>');
        out.push(tx("lab it", CX + 5, CY - r0 + 12, "φ", "start"));
      }
      // the forces: the weight at 48 px, a smaller scale when the friction is more than twice the weight
      var sc = 48 / Math.max(1, m.tan / 2), wl = sc, fl = sc * m.tan;
      out.push(arrow("vel", gx, gy, gx, gy + wl));
      out.push(tx("lab", gx - 6, gy + wl - 2, '<tspan class="it">m</tspan><tspan font-weight="700">g</tspan>', "end"));
      out.push(arrow("vel", CX, CY, CX, CY - wl));
      out.push(tx("lab", CX + 6, CY - wl - 2, F("N"), "start"));
      if (fl >= 2) {
        out.push(arrow("force", CX, CY, CX - fl, CY));
        out.push(tx("lab", CX - fl - 4, CY - 6, F("f"), "end"));
      }
      out.push(arrow("muted", 70, 190, 16, 190));
      out.push(tx("num", 76, 193, vi ? "về phía tâm" : "to the centre", "start"));
      // the plot of phi against v for this radius, with the largest lean on a dry road
      for (k = 0; k <= PMAX; k += 20) {
        if (k > 0) out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      }
      for (k = 0; k <= VMAX; k += 10) out.push(tx("num", PX(k), Y0 + 13, String(k)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      out.push(tx("lab", X0 - 20, Y1 - 12, '<tspan class="it">φ</tspan> (°)', "start"));
      out.push(tx("lab", X1, Y0 + 27, '<tspan class="it">v</tspan> (km/h)', "end"));
      var lim = Math.atan(MU) / RAD;
      out.push(ln("ref", X0, PY(lim), X1, PY(lim)));
      out.push(tx("num", X0 + 4, PY(lim) - 4, "<tspan class=\"it\">μ</tspan><tspan class=\"sub it\" dy=\"3\">s</tspan>" +
        '<tspan dy="-3"> = ' + t.num(MU, 1) + "</tspan>", "start"));
      var pts = [];
      for (k = 0; k <= 160; k++) pts.push(f(PX(k * VMAX / 160)) + "," + f(PY(lean(k * VMAX / 160, v.r))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", X1 - 2, PY(lean(VMAX, v.r)) + (lean(VMAX, v.r) > 70 ? 14 : -6),
        '<tspan class="it">R</tspan> = ' + v.r + " m", "end"));
      out.push(circ("dot-a", PX(v.v), PY(m.phi), 3.6));
      return out.join("");
    },
  };
})());
