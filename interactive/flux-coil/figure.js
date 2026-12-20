/* E1, chapter 10, fig:far-magnet-coil. The magnet of the lab, of moment 0.80 A m^2, on the axis of a coil of 100
   turns of radius a = 1.0 cm, the numbers of ex:far-push and fig:far-coil-pulse. The flux linkage is
   N Phi = N mu_0 m a^2 / (2 (a^2 + z^2)^(3/2)) (dipole_loop_flux of figs/E1/_e1_10.py), where z is the place of the
   magnet from the plane of the coil, and the emf is -N dPhi/dt = -v dN Phi/dz = 3 N Phi z v / (a^2 + z^2). Left, the
   magnet, the coil and a meter whose needle swings to the right while the flux grows, as in the still picture,
   figs/E1/e1-10-magnet-coil.py; right, the flux linkage against z, with its tangent, and the emf against z for the
   speed that the reader sets (red), with the grey curves of +-1.0 m/s. At the start values, z = -1.5 cm and
   v = 1.0 m/s, the magnet moves toward the coil and the needle swings to the right: panel (a) of the still. */
phbFigure("flux-coil", (function () {
  var MU0 = 1.25663706127e-6, M = 0.80, NT = 100, A = 0.010;
  var W = 470, H = 262, CX = 140, CY = 70, PXCM = 19, RC = 19;          // the coil at (CX, CY); 19 px per cm
  var DX = 140, DY = 196, RD = 32;                                         // the dial of the meter
  var GX0 = 312, GX1 = 456, FY0 = 92, FY1 = 22, EY0 = 186, EK = 46;       // the graphs: NPhi on top, emf below
  function gx(zcm) { return (GX0 + GX1) / 2 + (GX1 - GX0) / 12 * zcm; }
  function fy(mwb) { return FY0 - (FY0 - FY1) * mwb / 5.5; }
  function ey(e) { return EY0 - EK * e / 0.5; }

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
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function arc(c, cx, cy, rx, ry, a0, a1) {              // a part of an ellipse, angles in radians, y down
    var p = [], k;
    for (k = 0; k <= 24; k++) { var a = a0 + (a1 - a0) * k / 24; p.push(f(cx + rx * Math.cos(a)) + "," + f(cy + ry * Math.sin(a))); }
    return poly(c, p);
  }

  function flux(z) { return NT * MU0 * M * A * A / (2 * Math.pow(A * A + z * z, 1.5)); }    // N Phi in Wb, z in m
  function emf(z, v) { return 3 * flux(z) * z * v / (A * A + z * z); }                         // in V

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = v.z / 100, e = emf(z, v.v), say;
      if (Math.abs(e) < 1e-12) e = 0;
      say = v.v === 0 ? "rest" : v.z === 0 ? "middle" : v.z * v.v < 0 ? "toward" : "away";
      return { z: v.z, v: v.v, NPhi: flux(z) * 1000, emf: e, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      var turns = [-6, -2, 2, 6], xm = CX + PXCM * v.z;
      // the axis, the back halves of the turns, the magnet (N, tinted, toward +z), and the front halves
      out.push(ln("ref", 8, CY, 272, CY));
      turns.forEach(function (d) { out.push(arc("muted", CX + d, CY, 5, RC, -Math.PI / 2, Math.PI / 2)); });
      out.push('<rect class="body" x="' + f(xm - 9.5) + '" y="' + f(CY - 9.5) + '" width="19" height="19"/>');
      out.push('<rect class="fill-soft" x="' + f(xm + 0.75) + '" y="' + f(CY - 8.75) + '" width="8" height="17.5"/>');
      out.push(tx("num", xm + 5, CY + 3.5, "N"), tx("num", xm - 5, CY + 3.5, "S"));
      turns.forEach(function (d) { out.push(arc("line", CX + d, CY, 5, RC, Math.PI / 2, 3 * Math.PI / 2)); });
      // the leads to the meter
      out.push(poly("line", [f(CX - 6) + "," + f(CY + RC), f(CX - 6) + "," + f(DY - 30), f(DX - 44) + "," + f(DY - 30),
        f(DX - 44) + "," + f(DY - 18)]));
      out.push(poly("line", [f(CX + 6) + "," + f(CY + RC), f(CX + 6) + "," + f(DY - 30), f(DX + 44) + "," + f(DY - 30),
        f(DX + 44) + "," + f(DY - 18)]));
      // the speed of the magnet
      if (v.v !== 0) {
        out.push(arrow("vel", xm, CY - 24, xm + 30 * v.v, CY - 24));
        out.push(tx("lab vel", xm + 30 * v.v + (v.v > 0 ? 5 : -5), CY - 20, "v", v.v > 0 ? "start" : "end"));
      }
      out.push(tx("lab", 8, 14, '<tspan class="it">z</tspan> = ' + t.num(v.z, 1).replace("-", "−") + " cm", "start"));
      out.push(tx("lab", 8, 30, '<tspan class="it">v</tspan> = ' + t.num(v.v, 2).replace("-", "−") + " m/s", "start"));
      // the meter: a box, a scale with its zero in the middle and a needle that turns 40 degrees for 0.5 V; it swings
      // to the right while the flux grows (a negative emf)
      out.push('<rect class="body" x="' + f(DX - 50) + '" y="' + f(DY - 18) + '" width="100" height="44" rx="4"/>');
      out.push(arc("muted", DX, DY + 18, RD, RD, -Math.PI * 5 / 6, -Math.PI / 6));
      for (k = -2; k <= 2; k++) {
        var a = -Math.PI / 2 + k * Math.PI / 6 * 0.9, L = k === 0 ? 6 : 4;
        out.push(ln("tick", DX + RD * Math.cos(a), DY + 18 + RD * Math.sin(a), DX + (RD + L) * Math.cos(a), DY + 18 + (RD + L) * Math.sin(a)));
      }
      var sw = Math.max(-1, Math.min(1, -m.emf / 0.5)) * 40 * Math.PI / 180, na = -Math.PI / 2 + sw;
      out.push(ln("force", DX, DY + 18, DX + 0.95 * RD * Math.cos(na), DY + 18 + 0.95 * RD * Math.sin(na)), circ("dot", DX, DY + 18, 2));
      // the graphs
      out.push(ln("axis", GX0, FY0, GX1, FY0), ln("axis", gx(0), FY0, gx(0), FY1 - 6));
      out.push(ln("axis", GX0, EY0, GX1, EY0), ln("axis", gx(0), EY0 + EK + 4, gx(0), EY0 - EK - 6));
      [-6, -3, 3, 6].forEach(function (z) { out.push(ln("tick", gx(z), EY0, gx(z), EY0 + 4), tx("num", gx(z), EY0 + EK + 14, String(z).replace("-", "−"))); });
      out.push(tx("lab", GX1, EY0 + EK + 27, '<tspan class="it">z</tspan> (cm)', "end"));
      [-6, -3, 3, 6].forEach(function (z) { out.push(ln("tick", gx(z), FY0, gx(z), FY0 + 4)); });
      out.push(ln("grid", GX0, fy(5), GX1, fy(5)), tx("num", GX0 - 4, fy(5) + 3.5, "5", "end"), tx("num", GX0 - 4, FY0 + 3.5, "0", "end"));
      out.push(tx("lab", gx(0) + 6, FY1 - 4, '<tspan class="it">N</tspan>Φ<tspan class="sub it" dy="3">B</tspan><tspan dx="3" dy="-3">(mWb)</tspan>', "start"));
      [-0.5, 0.5].forEach(function (e) { out.push(ln("grid", GX0, ey(e), GX1, ey(e)), tx("num", GX0 - 4, ey(e) + 3.5, t.num(e, 1).replace("-", "−"), "end")); });
      out.push(tx("lab", gx(0) + 6, EY0 - EK - 8, "ℰ (V)", "start"));
      var pf = [], pe = [], p1 = [], p2 = [], z;
      for (k = 0; k <= 240; k++) {
        z = -6 + 12 * k / 240;
        pf.push(f(gx(z)) + "," + f(fy(flux(z / 100) * 1000)));
        p1.push(f(gx(z)) + "," + f(ey(emf(z / 100, 1))));
        p2.push(f(gx(z)) + "," + f(ey(emf(z / 100, -1))));
        pe.push(f(gx(z)) + "," + f(ey(Math.max(-0.55, Math.min(0.55, emf(z / 100, v.v))))));
      }
      out.push(poly("line", pf), poly("muted", p1), poly("muted", p2), poly("path", pe));
      // the tangent of the flux linkage at z: its slope, times -v, is the emf
      var s = -3 * m.NPhi * v.z / (1 + v.z * v.z);            // d(N Phi)/dz in mWb per cm, with a = 1 cm
      var tx0 = (GX1 - GX0) / 12, ty0 = -(FY0 - FY1) / 5.5 * s, tn = 30 / Math.sqrt(tx0 * tx0 + ty0 * ty0);
      out.push(ln("alt", gx(v.z) - tx0 * tn, fy(m.NPhi) - ty0 * tn, gx(v.z) + tx0 * tn, fy(m.NPhi) + ty0 * tn));
      out.push(circ("dot-a", gx(v.z), fy(m.NPhi), 3.4), circ("dot-a", gx(v.z), ey(m.emf), 3.4));
      return out.join("");
    },
  };
})());
