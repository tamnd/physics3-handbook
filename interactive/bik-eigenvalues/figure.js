/* B1, chapter 5, fig:bik-eigenvalues. The benchmark bicycle of Meijaard and others (2007), eq:bik-benchmark,
   M q'' + v C1 q' + (g K0 + v^2 K2) q = 0 with q = (lean phi, steer delta), the matrices of figs/B1/b1-05-eigenvalues.py
   and g = 9.81 m/s^2. The eigenvalues are the roots of det(M s^2 + v C1 s + g K0 + v^2 K2) = 0 (eq:bik-eigen), found
   with the Durand-Kerner iteration and polished with Newton steps. The left panel draws them in the complex plane; the
   right panel draws phi(t) and delta(t) after a lean rate of 0.5 rad/s at t = 0 (RK4, step 2 ms, up to 6 s). */
phbFigure("bik-eigenvalues", (function () {
  var M = [[80.81722, 2.31941332208709], [2.31941332208709, 0.29784188199686]];
  var C1 = [[0.0, 33.86641391492494], [-0.85035641456978, 1.68540397397560]];
  var K0 = [[-80.95, -2.59951685249872], [-2.59951685249872, -0.80329488458618]];
  var K2 = [[0.0, 76.59734589573222], [0.0, 2.65431523794604]];
  var G = 9.81, DEG = 180 / Math.PI, W = 320, H = 214;
  var det = M[0][0] * M[1][1] - M[0][1] * M[1][0];
  var MI = [[M[1][1] / det, -M[0][1] / det], [-M[1][0] / det, M[0][0] / det]];

  function pmul(a, b) {   // the product of two polynomials, the coefficients from the power 0 up
    var r = [], i, j;
    for (i = 0; i < a.length + b.length - 1; i++) r.push(0);
    for (i = 0; i < a.length; i++) for (j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
    return r;
  }
  function cmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
  function cdiv(a, b) { var q = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / q, (a[1] * b[0] - a[0] * b[1]) / q]; }
  function peval(p, z) {   // p(z) and p'(z) for a complex z
    var f = [0, 0], d = [0, 0], i;
    for (i = p.length - 1; i >= 0; i--) { d = cmul(d, z); d[0] += f[0]; d[1] += f[1]; f = cmul(f, z); f[0] += p[i]; }
    return [f, d];
  }
  function roots(v) {
    var e = function (i, j) { return [G * K0[i][j] + v * v * K2[i][j], v * C1[i][j], M[i][j]]; };
    var a = pmul(e(0, 0), e(1, 1)), b = pmul(e(0, 1), e(1, 0)), p = [], i, j, it;
    for (i = 0; i < 5; i++) p.push((a[i] - b[i]) / (a[4] - b[4]));
    var z = [[0.4, 0.9], [-0.7, 1.3], [1.1, -0.6], [-1.6, -1.9]];
    for (i = 0; i < 4; i++) { z[i][0] *= 6; z[i][1] *= 6; }
    for (it = 0; it < 400; it++) {
      for (i = 0; i < 4; i++) {
        var q = [1, 0];
        for (j = 0; j < 4; j++) if (j !== i) q = cmul(q, [z[i][0] - z[j][0], z[i][1] - z[j][1]]);
        var s = cdiv(peval(p, z[i])[0], q);
        z[i] = [z[i][0] - s[0], z[i][1] - s[1]];
      }
    }
    for (i = 0; i < 4; i++) for (it = 0; it < 3; it++) {
      var fd = peval(p, z[i]);
      if (fd[1][0] * fd[1][0] + fd[1][1] * fd[1][1] > 1e-20) { var s2 = cdiv(fd[0], fd[1]); z[i] = [z[i][0] - s2[0], z[i][1] - s2[1]]; }
    }
    return z;
  }
  function motion(v) {   // phi and delta in degrees every 20 ms, up to 6 s
    var x = [0, 0, 0.5, 0], dt = 0.002, out = [], n, k;
    function rate(y) {
      var f0 = v * (C1[0][0] * y[2] + C1[0][1] * y[3]) + (G * K0[0][0] + v * v * K2[0][0]) * y[0] + (G * K0[0][1] + v * v * K2[0][1]) * y[1];
      var f1 = v * (C1[1][0] * y[2] + C1[1][1] * y[3]) + (G * K0[1][0] + v * v * K2[1][0]) * y[0] + (G * K0[1][1] + v * v * K2[1][1]) * y[1];
      return [y[2], y[3], -(MI[0][0] * f0 + MI[0][1] * f1), -(MI[1][0] * f0 + MI[1][1] * f1)];
    }
    for (n = 0; n <= 3000; n++) {
      if (n % 10 === 0) out.push([n * dt, x[0] * DEG, x[1] * DEG]);
      var k1 = rate(x), k2 = rate(x.map(function (u, i) { return u + dt / 2 * k1[i]; }));
      var k3 = rate(x.map(function (u, i) { return u + dt / 2 * k2[i]; })), k4 = rate(x.map(function (u, i) { return u + dt * k3[i]; }));
      for (k = 0; k < 4; k++) x[k] += dt / 6 * (k1[k] + 2 * k2[k] + 2 * k3[k] + k4[k]);
      if (Math.abs(x[0]) > 1 || Math.abs(x[1]) > 1) { out.push([(n + 1) * dt, x[0] * DEG, x[1] * DEG]); break; }
    }
    return out;
  }
  var cache = {};

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = roots(v.v), cx = z.filter(function (q) { return Math.abs(q[1]) > 1e-6; });
      var re = z.filter(function (q) { return Math.abs(q[1]) <= 1e-6; }).map(function (q) { return q[0]; })
        .sort(function (a, b) { return b - a; });
      var m = { z: z };
      if (cx.length) { m.sw = cx[0][0]; m.om = Math.abs(cx[0][1]); m.cap = re[0]; m.cas = re[1]; }
      else { m.sw = re[0]; m.om = 0; m.cap = re[2]; m.cas = re[3]; }
      m.T = m.om > 0 ? 2 * Math.PI / m.om : 0;
      m.half = m.sw < 0 ? Math.log(2) / -m.sw : 0;
      m.say = m.om === 0 ? "slow" : m.sw >= 0 ? "grows" : m.cap > 0 ? "capsize" : "stable";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the complex plane: Re from -10 to 6 at 8 px, Im from -12 to 12 at 6 px
      var x0 = 96, y0 = 98;
      function PX(r) { return x0 + 8 * r; }
      function PY(i) { return y0 - 6 * i; }
      out.push('<rect class="fill-soft" x="' + f(PX(0)) + '" y="' + f(PY(12)) + '" width="48" height="144"/>');
      for (k = -10; k <= 6; k += 2) out.push(ln("grid", PX(k), PY(12), PX(k), PY(-12)));
      for (k = -12; k <= 12; k += 4) out.push(ln("grid", PX(-10), PY(k), PX(6), PY(k)));
      out.push(ln("axis", PX(-10), y0, PX(6), y0), ln("axis", x0, PY(12), x0, PY(-12)));
      [-10, -5, 0, 5].forEach(function (r) { out.push(tx("num", PX(r), PY(-12) + 11, String(r).replace("-", "\u2212"))); });
      [-12, 12].forEach(function (i) { out.push(tx("num", x0 - 3, PY(i) + 3.5, String(i).replace("-", "\u2212"), "end")); });
      out.push(tx("num", PX(6) + 3, y0 + 3.5, "Re", "start"), tx("num", x0 + 4, PY(12) - 4, "Im", "start"));
      out.push(tx("num", PX(3), PY(-12) - 4, vi ? "tăng dần" : "growing"));
      // the eigenvalues: the weave filled, the capsize and the castering open; the castering may lie off the left edge
      var wz = m.z.filter(function (q) { return m.om === 0 ? (q[0] === m.sw || q[0] > m.cap + 1e-9) : Math.abs(q[1]) > 1e-6; });
      wz.forEach(function (q) { out.push('<circle class="dot-a" cx="' + f(PX(q[0])) + '" cy="' + f(PY(Math.max(-12, Math.min(12, q[1])))) + '" r="3.2"/>'); });
      // above Im = 9 (from about v = 8.5 m/s, where Re < -2) the name stands level with the point and left of it, clear
      // of the Im axis and its tick 12
      if (m.om > 9) out.push(tx("lab", PX(m.sw) - 6, PY(Math.min(12, m.om)) + 3.5, vi ? "dao động lắc" : "weave", "end"));
      else if (m.om > 0) out.push(tx("lab", PX(m.sw) + (m.sw > 1 ? -6 : 6), PY(m.om) - 6, vi ? "dao động lắc" : "weave",
        m.sw > 1 ? "end" : "start"));
      else out.push(tx("lab", PX(6) - 2, y0 - 20, vi ? "dao động lắc" : "weave", "end"));
      out.push('<circle class="dot" cx="' + f(PX(m.cap)) + '" cy="' + f(y0) + '" r="3"/>');
      out.push(tx("lab", PX(m.cap) - 3, y0 + 14, vi ? "lật nghiêng" : "capsize", "end"));
      if (m.cas >= -10) {
        out.push('<circle class="dot" cx="' + f(PX(m.cas)) + '" cy="' + f(y0) + '" r="3"/>', tx("lab", PX(m.cas), y0 - 9, vi ? "bám vết" : "castering"));
      } else {
        out.push('<path class="fill-ink" d="M ' + f(PX(-10) - 4) + " " + y0 + " l 6 -3.5 l 0 7 Z\"/>");
        out.push(tx("lab", PX(-10) - 10, y0 - 9, (vi ? "bám vết " : "castering ") + t.num(m.cas, 1).replace("-", "\u2212"), "start"));
      }
      // the lean and the steer after the push, from 0 to 6 s at 23 px, from -10 to 10 degrees at 7 px
      var key = v.v.toFixed(2), run = cache[key] || (cache[key] = motion(v.v));
      var tx0 = 178, ty0 = 98;
      function TX(s) { return tx0 + 23 * s; }
      function TY(a) { return ty0 - 7 * a; }
      for (k = 0; k <= 6; k++) out.push(ln("grid", TX(k), TY(10), TX(k), TY(-10)));
      for (k = -10; k <= 10; k += 5) out.push(ln("grid", TX(0), TY(k), TX(6), TY(k)));
      out.push(ln("axis", TX(0), ty0, TX(6), ty0), ln("axis", TX(0), TY(10), TX(0), TY(-10)));
      [2, 4, 6].forEach(function (s) { out.push(tx("num", TX(s), TY(-10) + 11, String(s))); });
      out.push(tx("num", TX(3), TY(-10) + 24, '<tspan class="it">t</tspan>' + (vi ? " (s), sau cú đẩy" : " (s), after the push")));
      [-10, 10].forEach(function (a) { out.push(tx("num", TX(0) - 3, TY(a) + 3.5, String(a).replace("-", "\u2212"), "end")); });
      out.push(tx("num", TX(0) - 3, TY(0) + 3.5, "0°", "end"));
      [[1, "path", (vi ? "nghiêng" : "lean") + ' <tspan class="it">φ</tspan>'], [2, "alt", (vi ? "lái" : "steer") + ' <tspan class="it">δ</tspan>']].forEach(function (c, ci) {
        var pts = [], last = null;
        for (k = 0; k < run.length; k++) {
          var a = run[k][c[0]];
          if (Math.abs(a) > 10) break;
          pts.push(f(TX(run[k][0])) + "," + f(TY(a)));
          last = run[k];
        }
        out.push('<polyline class="' + c[1] + '" fill="none" points="' + pts.join(" ") + '"/>');
        out.push(tx("lab", TX(6) - 52, TY(10) - 6 - 11 * (1 - ci), c[2], "start"));
        out.push(ln(c[1], TX(6) - 70, TY(10) - 9 - 11 * (1 - ci), TX(6) - 56, TY(10) - 9 - 11 * (1 - ci)));
      });
      if (run[run.length - 1][0] < 5.99 || Math.abs(run[run.length - 1][1]) > 10)
        out.push(tx("num", TX(3), TY(-10) - 4, vi ? "xe đổ" : "the bicycle falls"));
      out.push(tx("num", 8, 12, '<tspan class="it">v</tspan> = ' + t.num(v.v, 1) + " m/s", "start"));
      return out.join("");
    },
  };
})());
