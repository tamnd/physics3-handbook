/* E1, chapter 10, fig:far-pipe-rings. The magnet of ex:far-pipe-speed (M = 5.9 g, moment 0.80 A m^2) falls through a
   pipe with a wall of w = 1.0 mm. The reader sets the conductivity sigma of the wall and the radius a of the middle
   of the wall. The terminal speed is v_t = M g / k, with the drag k = 45 mu_0^2 mu^2 sigma w / (1024 a^4) of
   pipe_drag in figs/E1/_e1_10.py, so v_t = (1024/45) M g a^4 / (sigma w mu_0^2 mu^2); the time constant is
   tau = v_t / g, and from rest the magnet has fallen x = v_t (t - tau (1 - e^(-t/tau))), as in
   figs/E1/e1-10-pipe-start.py. Left, the pipe cut open, as in the still program figs/E1/e1-10-pipe-rings.py, to the
   scale of a, with the two rings of current at -a/2 and +a/2 and the current density J(z), proportional to
   -z/(a^2 + z^2)^(5/2), on the same scale. Right, v_t against sigma on log scales: grey lines for a = 6, 8, 10 and
   12 mm, the line of the live a in the accent colour, and the conductivities of pure copper and aluminium. At the
   start values, the copper water pipe of the example (4.9e7 S/m, a = 8.0 mm), v_t = 0.109 m/s. */
