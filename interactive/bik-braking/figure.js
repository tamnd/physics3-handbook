/* B1, chapter 5, fig:bik-brake. A rider and a bicycle that slow down with the front brake, from the side, the
   front to the right, drawn as figs/B1/_b1_05b.py side(): the back contact at (0, 0), the front contact at (w, 0),
   wheels of radius 0.34 m, a head angle of 72 degrees and a trail of 0.06 m, in metres at 100 px. The forces are
   drawn to one scale, 0.6 m (60 px) for the weight m g: F_N,R = max(0, m (g b - a h)/w) (eq:bik-rear-load),
   F_N,F = m g - F_N,R and F_f,F = m a. When a > g b/h the bicycle is drawn turned forward about the front axle,
   with the back wheel off the ground. When mu_s g < g b/h and a > mu_s g the front tyre slides; the sliding
   friction is not more than mu_s m g, so mu_s g is the upper limit of the deceleration, and the loads and the
   friction are drawn at this upper limit. The plot on the right draws F_N,F and F_N,R against a from 0 to 7 m/s^2. */
phbFigure("bik-braking", (function () {
  var G = 9.81, M = 80, WB = 1.0, HC = 1.1, B = 0.6, R = 0.34, RAD = Math.PI / 180;
  var W = 320, H = 216, K = 100, OX = 50, OY = 192, S = 0.6 / (M * G), AMAX = G * B / HC;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function ts(c, x, y, s, w, anchor) {   // a name with tspans, set from its left end: w is its width in px
    return tx(c, anchor === "end" ? x - w : anchor === "start" ? x : x - w / 2, y, s, "start");
  }
  function F(s) { return '<tspan class="it">F</tspan><tspan class="sub" dy="3">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      // the lower of the two limits comes first; when the tyre slides, the bicycle slows at mu_s g
      var say = v.a <= Math.min(AMAX, v.mu * G) ? "holds" : v.mu * G < AMAX ? "slide" : "lift";
      var ae = say === "slide" ? v.mu * G : v.a, nr = Math.max(0, M * (G * B - ae * HC) / WB);
      return { ae: ae, nr: nr, nf: M * G - nr, ff: M * ae, pct: Math.round(100 * v.a / (v.mu * G)),
        fmax: Math.round(v.mu * M * G), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var al = m.say === "lift" ? -Math.min(14, 4 + 10 * (v.a - AMAX)) * RAD : 0, ca = Math.cos(al), sa = Math.sin(al);
      function P(x, y) {   // a point of the bicycle in metres, turned by al about the front axle, in px
        var dx = x - WB, dy = y - R;
        return [OX + K * (WB + dx * ca - dy * sa), OY - K * (R + dx * sa + dy * ca)];
      }
      function pl(c, pts, extra) {
        return '<polyline class="' + c + '" fill="none"' + (extra || "") + ' points="' +
          pts.map(function (q) { var p = P(q[0], q[1]); return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
      }
      // the ground
      for (k = 4; k <= 200; k += 12) out.push(ln("tick", k, OY, k - 5, OY + 7));
      out.push(ln("line", 0, OY, 204, OY));
      // the bicycle
      var th = 72 * RAD, ux = -Math.cos(th), uy = Math.sin(th), gp = [WB + 0.06, 0];
      function ax(y) { return [gp[0] + y / uy * ux, y]; }
      [[0, R], [WB, R]].forEach(function (q) {
        var p = P(q[0], q[1]);
        out.push('<circle class="line" fill="none" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + f(K * R) + '"/>',
          '<circle class="muted" fill="none" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + f(K * (R - 0.03)) + '"/>');
      });
      var a = [0, R], fr = [WB, R], bb = [0.41 * WB, 0.28], seat = [0.28 * WB, 0.86], hb = ax(0.66), ht = ax(0.86);
      [[a, bb], [a, seat], [bb, seat], [seat, ht], [bb, hb]].forEach(function (q) { out.push(pl("line", q)); });
      out.push(pl("line", [hb, ht], ' style="stroke-width:2.6"'), pl("line", [hb, ax(R + 0.12), fr]));
      var stem = ax(1.0), bar = [stem[0] + 0.07, stem[1] - 0.01];
      out.push(pl("line", [ht, stem, bar]), pl("line", [[seat[0] - 0.08, seat[1] + 0.03], [seat[0] + 0.07, seat[1] + 0.03]], ' style="stroke-width:2.4"'));
      // the rider
      var hip = [seat[0], seat[1] + 0.06], sh = [hip[0] + 0.29 * WB, hip[1] + 0.44], hd = P(sh[0] + 0.10, sh[1] + 0.11);
      out.push(pl("muted", [hip, sh], ' style="stroke-width:1.6"'), pl("muted", [sh, [(sh[0] + bar[0]) / 2 + 0.02, (sh[1] + bar[1]) / 2 + 0.02], bar]));
      out.push(pl("muted", [hip, [bb[0] + 0.16, bb[1] + 0.36], [bb[0] + 0.06, bb[1] - 0.06]], ' style="stroke-width:1.3"'));
      out.push('<circle class="muted" style="fill:#fff" cx="' + f(hd[0]) + '" cy="' + f(hd[1]) + '" r="' + f(K * 0.085) + '"/>');
      // the centre of mass, the weight and the forces of the ground
      var cm = P(WB - B, HC), fc = [OX + K * WB, OY], bc = P(0, 0);
      out.push('<circle class="fill-ink" cx="' + f(cm[0]) + '" cy="' + f(cm[1]) + '" r="3.2"/>');
      out.push(arrow("vel", cm[0], cm[1], cm[0], cm[1] + K * M * G * S),
        tx("lab", cm[0] + 6, cm[1] + K * M * G * S - 2, '<tspan class="it">m</tspan><tspan class="it">g</tspan>', "start"));
      out.push(arrow("vel", fc[0], fc[1], fc[0], fc[1] - K * m.nf * S), tx("lab", fc[0] + 6, fc[1] - K * m.nf * S + 10, F("N,F"), "start"));
      // the name of F_N,R under the back contact, clear of the back wheel
      if (m.nr > 0.5) out.push(arrow("vel", bc[0], bc[1], bc[0], bc[1] - K * m.nr * S), ts("lab", bc[0], bc[1] + 16, F("N,R"), 19));
      var fl = K * m.ff * S;
      if (fl > 0.5) out.push(arrow("force", fc[0], fc[1] + 1, fc[0] - fl, fc[1] + 1), tx("lab", fc[0] - fl / 2, fc[1] + 16, F("f,F")));
      if (m.say === "slide") out.push(tx("num", fc[0], 14, vi ? "lốp trước trượt" : "the front tyre slides", "end"));
      if (m.say === "lift") out.push(tx("num", fc[0], 14, vi ? "bánh sau nhấc lên" : "the back wheel lifts", "end"));
      // the plot of the two loads against a
      var x0 = 228, y0 = 176;
      function QX(q) { return x0 + 12 * q; }
      function QY(n) { return y0 - 0.17 * n; }
      for (k = 0; k <= 7; k++) out.push(ln("grid", QX(k), QY(0), QX(k), QY(800)));
      for (k = 0; k <= 800; k += 200) out.push(ln("grid", QX(0), QY(k), QX(7), QY(k)));
      out.push(ln("axis", QX(0), QY(0), QX(7), QY(0)), ln("axis", QX(0), QY(0), QX(0), QY(800)));
      [0, 400, 800].forEach(function (n) { out.push(tx("num", QX(0) - 3, QY(n) + 3.5, String(n), "end")); });
      [0, 2, 4, 6].forEach(function (q) { out.push(tx("num", QX(q), y0 + 11, String(q))); });
      out.push(ts("num", QX(3.5), y0 + 23, '<tspan class="it">a</tspan> (m/s²)', 38),
        ts("num", QX(0) - 3, QY(800) - 12, F("N") + '<tspan dy="-3"> (N)</tspan>', 28, "end"));
      // the names of the two limits stand above the top ends of their lines; when the two lines are close, the
      // names move apart, the lower limit to the left and the higher to the right
      var gbh = '<tspan class="it">g</tspan> <tspan class="it">b</tspan>/<tspan class="it">h</tspan>', wg = 22;
      var mug = '<tspan class="it">μ</tspan><tspan class="sub" dy="3">s</tspan><tspan dy="-3"> <tspan class="it">g</tspan></tspan>', wm = 18;
      var xg = QX(AMAX), yl = QY(800) - 4;
      out.push(ln("ref", xg, QY(0), xg, QY(800)));
      if (v.mu * G <= 7) {
        var xm = QX(v.mu * G);
        out.push(ln("ref", xm, QY(0), xm, QY(800)));
        if (Math.abs(xm - xg) >= (wg + wm) / 2 + 5) out.push(ts("num", xg, yl, gbh, wg), ts("num", xm, yl, mug, wm));
        else {
          var lo = xm < xg, mid = (xm + xg) / 2;
          mid = Math.min(mid, W - 2 - (lo ? wg : wm) - 3);
          out.push(ts("num", mid - 3, yl, lo ? mug : gbh, lo ? wm : wg, "end"), ts("num", mid + 3, yl, lo ? gbh : mug, lo ? wg : wm, "start"));
        }
      } else out.push(ts("num", xg, yl, gbh, wg));
      var pf = [], pr = [];
      for (k = 0; k <= 70; k++) {
        var q = k / 10, nr = Math.max(0, M * (G * B - q * HC) / WB);
        pf.push(f(QX(q)) + "," + f(QY(M * G - nr))); pr.push(f(QX(q)) + "," + f(QY(nr)));
      }
      out.push('<polyline class="path" fill="none" points="' + pf.join(" ") + '"/>', '<polyline class="alt" fill="none" points="' + pr.join(" ") + '"/>');
      // each name beside its own line from a = 1.1 to 2.7, away from the crossing at a = 0.9 and left of both limit
      // lines (mu_s g is 2.94 m/s^2 or more, g b/h is 5.35 m/s^2): F_N,F above the rising line, F_N,R below the falling one
      var n27 = M * (G * B - 2.7 * HC) / WB;
      out.push(ts("lab", QX(2.7), QY(M * G - n27) - 4, F("N,F"), 19, "end"), ts("lab", QX(1.1), QY(n27) + 12, F("N,R"), 19, "start"));
      out.push('<circle class="dot-a" cx="' + f(QX(m.ae)) + '" cy="' + f(QY(m.nf)) + '" r="3"/>', '<circle class="dot-a" cx="' + f(QX(m.ae)) + '" cy="' + f(QY(m.nr)) + '" r="3"/>');
      return out.join("");
    },
  };
})());
