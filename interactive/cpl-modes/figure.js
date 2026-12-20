/* M2, chapter 4, fig:cpl-mode-traces. Two blocks of m = 0.50 kg between walls, with outer springs k = 50 N/m and a
   coupling spring k_c (@ex:cpl-modes): omega1 = sqrt(k/m) and omega2 = sqrt((k + 2 k_c)/m). The blocks start at rest
   in mode 1 (x1 = x2 = 2 cm), in mode 2 (x1 = -x2 = 2 cm), or with block 1 pulled out by 2 cm and block 2 at zero,
   and move as the sum of the two modes (eq:cpl-general). The reader drags the time from 0 to 3 s: the blocks move on
   the track, and the strips draw x1, x2 and the normal coordinates q1 = x1 + x2 and q2 = x1 - x2. The grey curve is
   the whole motion over 3 s, the red one the part up to the time of the slider. At the start values (mode 1,
   k_c = 10 N/m, 3 s) the strips x1 and x2 are column (a) of the still picture, figs/M2/m2-04-mode-traces.py, and
   with the start 2 they are column (b). The track is drawn with the displacements 8 times their size. */
phbFigure("cpl-modes", (function () {
  var M = 0.5, K = 50, A = 2;                       // kg, N/m, cm
  var W = 340, H = 268, X0 = 46, XS = 88;           // the strips: t = 0 at X0, 88 px per second
  var STRIPS = [                                   // centre, half height in px, half range in cm, name
    { y: 84, h: 17, r: 2.6, n: "x", s: "1", tick: 2 },
    { y: 126, h: 17, r: 2.6, n: "x", s: "2", tick: 2 },
    { y: 168, h: 17, r: 5.2, n: "q", s: "1", tick: 4 },
    { y: 210, h: 17, r: 5.2, n: "q", s: "2", tick: 4 }];
  var TRACK = 46, E1 = 120, E2 = 220, PXCM = 8;    // the floor of the track, the places at rest, px per cm

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sym(n, s) { return '<tspan class="it">' + n + '</tspan><tspan class="sub" dy="3">' + s + "</tspan>"; }
  // a spring from xa to xb at the height y: straight ends and 7 turns of a zigzag
  function spring(xa, xb, y) {
    var pts = [f(xa) + "," + f(y)], a = xa + 4, b = xb - 4, n = 14, k;
    pts.push(f(a) + "," + f(y));
    for (k = 1; k < n; k++) pts.push(f(a + (b - a) * k / n) + "," + f(y + (k % 2 ? -5 : 5)));
    pts.push(f(b) + "," + f(y), f(xb) + "," + f(y));
    return '<polyline class="axis" points="' + pts.join(" ") + '"/>';
  }
  function starts(s) { return s === 1 ? [A, A] : s === 2 ? [A, -A] : [A, 0]; }
  function motion(s, w1, w2, t) {
    var x0 = starts(s), c1 = (x0[0] + x0[1]) * Math.cos(w1 * t), c2 = (x0[0] - x0[1]) * Math.cos(w2 * t);
    return [(c1 + c2) / 2, (c1 - c2) / 2, c1, c2];          // x1, x2, q1, q2
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w1 = Math.sqrt(K / M), w2 = Math.sqrt((K + 2 * v.kc) / M), p = motion(v.start, w1, w2, v.t);
      var tb = w2 > w1 ? 2 * Math.PI / (w2 - w1) : null;
      var say = v.start === 1 ? "mode1" : v.start === 2 ? "mode2" : v.kc > 0 ? "beat" : "free";
      return { w1: w1, w2: w2, tb: tb, th: tb === null ? null : tb / 2, t: v.t, kc: v.kc,
               x1: p[0], x2: p[1], q1: p[2], q2: p[3], say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i;
      var w1 = m.w1, w2 = m.w2, T1 = X0 + XS * 3;
      // the track: two walls, the floor, the places at rest, three springs and two blocks
      out.push('<rect class="ground" x="14" y="' + TRACK + '" width="312" height="5"/>');
      out.push(ln("line", 20, 8, 20, TRACK), ln("line", 320, 8, 320, TRACK));
      out.push(ln("ref", E1, 10, E1, TRACK), ln("ref", E2, 10, E2, TRACK));
      var b1 = E1 + PXCM * m.x1, b2 = E2 + PXCM * m.x2, yb = TRACK - 13;
      out.push(spring(20, b1 - 15, yb), spring(b1 + 15, b2 - 15, yb), spring(b2 + 15, 320, yb));
      out.push('<rect class="body" x="' + f(b1 - 15) + '" y="' + f(yb - 12) + '" width="30" height="24"/>');
      out.push('<rect class="body" x="' + f(b2 - 15) + '" y="' + f(yb - 12) + '" width="30" height="24"/>');
      out.push(tx("lab", b1, yb + 4, "1"), tx("lab", b2, yb + 4, "2"));
      // the strips: grid lines, the zero line, the names, the whole motion in grey and the past in red
      var past = [[], [], [], []], all = [[], [], [], []];
      for (k = 0; k <= 600; k++) {
        var tt = 3 * k / 600, p = motion(v.start, w1, w2, tt);
        for (i = 0; i < 4; i++) {
          var pt = f(X0 + XS * tt) + "," + f(STRIPS[i].y - STRIPS[i].h * p[i] / STRIPS[i].r);
          all[i].push(pt);
          if (tt <= v.t + 1e-9) past[i].push(pt);
        }
      }
      var pe = motion(v.start, w1, w2, v.t);
      for (k = 1; k <= 3; k++) out.push(ln("grid", X0 + XS * k, STRIPS[0].y - 21, X0 + XS * k, STRIPS[3].y + 21));
      STRIPS.forEach(function (s, j) {
        out.push(ln("axis", X0, s.y, T1 + 4, s.y), ln("axis", X0, s.y - s.h - 3, X0, s.y + s.h + 3));
        [-1, 1].forEach(function (g) {
          var y = s.y - g * s.h * s.tick / s.r;
          out.push(ln("tick", X0 - 3, y, X0, y), tx("num", X0 - 5, y + 3.5, (g < 0 ? "−" : "") + s.tick, "end"));
        });
        out.push(tx("lab", 6, s.y - 1, sym(s.n, s.s), "start"), tx("num", 6, s.y + 12, "cm", "start"));
        out.push('<polyline class="muted" points="' + all[j].join(" ") + '"/>');
        var pts = past[j].slice();   // the red curve ends at the time of the slider
        pts.push(f(X0 + XS * v.t) + "," + f(s.y - s.h * pe[j] / s.r));
        if (pts.length > 1) out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
        out.push('<circle class="dot-a" cx="' + f(X0 + XS * v.t) + '" cy="' + f(s.y - s.h * pe[j] / s.r) +
          '" r="2.6"/>');
      });
      // the time axis under the strips, and the line of the time of the slider
      var ya = STRIPS[3].y + 24;
      out.push(ln("axis", X0, ya, T1 + 4, ya));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", X0 + XS * k, ya, X0 + XS * k, ya + 3), tx("num", X0 + XS * k, ya + 14, String(k)));
      }
      out.push(tx("lab", W - 4, ya + 28, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(ln("ref", X0 + XS * v.t, STRIPS[0].y - 21, X0 + XS * v.t, STRIPS[3].y + 21));
      return out.join("");
    },
  };
})());
