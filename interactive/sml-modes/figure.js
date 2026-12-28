/* M3, chapter 6, fig:sml-start. The two pendulums of @ex:sml-pendulums and @ex:sml-start: one length l = 0.50 m,
   bobs m1 = 0.20 kg and m2 = 0.30 kg, joined by a spring k. The modes are (1, 1) at omega1 = sqrt(g/l) and
   (m2, -m1) at omega2 = sqrt(g/l + k/mu), mu = m1 m2/(m1 + m2) (eq:sml-pendulums). The reader picks the start, from
   rest: mode 1 (both bobs 3 cm out), mode 2 (the light bob 3 cm out, the heavy one 2 cm the other way), or the light
   bob 4 cm out and the heavy one held at zero, as in @ex:sml-start. With c1 = (m1 x1 + m2 x2)/(m1 + m2) and
   c2 = (x1 - x2)/(m1 + m2), x = c1 (1, 1) cos(omega1 t) + c2 (m2, -m1) cos(omega2 t). The strips draw x1 and x2 over
   8 s, grey for the whole motion and red up to the time of the slider. At the start values (start 3, k = 2.0 N/m,
   8 s) they are the still picture, figs/M3/m3-06-start.py. The bobs swing 2.5 times their size. */
phbFigure("sml-modes", (function () {
  var G = 9.81, L = 0.5, M1 = 0.2, M2 = 0.3;
  var W = 340, H = 262, X0 = 46, XS = 35, TMAX = 8;            // strips: t = 0 at X0, 35 px per second
  var STRIPS = [{ y: 128, h: 22, r: 4.4, s: "1", tick: 4 }, { y: 184, h: 22, r: 4.4, s: "2", tick: 4 }];
  var P1 = 140, P2 = 220, TOP = 10, LEN = 66, PXCM = 5, R1 = 8, R2 = 8 * Math.pow(M2 / M1, 1 / 3);

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sym(n, s) { return '<tspan class="it">' + n + '</tspan><tspan class="sub" dy="3">' + s + "</tspan>"; }
  function spring(xa, xb, y) {
    var pts = [f(xa) + "," + f(y)], a = xa + 4, b = xb - 4, n = 12, k;
    pts.push(f(a) + "," + f(y));
    for (k = 1; k < n; k++) pts.push(f(a + (b - a) * k / n) + "," + f(y + (k % 2 ? -4 : 4)));
    pts.push(f(b) + "," + f(y), f(xb) + "," + f(y));
    return '<polyline class="axis" points="' + pts.join(" ") + '"/>';
  }
  function starts(s) { return s === 1 ? [3, 3] : s === 2 ? [3, -3 * M1 / M2] : [4, 0]; }
  function motion(s, w1, w2, t) {
    var x0 = starts(s), c1 = (M1 * x0[0] + M2 * x0[1]) / (M1 + M2), c2 = (x0[0] - x0[1]) / (M1 + M2);
    var a = c1 * Math.cos(w1 * t), b = c2 * Math.cos(w2 * t);
    return [a + M2 * b, a - M1 * b];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mu = M1 * M2 / (M1 + M2), w1 = Math.sqrt(G / L), w2 = Math.sqrt(G / L + v.k / mu);
      var p = motion(v.start, w1, w2, v.t), tb = 2 * Math.PI / (w2 - w1);
      var say = v.start === 1 ? "mode1" : v.start === 2 ? "mode2" : "beat";
      return { w1: w1, w2: w2, tb: tb, k: v.k, t: v.t, x1: p[0], x2: p[1], say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i;
      var T1 = X0 + XS * TMAX;
      // the ceiling, the two pendulums at the time of the slider and the spring between the bobs
      out.push('<rect class="ground" x="' + f(P1 - 40) + '" y="' + f(TOP - 5) + '" width="160" height="5"/>');
      var bobs = [[P1, m.x1, R1, "1"], [P2, m.x2, R2, "2"]].map(function (b) {
        var dx = PXCM * b[1], y = TOP + Math.sqrt(LEN * LEN - dx * dx);
        out.push(ln("ref", b[0], TOP, b[0], TOP + LEN + 12), ln("line", b[0], TOP, b[0] + dx, y));
        return [b[0] + dx, y, b[2], b[3]];
      });
      out.push(spring(bobs[0][0] + bobs[0][2], bobs[1][0] - bobs[1][2], (bobs[0][1] + bobs[1][1]) / 2));
      bobs.forEach(function (b) {
        out.push('<circle class="body" cx="' + f(b[0]) + '" cy="' + f(b[1]) + '" r="' + f(b[2]) + '"/>');
        out.push(tx("num", b[0], b[1] + b[2] + 12, sym("m", b[3])));
      });
      // the strips: grid lines, the zero line, the names, the whole motion in grey and the past in red
      var past = [[], []], all = [[], []];
      for (k = 0; k <= 800; k++) {
        var tt = TMAX * k / 800, p = motion(v.start, m.w1, m.w2, tt);
        for (i = 0; i < 2; i++) {
          var pt = f(X0 + XS * tt) + "," + f(STRIPS[i].y - STRIPS[i].h * p[i] / STRIPS[i].r);
          all[i].push(pt);
          if (tt <= v.t + 1e-9) past[i].push(pt);
        }
      }
      var pe = [m.x1, m.x2];
      for (k = 1; k <= 4; k++) out.push(ln("grid", X0 + XS * 2 * k, STRIPS[0].y - 26, X0 + XS * 2 * k, STRIPS[1].y + 26));
      STRIPS.forEach(function (s, j) {
        out.push(ln("axis", X0, s.y, T1 + 4, s.y), ln("axis", X0, s.y - s.h - 3, X0, s.y + s.h + 3));
        [-1, 1].forEach(function (g) {
          var y = s.y - g * s.h * s.tick / s.r;
          out.push(ln("tick", X0 - 3, y, X0, y), tx("num", X0 - 5, y + 3.5, (g < 0 ? "−" : "") + s.tick, "end"));
        });
        out.push(tx("lab", 6, s.y - 1, sym("x", s.s), "start"), tx("num", 6, s.y + 12, "cm", "start"));
        out.push('<polyline class="muted" points="' + all[j].join(" ") + '"/>');
        var pts = past[j].slice();
        pts.push(f(X0 + XS * v.t) + "," + f(s.y - s.h * pe[j] / s.r));
        if (pts.length > 1) out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
        out.push('<circle class="dot-a" cx="' + f(X0 + XS * v.t) + '" cy="' + f(s.y - s.h * pe[j] / s.r) +
          '" r="2.6"/>');
      });
      var ya = STRIPS[1].y + 30;
      out.push(ln("axis", X0, ya, T1 + 4, ya));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", X0 + XS * 2 * k, ya, X0 + XS * 2 * k, ya + 3),
                 tx("num", X0 + XS * 2 * k, ya + 14, String(2 * k)));
      }
      out.push(tx("lab", W - 4, ya + 28, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(ln("ref", X0 + XS * v.t, STRIPS[0].y - 26, X0 + XS * v.t, STRIPS[1].y + 26));
      return out.join("");
    },
  };
})());
