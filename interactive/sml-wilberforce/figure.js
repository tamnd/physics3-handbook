/* M3, chapter 6, fig:sml-exchange. The Wilberforce pendulum of @ex:sml-wilberforce-detune and the lab: m = 0.10 kg,
   k = 5.0 N/m, so omega_z = 7.071 rad/s, and the coupling beta = 2.22 s^-2 that gives a beat of 20.0 s at the tuning
   (beta = d sqrt(omega_z^2 - d^2/4) with d = 2 pi/20 s). The reader sets omega_theta/omega_z, which the nuts set in
   the lab, and the time. The bob starts with a bounce of 3 cm and no turn. In the coordinates sqrt(m) z and
   sqrt(I) theta the stiffness matrix has rows (omega_z^2, beta) and (beta, omega_theta^2) (eq:sml-wilberforce-modes),
   and the motion is the sum of its two modes. The turn in radians uses I = k_theta/omega_theta^2 with
   k_theta = 6.5e-4 N m, as in the text: at the tuning the turn reaches 2.63 rad. The strips draw the bounce z and the
   turn theta over 40 s, grey for the whole motion and red up to the time of the slider. At the ratio 1 and 0.98 the
   bounce is panel (a) of the still picture, figs/M3/m3-06-exchange.py, which draws its size. */
