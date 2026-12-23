/* B1, chapter 2, fig:jmp-spring-run. One contact of the spring-mass runner of figs/B1/b1-02-spring-run.py: a body
   of 70 kg on a massless leg of rest length L_0 = 0.90 m, with the foot fixed at the origin, landing at the downward
   speed 0.535 m/s = 0.18 sqrt(g L_0) at every forward speed. The reader sets the stiffness k and the forward speed
   u at touch-down. The stance is integrated by RK4 in steps of 0.2 ms from touch-down until the leg is back at L_0.
   The touch-down angle theta_0 is the one for which the body is lowest straight above the foot (a symmetric
   contact): a scan in steps of 0.1 rad brackets it, and Illinois steps on the x of the lowest point find it. The
   readout gives theta_0, the contact time t_c, the peak force over the weight, the drop Delta y of the centre of
   mass, the vertical stiffness k_vert = F_max/Delta y and its ratio to k. Left: the side view, with the path, half
   of the flight before and after the contact, and the leg at 0, 1/4, 1/2, 3/4 and 1 of the contact. Right: the leg
   force over the weight against the time of the contact. At 10 kN/m and 5 m/s it is the still picture. */
phbFigure("jmp-spring-run", (function () {
  var G = 9.81, M = 70, L0 = 0.90, VY0 = 0.18 * Math.sqrt(G * L0), H = 2e-4, TF = 2 * VY0 / G;
  var W = 480, HH = 250, FX = 160, GY = 212, S = 134;            // the side view: foot at (FX, GY), S px per metre
  var X0 = 344, X1 = 466, YT = 40, YB = 212, TM = 0.5, FM = 3.5;  // the force panel
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function SX(x) { return FX + S * x; }
  function SY(y) { return GY - S * y; }
  function PX(t) { return X0 + (X1 - X0) * t / TM; }
  function PY(y) { return YB - (YB - YT) * y / FM; }

  // One stance from the touch-down angle th0. With full false it stops at the lowest point and gives [x, y, t]
  // there (or [x, y, t] at take-off when the body never stops falling); with full true it gives the whole contact.
  function run(K, U, th0, full) {
    var c = K / M, x = -L0 * Math.sin(th0), y = L0 * Math.cos(th0), vx = U, vy = -VY0, t = 0, Lmin = L0;
    var pts = [[0, x, y, L0]], low = null;
    function ac(x, y) { var L = Math.sqrt(x * x + y * y); return c * (L0 - L) / L; }
    for (var n = 0; n < 20000; n++) {
      var f1 = ac(x, y), a1x = f1 * x, a1y = f1 * y - G;
      var x2 = x + H / 2 * vx, y2 = y + H / 2 * vy, u2 = vx + H / 2 * a1x, w2 = vy + H / 2 * a1y;
      var f2 = ac(x2, y2), a2x = f2 * x2, a2y = f2 * y2 - G;
      var x3 = x + H / 2 * u2, y3 = y + H / 2 * w2, u3 = vx + H / 2 * a2x, w3 = vy + H / 2 * a2y;
      var f3 = ac(x3, y3), a3x = f3 * x3, a3y = f3 * y3 - G;
      var x4 = x + H * u3, y4 = y + H * w3, u4 = vx + H * a3x, w4 = vy + H * a3y;
      var f4 = ac(x4, y4), a4x = f4 * x4, a4y = f4 * y4 - G;
      var px = x, py = y, pvy = vy, pL = Math.sqrt(x * x + y * y);
      x += H / 6 * (vx + 2 * u2 + 2 * u3 + u4);
      y += H / 6 * (vy + 2 * w2 + 2 * w3 + w4);
      vx += H / 6 * (a1x + 2 * a2x + 2 * a3x + a4x);
      vy += H / 6 * (a1y + 2 * a2y + 2 * a3y + a4y);
      t += H;
      var L = Math.sqrt(x * x + y * y);
      if (y < 0.05 || vx < 0) return null;
      if (L < Lmin) Lmin = L;
      if (full) pts.push([t, x, y, L]);
      if (!low && pvy < 0 && vy >= 0) {
        var q = -pvy / (vy - pvy);
        low = [px + q * (x - px), py + q * (y - py), t - H + q * H];
        if (!full) return low;
      }
      if (L >= L0 && t > 1e-3) {
        if (!full) return [x, y, t];
        var fr = (L0 - pL) / (L - pL);
        return { tc: t - H + fr * H, low: low, Lmin: Lmin, pts: pts, vx: vx, vy: vy };
      }
    }
    return null;
  }
  function sym(K, U) {     // the touch-down angle of the symmetric contact
    var a = 0.05, fa = run(K, U, a), b, fb, m, r, side = 0, i;
    if (!fa) return null;
    fa = fa[0];
    for (b = 0.15; b < 1.31; b += 0.1) {
      fb = run(K, U, b);
      if (!fb) return null;
      fb = fb[0];
      if (fa * fb <= 0) break;
      a = b; fa = fb;
    }
    if (fa * fb > 0) return null;
    for (i = 0; i < 60; i++) {
      m = (a * fb - b * fa) / (fb - fa);
      r = run(K, U, m);
      if (!r) return null;
      if (Math.abs(r[0]) < 1e-9 || b - a < 1e-10) return m;
      if (r[0] * fb > 0) { b = m; fb = r[0]; if (side === -1) fa /= 2; side = -1; }
      else { a = m; fa = r[0]; if (side === 1) fb /= 2; side = 1; }
    }
    return m;
  }
  function spring(x, y, cls) {   // a zigzag from the foot to the body, with straight leads at both ends
    var ex = SX(x) - FX, ey = SY(y) - GY, len = Math.sqrt(ex * ex + ey * ey), ux = ex / len, uy = ey / len, p = [], k;
    var a = 0.14 * len, b = 0.86 * len, nz = 10, w = 3.2;
    p.push(f(FX) + "," + f(GY), f(FX + ux * a) + "," + f(GY + uy * a));
    for (k = 1; k < nz; k++) {
      var s = a + (b - a) * k / nz, o = (k % 2 ? w : -w);
      p.push(f(FX + ux * s - uy * o) + "," + f(GY + uy * s + ux * o));
    }
    p.push(f(FX + ux * b) + "," + f(GY + uy * b), f(SX(x)) + "," + f(SY(y)));
    return '<polyline class="' + cls + '" fill="none" points="' + p.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + HH,
    model: function (v) {
      var K = 1000 * v.k, th = sym(K, v.u), r = th === null ? null : run(K, v.u, th, true);
      if (!r || !r.low) return { th: 0, tc: 0, fw: 0, dy: 0, kv: 0, kr: 0, sw: 0, say: "fail" };
      var fmax = K * (L0 - r.Lmin), dy = L0 * Math.cos(th) - r.low[1], kv = fmax / dy;
      return { th: th * 180 / Math.PI, tc: r.tc, fw: fmax / (M * G), dy: 100 * dy, kv: kv / 1000, kr: kv / K,
        sw: Math.round(360 * th / Math.PI), say: "run", r: r, th0: th };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HH + '"/>'], vi = t.lang === "vi", k;
      out.push(ln("ground", 10, GY, 312, GY));
      if (!m.r) {
        out.push(tx("lab", FX, GY - 100, vi ? "không có pha tiếp xúc đối xứng" : "no symmetric contact"));
        return out.join("");
      }
      var r = m.r, p = r.pts, th = m.th0, y0 = L0 * Math.cos(th), n = p.length - 1, path = [], i, s;
      out.push(ln("ref", 10, SY(y0), 312, SY(y0)));
      for (k = 20; k >= 1; k--) {        // half of the flight before touch-down
        s = TF / 2 * k / 20;
        path.push(f(SX(p[0][1] - v.u * s)) + "," + f(SY(p[0][2] + VY0 * s - G * s * s / 2)));
      }
      for (i = 0; i <= n; i += 5) path.push(f(SX(p[i][1])) + "," + f(SY(p[i][2])));
      path.push(f(SX(p[n][1])) + "," + f(SY(p[n][2])));
      for (k = 1; k <= 20; k++) {        // and after take-off
        s = TF / 2 * k / 20;
        path.push(f(SX(p[n][1] + r.vx * s)) + "," + f(SY(p[n][2] + r.vy * s - G * s * s / 2)));
      }
      out.push('<polyline class="path" fill="none" points="' + path.join(" ") + '"/>');
      var snaps = [0, 0.25, 0.5, 0.75, 1].map(function (q) {
        var j = Math.min(n, Math.round(q * n));
        return p[j];
      });
      snaps.forEach(function (q, j) { out.push(spring(q[1], q[2], j % 2 ? "muted" : "line")); });
      snaps.forEach(function (q) { out.push('<circle class="dot" cx="' + f(SX(q[1])) + '" cy="' + f(SY(q[2])) + '" r="3"/>'); });
      // theta_0 between the vertical through the foot and the leg at touch-down, and L_0 on that leg
      var R = 40, ax = FX - R * Math.sin(th), ay = GY - R * Math.cos(th);
      out.push(ln("ref", FX, GY, FX, GY - 0.96 * S));
      out.push('<path class="axis" fill="none" d="M ' + f(FX) + " " + f(GY - R) + " A " + R + " " + R + " 0 0 0 " + f(ax) + " " + f(ay) + '"/>');
      var wide = th > 0.42, la = wide ? th / 2 : th + 0.2, lr = wide ? R + 12 : R + 2;   // in the angle, or beside it
      out.push(tx("lab", FX - lr * Math.sin(la) - (wide ? 2 : 5), GY - lr * Math.cos(la) + 3, it("θ") + sub("0"), wide ? "middle" : "end"));
      var mx = SX(p[0][1] / 2), my = SY(p[0][2] / 2);
      out.push(tx("lab", mx - 11 * Math.cos(th) - 2, my + 11 * Math.sin(th) + 4, it("L") + sub("0"), "end"));
      out.push(tx("num", FX, GY + 14, vi ? "bàn chân" : "foot"));

      // the force panel
      for (k = 1; k <= 3; k++) out.push(ln("grid", X0, PY(k), X1, PY(k)));
      for (k = 0; k <= 3; k++) out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", PX(0.1 * k), YB, PX(0.1 * k), YB + 3));
        if (k === 2 || k === 4 || k === 5) out.push(tx("num", PX(0.1 * k), YB + 13, t.num(0.1 * k, 1)));   // the 0 of F serves both
      }
      out.push(ln("ref", X0, PY(1), X1, PY(1)));
      var cur = [], top = 0, tt = 0;
      for (i = 0; i <= n; i += 5) {
        var fw = 1000 * v.k * (L0 - p[i][3]) / (M * G);
        if (fw > top) { top = fw; tt = p[i][0]; }
        cur.push(f(PX(p[i][0])) + "," + f(PY(Math.max(fw, 0))));
      }
      cur.push(f(PX(r.tc)) + "," + f(PY(0)));
      out.push('<polyline class="path" fill="none" points="' + cur.join(" ") + '"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push('<circle class="dot" cx="' + f(PX(r.low[2])) + '" cy="' + f(PY(m.fw)) + '" r="3"/>');
      var px = PX(r.low[2]), lx = px + 6, an = "start";
      if (lx + 26 > X1) { lx = px - 6; an = "end"; }
      out.push(tx("num", lx, PY(m.fw) - 4, t.num(m.fw, 2), an));
      out.push(tx("lab", PX(r.tc) + 3, YB - 5, it("t") + sub("c"), "start"));
      out.push(tx("lab", X0 + 4, YT - 12, it("F") + "/" + it("mg"), "start"));
      out.push(tx("lab", X1, YB + 28, it("t") + " (s)", "end"));
      return out.join("");
    },
  };
})());