phbFigure("magnet-pipe", (function () {
  var MU0 = 1.25663706127e-6, G = 9.81, MASS = 5.9e-3, MU = 0.80, WALL = 1.0e-3, SIGMA_CU = 5.96e7, SIGMA_AL = 3.77e7;
  var W = 470, H = 268, PX = 4.4, PCX = 96, PCY = 134, ZM = 25;       // the pipe: px per mm, its axis, half length
  var JX = 210, JA = 42;                                                // the graph of J(z): its axis and half width
  var GX0 = 292, GX1 = 452, GY0 = 232, GY1 = 34, L0 = Math.log10(0.5), L1 = Math.log10(6), V0 = -2, V1 = 1;
  function pz(zmm) { return PCY - PX * zmm; }
  function gx(s) { return GX0 + (GX1 - GX0) * (Math.log10(s) - L0) / (L1 - L0); }
  function gy(v) { return GY0 - (GY0 - GY1) * (Math.log10(v) - V0) / (V1 - V0); }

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
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  // a ring of the wall at the height y (px), of radius r (px), seen from a little above; sense +1 goes round
  // counterclockwise seen from above, so its arrow on the near (lower) half points to the right
  function ring(y, r, sense, label, below) {
    var far = [], near = [], k, t;
    for (k = 0; k <= 40; k++) {
      t = Math.PI * k / 40;
      far.push(f(PCX + r * Math.cos(t)) + "," + f(y - 0.18 * r * Math.sin(t)));
      near.push(f(PCX + r * Math.cos(t)) + "," + f(y + 0.18 * r * Math.sin(t)));
    }
    var yn = y + 0.18 * r;
    return poly("muted", far) + poly("line", near) + arrow("vel", PCX - 6 * sense, yn, PCX + 6 * sense, yn) +
      tx("lab it", PCX + 14, below ? yn + 14 : y - 0.18 * r - 5, label);
  }

  function vt(sig, amm) {                       // sigma in 1e7 S/m, a in mm; v_t in m/s
    var a = amm / 1000;
    return 1024 / 45 * MASS * G * Math.pow(a, 4) / (sig * 1e7 * WALL * MU0 * MU0 * MU * MU);
  }
  function fallTime(v, tau) {                   // the time to fall 1.0 m from rest
    var t = 1 / v + tau, k, e;
    for (k = 0; k < 60; k++) {
      e = Math.exp(-t / tau);
      t -= (v * (t - tau * (1 - e)) - 1) / (v * (1 - e));
    }
    return t;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = vt(v.sigma, v.a), tau = u / G;
      return { vt: u, tau: tau * 1000, tf: fallTime(u, tau), say: "fall" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      var r = PX * v.a, hw = PX * WALL * 1000 / 2, top = pz(ZM), bot = pz(-ZM);
      // the pipe, cut open: the two walls, the axis, the magnet (north pole down, tinted) and its speed
      out.push(rect("ground", PCX - r - hw, top, 2 * hw, bot - top), rect("ground", PCX + r - hw, top, 2 * hw, bot - top));
      out.push(ln("ref", PCX, top, PCX, bot));
      out.push(ring(pz(v.a / 2), r, -1, "I", false));
      out.push(rect("body", PCX - 7, PCY - 9, 14, 18), rect("fill-soft", PCX - 6.25, PCY + 0.75, 12.5, 7.5));
      out.push(ln("line", PCX - 7, PCY, PCX + 7, PCY));
      out.push(tx("lab it", PCX + 12, PCY + 4, "μ", "start"));
      out.push(ring(pz(-v.a / 2), r, 1, "I", true));
      out.push(arrow("vel", 22, PCY - 16, 22, PCY + 16), tx("lab vel", 28, PCY + 4, "v", "start"));
      // the dimensions a and w
      out.push(ln("tick", PCX, pz(-17), PCX + r - hw, pz(-17)), ln("tick", PCX, pz(-17) - 3, PCX, pz(-17) + 3));
      out.push(tx("lab it", PCX + (r - hw) / 2, pz(-17) - 4, "a"));
      out.push(tx("lab it", PCX + r, top - 4, "w"));
      out.push(tx("lab", PCX, bot + 16, '<tspan class="it">a</tspan> = ' + t.num(v.a, 1) + " mm"));
      // J(z) on the same vertical scale; its peaks are at -a/2 and +a/2
      var jmax = (0.5 * v.a) / Math.pow(1.25 * v.a * v.a, 2.5), pj = [], z;
      for (k = 0; k <= 200; k++) {
        z = -ZM + 2 * ZM * k / 200;
        pj.push(f(JX + JA * (-z / Math.pow(v.a * v.a + z * z, 2.5)) / jmax) + "," + f(pz(z)));
      }
      out.push(arrow("axis", JX, bot, JX, top - 6), arrow("axis", JX - JA - 4, PCY, JX + JA + 8, PCY));
      out.push(tx("lab it", JX + JA + 8, PCY - 6, "J", "end"), tx("lab it", JX + 6, top + 2, "z", "start"));
      out.push(ln("ref", JX, pz(v.a / 2), JX - JA, pz(v.a / 2)), ln("ref", JX, pz(-v.a / 2), JX + JA, pz(-v.a / 2)));
      out.push(tx("num", JX + 4, pz(v.a / 2) + 3.5, '<tspan class="it">a</tspan>/2', "start"));
      out.push(tx("num", JX - 4, pz(-v.a / 2) + 3.5, '−<tspan class="it">a</tspan>/2', "end"));
      out.push(poly("path", pj));
      // the terminal speed against sigma, log scales
      out.push(ln("axis", GX0, GY0, GX1, GY0), ln("axis", GX0, GY0, GX0, GY1));
      [0.5, 1, 2, 5].forEach(function (s) {
        out.push(ln("tick", gx(s), GY0, gx(s), GY0 + 4), tx("num", gx(s), GY0 + 14, t.num(s, s < 1 ? 1 : 0)));
      });
      [[0.01, 2], [0.1, 1], [1, 0], [10, 0]].forEach(function (p) {
        out.push(ln("grid", GX0, gy(p[0]), GX1, gy(p[0])), tx("num", GX0 - 4, gy(p[0]) + 3.5, t.num(p[0], p[1]), "end"));
      });
      out.push(tx("lab", GX1, GY0 + 28, '<tspan class="it">σ</tspan> (10<tspan class="sup" dy="-4">7</tspan><tspan dx="3" dy="4">S/m)</tspan>', "end"));
      out.push(tx("lab", GX0 + 4, GY1 - 8, '<tspan class="it">v</tspan><tspan class="sub" dy="3">t</tspan><tspan dx="3" dy="-3">(m/s)</tspan>', "start"));
      [[SIGMA_AL, "Al"], [SIGMA_CU, "Cu"]].forEach(function (p) {
        out.push(ln("ref", gx(p[0] / 1e7), GY0, gx(p[0] / 1e7), GY1 + 10), tx("num", gx(p[0] / 1e7), GY1 + 6, p[1]));
      });
      [6, 8, 10, 12].forEach(function (a) {
        out.push(ln("muted", gx(0.5), gy(vt(0.5, a)), gx(6), gy(vt(6, a))));
        out.push(tx("num", gx(0.5) + 4, gy(vt(0.5, a)) - 4, String(a) + (a === 12 ? " mm" : ""), "start"));
      });
      out.push(ln("path", gx(0.5), gy(vt(0.5, v.a)), gx(6), gy(vt(6, v.a))));
      out.push(circ("dot-a", gx(v.sigma), gy(m.vt), 3.4));
      return out.join("");
    },
  };
})());