phbFigure("sml-wilberforce", (function () {
  var M = 0.10, K = 5.0, KTH = 6.5e-4, Z0 = 3, TB0 = 20;       // kg, N/m, N m, cm, s
  var WZ = Math.sqrt(K / M), D0 = 2 * Math.PI / TB0, BETA = D0 * Math.sqrt(WZ * WZ - D0 * D0 / 4);
  var W = 340, H = 250, X0 = 150, XS = 4.4, TMAX = 40;        // strips: t = 0 at X0, 4.4 px per second
  var STRIPS = [{ y: 62, h: 30, r: 3.3, n: "z", u: "cm", tick: 3 },
                { y: 152, h: 30, r: 3.0, n: "θ", u: "rad", tick: 2 }];
  // the bob: its place at rest and px per cm of bounce; the rod of 10 cm is 84 px wide, so the bob of 16 mm is 14 px
  // wide and the pairs of nuts at 3.44 cm sit 29 px from the axis
  var XB = 56, YB = 118, PXCM = 6, ROD = 42, NUT = 29;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function modes(ratio) {
    var wt = ratio * WZ, wb = (WZ * WZ + wt * wt) / 2, d = (WZ * WZ - wt * wt) / 2, s = Math.sqrt(d * d + BETA * BETA);
    var lp = wb + s, ex = BETA, ey = lp - WZ * WZ, n = Math.sqrt(ex * ex + ey * ey);
    return { wt: wt, d: d, s: s, wp: Math.sqrt(lp), wm: Math.sqrt(wb - s), cx: ex / n, cy: ey / n };
  }
  // the bounce (cm) and the turn (rad) at the time t, from a bounce of Z0 and no turn
  function motion(p, t) {
    var cp = Math.cos(p.wp * t), cm = Math.cos(p.wm * t), c2 = p.cx * p.cx, s2 = p.cy * p.cy;
    var u = c2 * cp + s2 * cm, v = p.cx * p.cy * (cp - cm);
    var scale = Math.sqrt(M * p.wt * p.wt / KTH) * Z0 / 100;
    return [Z0 * u, scale * v];
  }
  function spring(x, ya, yb) {
    var pts = [f(x) + "," + f(ya)], a = ya + 5, b = yb - 5, n = 18, k;
    pts.push(f(x) + "," + f(a));
    for (k = 1; k < n; k++) pts.push(f(x + (k % 2 ? -7 : 7)) + "," + f(a + (b - a) * k / n));
    pts.push(f(x) + "," + f(b), f(x) + "," + f(yb));
    return '<polyline class="axis" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = modes(v.ratio), share = BETA * BETA / (BETA * BETA + p.d * p.d), q = motion(p, v.t);
      var tb = 2 * Math.PI / (p.wp - p.wm);
      var say = Math.abs(v.ratio - 1) < 0.001 ? "tuned" : share >= 0.5 ? "near" : "far";
      return { ratio: v.ratio, t: v.t, beta: BETA, wp: p.wp, wm: p.wm, tb: tb, th: tb / 2, share: 100 * share,
               low: 100 * Math.abs(p.d) / p.s, z: q[0], ang: q[1], say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i;
      var p = modes(v.ratio), T1 = X0 + XS * TMAX;
      // the bob: the broom handle, the spring, the bob and the rod with its nuts, seen from the side
      var yb = YB + PXCM * m.z, c = Math.cos(m.ang), s = Math.sin(m.ang);
      out.push('<circle class="body" cx="' + XB + '" cy="16" r="7"/>');
      out.push(ln("ref", XB - 34, YB, XB + 34, YB));
      out.push(spring(XB, 23, yb - 15));
      out.push('<rect class="body" x="' + f(XB - 7) + '" y="' + f(yb - 15) + '" width="14" height="30"/>');
      out.push(ln("line", XB - ROD * c, yb, XB + ROD * c, yb));
      [-1, 1].forEach(function (g) {
        var xn = XB + g * NUT * c;
        out.push('<rect class="' + (g * s > 0 ? "soft" : "body") + '" x="' + f(xn - 3) + '" y="' + f(yb - 5) +
          '" width="6" height="10"/>');
      });
      out.push('<circle class="dot-a" cx="' + f(XB + ROD * c) + '" cy="' + f(yb) + '" r="3"/>');
      out.push(tx("lab", XB, 224, '<tspan class="it">θ</tspan> = ' + t.num(m.ang, 1).replace("-", "\u2212") + " rad"));
      out.push(tx("lab", XB, 242, '<tspan class="it">z</tspan> = ' + t.num(m.z, 1).replace("-", "\u2212") + " cm"));
      // the strips: the whole motion in grey, the past in red
      var all = [[], []], past = [[], []];
      for (k = 0; k <= 1600; k++) {
        var tt = TMAX * k / 1600, q = motion(p, tt);
        for (i = 0; i < 2; i++) {
          var pt = f(X0 + XS * tt) + "," + f(STRIPS[i].y - STRIPS[i].h * q[i] / STRIPS[i].r);
          all[i].push(pt);
          if (tt <= v.t + 1e-9) past[i].push(pt);
        }
      }
      var now = motion(p, v.t);
      for (k = 1; k <= 4; k++) out.push(ln("grid", X0 + XS * 10 * k, STRIPS[0].y - 34, X0 + XS * 10 * k, STRIPS[1].y + 34));
      STRIPS.forEach(function (st, j) {
        out.push(ln("axis", X0, st.y, T1 + 4, st.y), ln("axis", X0, st.y - st.h - 3, X0, st.y + st.h + 3));
        [-1, 1].forEach(function (g) {
          var y = st.y - g * st.h * st.tick / st.r;
          out.push(ln("tick", X0 - 3, y, X0, y), tx("num", X0 - 5, y + 3.5, (g < 0 ? "−" : "") + st.tick, "end"));
        });
        out.push(tx("lab", 118, st.y - 1, '<tspan class="it">' + st.n + "</tspan>", "start"),
                 tx("num", 118, st.y + 12, st.u, "start"));
        out.push('<polyline class="muted" points="' + all[j].join(" ") + '"/>');
        var pts = past[j].slice();
        pts.push(f(X0 + XS * v.t) + "," + f(st.y - st.h * now[j] / st.r));
        if (pts.length > 1) out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
        out.push('<circle class="dot-a" cx="' + f(X0 + XS * v.t) + '" cy="' + f(st.y - st.h * now[j] / st.r) +
          '" r="2.6"/>');
      });
      var ya = STRIPS[1].y + 40;
      out.push(ln("axis", X0, ya, T1 + 4, ya));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", X0 + XS * 10 * k, ya, X0 + XS * 10 * k, ya + 3),
                 tx("num", X0 + XS * 10 * k, ya + 14, String(10 * k)));
      }
      out.push(tx("lab", W - 4, ya + 30, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(ln("ref", X0 + XS * v.t, STRIPS[0].y - 34, X0 + XS * v.t, STRIPS[1].y + 34));
      return out.join("");
    },
  };
})());
