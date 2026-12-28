/* M1, chapter 4, fig:banked-curve. A car of mass M = 1200 kg on a curve of radius 200 m banked at th, seen from behind
   with the centre of the curve to the left. Newton's second law toward the centre and along the vertical gives
   F_N = M (g cos th + (v^2/r) sin th) and F_f = M ((v^2/r) cos th - g sin th), F_f > 0 down the bank: the function
   forces() of figs/M1/m1-04-banked-curve.py with g = 9.81 m/s^2. At the design speed v_d = sqrt(g r tan th) the road
   needs no friction. Left, the free-body diagram of the still picture: the car is a block on the bank, the weight and
   the normal force are drawn at 1 px for each 220 N, the friction at twice that scale, from the side of the block it
   points to. Right, F_f against v for the bank angle that the reader sets; it changes sign at v_d. At 10 degrees the
   open circles are the three speeds of the still picture, 10 m/s, v_d and 25 m/s. */
phbFigure("banked-curve", (function () {
  var G = 9.81, M = 1200, RC = 200, RAD = Math.PI / 180, SN = 1 / 220, SF = 2 / 220;
  var W = 360, H = 212, FX = 106, FY = 112, HALF = 94, BW = 22, BH = 20;
  var X0 = 238, X1 = 342, VMAX = 30, Y0 = 100, KY = 12;   // the plot: v from 0 to 30 m/s, F_f from -6 to 6 kN
  function PX(v) { return X0 + (X1 - X0) * v / VMAX; }
  function PY(F) { return Y0 - KY * F / 1000; }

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
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function vec(s, cls) {   // a bold upright F with an italic subscript
    return '<tspan font-weight="700">F</tspan><tspan class="sub it" dy="3">' + s + "</tspan>";
  }
  function forces(v, th) {
    var c = Math.cos(th * RAD), s = Math.sin(th * RAD), a = v * v / RC;
    return [M * (G * c + a * s), M * (a * c - G * s)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = forces(v.v, v.th), fn = r[0], ff = r[1];
      var say = v.th === 0 ? "flat" : Math.abs(ff) < 0.02 * M * G ? "near" : ff < 0 ? "up" : "down";
      return { vd: Math.sqrt(G * RC * Math.tan(v.th * RAD)), fn: fn, f: ff, fa: Math.round(Math.abs(ff)),
        mu: Math.abs(ff) / fn, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var c = Math.cos(v.th * RAD), s = Math.sin(v.th * RAD);
      var ux = c, uy = -s, nx = -s, ny = -c;   // up the bank, and the normal out of the road
      function P(a, b) { return [FX + a * ux + b * nx, FY + a * uy + b * ny]; }   // a along the bank, b off it
      // the bank, hatched below
      var e0 = P(-HALF, 0), e1 = P(HALF, 0);
      for (k = -HALF + 6; k <= HALF; k += 12) { var q = P(k, 0); out.push(ln("tick", q[0], q[1], q[0] - 5, q[1] + 7)); }
      out.push(ln("line", e0[0], e0[1], e1[0], e1[1]));
      // the car, a block on the bank
      out.push('<rect class="soft" x="' + (FX - BW) + '" y="' + (FY - BH) + '" width="' + 2 * BW + '" height="' + BH +
        '" transform="rotate(' + f(-v.th) + " " + FX + " " + FY + ')"/>');
      // the weight and the normal force from the centre of the block
      var C = P(0, BH / 2), g = [C[0], C[1] + M * G * SN], n = [C[0] + m.fn * SN * nx, C[1] + m.fn * SN * ny];
      out.push(arrow("vel", C[0], C[1], g[0], g[1]), arrow("vel", C[0], C[1], n[0], n[1]));
      out.push(tx("lab", g[0] + 6, g[1] - 2, vec("g"), "start"), tx("lab", n[0] + 8, n[1] + 2, vec("N"), "start"));
      // the friction, along the bank from the side of the block that it points to
      var len = m.f * SF, sg = m.f > 0 ? -1 : 1;   // sg = +1: up the bank
      if (Math.abs(len) >= 2) {
        var a0 = P(sg * BW, 0), a1 = P(sg * (BW + Math.abs(len)), 0);
        out.push(arrow("force", a0[0], a0[1], a1[0], a1[1]));
        var lp = P(sg * (BW + Math.abs(len) + 2), 7);
        out.push(tx("lab a", lp[0], lp[1] - 2, vec("f,s"), sg > 0 ? "start" : "end"));
      }
      // the direction to the centre of the curve
      out.push(arrow("muted", 84, 188, 18, 188));
      out.push(tx("num", 51, 202, t.lang === "vi" ? "về phía tâm" : "to the centre"));
      // the plot of F_f against v
      for (k = -6; k <= 6; k += 3) {
        if (k !== -6) out.push(ln(k === 0 ? "muted" : "grid", X0, PY(1000 * k), X1, PY(1000 * k)));
        out.push(tx("num", X0 - 4, PY(1000 * k) + 3.5, t.num(k, 0).replace("-", "−"), "end"));
      }
      for (k = 10; k <= VMAX; k += 10) out.push(tx("num", PX(k), PY(-6000) + 13, String(k)));
      out.push(ln("axis", X0, PY(-6000), X1, PY(-6000)), ln("axis", X0, PY(-6000), X0, PY(6400)));
      out.push(tx("lab", X0 - 26, 14, vec("f") + '<tspan dy="-3" dx="3">(kN)</tspan>', "start"));
      out.push(tx("lab", X1, PY(-6000) + 27, '<tspan class="it">v</tspan> (m/s)', "end"));
      var pts = [];
      for (k = 0; k <= 120; k++) pts.push(f(PX(k * VMAX / 120)) + "," + f(PY(forces(k * VMAX / 120, v.th)[1])));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      if (v.th > 0 && m.vd <= VMAX) {
        out.push(tx("lab", PX(m.vd) + 3, PY(0) + 12, '<tspan class="it">v</tspan><tspan class="sub it" dy="3">d</tspan>',
          "start"));
      }
      if (v.th === 10) {
        [10, m.vd, 25].forEach(function (u) {
          if (Math.abs(u - v.v) > 0.3) out.push(circ("body", PX(u), PY(forces(u, 10)[1]), 2.4));
        });
      }
      out.push(circ("dot-a", PX(v.v), PY(m.f), 3.6));
      return out.join("");
    },
  };
})());
