/* M3, chapter 4, fig:noe-family. The puck of @ex:noe-puck: 0.10 kg on an air table, tied to a pin by springs of
   4.0 N/m along x and r times that along y, started at (0.20 m, 0) with the velocity (0.30 m/s, 0.60 m/s). The
   reader turns the start (place and velocity) by the angle a about the pin and sets r. Each coordinate is a
   separate swing, x = x0 cos(wx t) + (vx0/wx) sin(wx t), and the same for y with wy = sqrt(r) wx. The figure draws
   for 1 s the path (grey), the path turned by a (dashed) and the path from the turned start (accent), and below it
   L_z = m (x vy - y vx) of the path from the turned start at 201 times, with its least and greatest values. With
   r = 1 the turn is a symmetry: the turned path is a path, and L_z stays the same (section 05). */
phbFigure("noe-symmetry", (function () {
  var RAD = Math.PI / 180, M = 0.10, KX = 4.0, X0 = [0.20, 0], V0 = [0.30, 0.60], N = 200, T1 = 1.0;
  var W = 360, H = 200, CX = 88, CY = 100, S = 300;                  // pixels per metre on the table
  var P0 = 224, P1 = 344, PT = 34, PB = 166, LMIN = -0.04, LMAX = 0.04;
  function TX(x) { return CX + S * x; }
  function TY(y) { return CY - S * y; }
  function PX(tt) { return P0 + (P1 - P0) * tt / T1; }
  function PY(l) { return PB - (PB - PT) * (l - LMIN) / (LMAX - LMIN); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function rot(p, a) { var c = Math.cos(a), s = Math.sin(a); return [c * p[0] - s * p[1], s * p[0] + c * p[1]]; }
  // the place and velocity at the time tt of the puck started at x0 with v0, springs KX and r KX
  function state(x0, v0, r, tt) {
    var wx = Math.sqrt(KX / M), wy = Math.sqrt(r * KX / M);
    var cx = Math.cos(wx * tt), sx = Math.sin(wx * tt), cy = Math.cos(wy * tt), sy = Math.sin(wy * tt);
    return [x0[0] * cx + v0[0] / wx * sx, x0[1] * cy + v0[1] / wy * sy,
      -x0[0] * wx * sx + v0[0] * cx, -x0[1] * wy * sy + v0[1] * cy];
  }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a * RAD, x1 = rot(X0, a), v1 = rot(V0, a), lmin = Infinity, lmax = -Infinity, gap = 0, i;
      for (i = 0; i <= N; i++) {
        var tt = T1 * i / N, q = state(x1, v1, v.r, tt), q0 = state(X0, V0, v.r, tt), p = rot([q0[0], q0[1]], a);
        var l = M * (q[0] * q[3] - q[1] * q[2]);
        lmin = Math.min(lmin, l); lmax = Math.max(lmax, l);
        gap = Math.max(gap, Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])));
      }
      var same = Math.abs(v.r - 1) < 1e-9;
      var say = same ? "same" : Math.abs(v.a) < 1e-9 ? "none" : gap < 1e-9 ? "flip" : "differ";
      return { lmin: lmin, lmax: lmax, gap: gap, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k;
      var a = v.a * RAD, x1 = rot(X0, a), v1 = rot(V0, a), g = [], d = [], p = [], l = [];
      for (i = 0; i <= N; i++) {
        var tt = T1 * i / N, q0 = state(X0, V0, v.r, tt), q = state(x1, v1, v.r, tt), r0 = rot([q0[0], q0[1]], a);
        g.push(f(TX(q0[0])) + "," + f(TY(q0[1])));
        d.push(f(TX(r0[0])) + "," + f(TY(r0[1])));
        p.push(f(TX(q[0])) + "," + f(TY(q[1])));
        l.push(f(PX(tt)) + "," + f(PY(M * (q[0] * q[3] - q[1] * q[2]))));
      }
      // the table from above: the axes through the pin, the three paths, the starts, the angle of the turn
      out.push(ln("grid", TX(-0.27), CY, TX(0.27), CY), ln("grid", CX, TY(-0.27), CX, TY(0.27)));
      out.push(tx("num", TX(0.27) + 4, CY + 3.5, it("x"), "start"), tx("num", CX, TY(0.27) - 4, it("y")));
      out.push(poly("muted", g));
      if (Math.abs(v.r - 1) > 1e-9) out.push(poly("alt", d));
      out.push(poly("path", p));
      out.push(circ("dot", TX(X0[0]), TY(X0[1]), 2.6));
      out.push(arrow("vel", TX(X0[0]), TY(X0[1]), TX(X0[0] + 0.12 * V0[0]), TY(X0[1] + 0.12 * V0[1])));
      out.push(circ("dot-a", TX(x1[0]), TY(x1[1]), 3));
      out.push(arrow("force", TX(x1[0]), TY(x1[1]), TX(x1[0] + 0.12 * v1[0]), TY(x1[1] + 0.12 * v1[1])));
      if (v.a > 0) {
        var big = v.a > 180 ? 1 : 0, ea = rot([0.07, 0], a);
        out.push('<path class="muted" d="M ' + f(TX(0.07)) + " " + f(CY) + " A " + f(0.07 * S) + " " + f(0.07 * S) +
          " 0 " + big + " 0 " + f(TX(ea[0])) + " " + f(TY(ea[1])) + '"/>');
      }
      out.push(circ("body", CX, CY, 2.6));
      out.push(tx("num", CX, H - 8, it("k") + sub("y") + "/" + it("k") + sub("x") + " = " + t.num(v.r, 1) + ",  " +
        t.num(v.a, 0) + "°"));
      // L_z of the path from the turned start against time
      for (k = -4; k <= 4; k += 2) {
        out.push(ln(k === 0 ? "ref" : "grid", P0, PY(k / 100), P1, PY(k / 100)));
        out.push(tx("num", P0 - 4, PY(k / 100) + 3.5, t.num(k / 100, 2).replace("-", "\u2212"), "end"));
      }
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", PX(k / 4), PB, PX(k / 4), PB + 4));
        out.push(tx("num", PX(k / 4), PB + 14, t.num(k / 4, 2)));
      }
      out.push(ln("axis", P0, PB, P1, PB), ln("axis", P0, PB, P0, PT - 8));
      out.push(tx("num", P0 - 24, PT - 14, it("L") + sub("z") + " (kg m²/s)", "start"));
      out.push(tx("num", P1, PB + 27, it("t") + " (s)", "end"));
      out.push(poly("path", l));
      return out.join("");
    },
  };
})());
