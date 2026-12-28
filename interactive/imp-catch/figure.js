/* S15, chapter 6, fig:imp-catch (04-imp-sport.md, ex:imp-egg), the moving version of the still
   figs/S15/s15-06-catch.py. The egg of _s15_06d.py (EGG_*): m = 0.060 kg flies level at v_initial = 5.0 m/s into a
   cupped hand, the direction of the egg (to the right) positive. The hand moves back a distance d with the egg while
   the egg slows steadily to rest. The slider sets the give d, from 1 cm to 30 cm; the example has 2 cm and 20 cm.
   The speed-time graph of a steady stop is a triangle of height v_initial and area d, so by eq:imp-give the stop
   lasts Delta t = 2 d / v_initial. The change of momentum is Delta p = 0 - m v_initial = -0.30 kg m/s for every
   give, and the mean force of the hand on the egg is F_avg = Delta p / Delta t, negative: it points against the
   motion. The weight m g (g = 9.81 N/kg) acts at right angles to the line and is used only as a unit of force.
   The drawing: (a) the egg in the cupped hand, the dashed hand and egg moved back d (4 px for each cm), the double
   arrow of d, the open arrow of v_initial, the push of the hand from the point where it touches the egg, pointing
   back, and the positive direction; (b) the speed of the egg against the time, the shaded triangle of this give and
   the dashed outline of the give of 2 cm for comparison. At the start, 20 cm, the drawing is that of the still. */
phbFigure("imp-catch", (function () {
  var M = 0.060, V = 5.0, G = 9.81, D2 = 2, DSHORT = 5, TOL = 1e-9;
  var SW = 560, SH = 200;
  // (a) the units of the still, 110 px each, x = 0 at the centre of the cup, y = 0.55 on the line of the egg
  var U = 110, XA = 150, YE = 0.55, RX = 0.16, RY = 0.12, PALM = 0.17, K = 4;
  // (b) the time from 0 to 120 ms, the speed from 0 to 6 m/s
  var X0 = 352, XS = 1.3, FY = 160, YT = 36, YS = (FY - YT) / 6;
  var WORDS = {
    push: ["push of the hand", "l\u1ef1c \u0111\u1ea9y c\u1ee7a b\u00e0n tay"],
    pos: ["positive", "chi\u1ec1u d\u01b0\u01a1ng"],
    area: ["shaded area = ", "di\u1ec7n t\u00edch t\u00f4 m\u00e0u = "],
    a: ["(a) the catch", "(a) c\u00fa b\u1eaft"],
    b: ["(b) speed and time", "(b) t\u1ed1c \u0111\u1ed9 v\u00e0 th\u1eddi gian"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pl(c, p, extra) { return '<polyline class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function head(c, x2, y2, ux, uy, h) {
    var w = 0.5 * h, bx = x2 - ux * h, by = y2 - uy * h;
    return pg(c, [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  var ax = function (x) { return XA + U * x; }, ay = function (y) { return 22 + U * (1.05 - y); };
  var X = function (q) { return X0 + XS * q; }, Y = function (q) { return FY - YS * q; };
  // an egg seen from the side, its long axis level, as egg() of _s15_06d.py; sx is the shift in px
  function egg(c, sx, extra) {
    var p = [], k, t;
    for (k = 0; k < 72; k++) {
      t = 2 * Math.PI * k / 72;
      p.push([ax(0) + sx + U * (RX * Math.cos(t) * (1 + 0.12 * Math.cos(t)) - 0.06 * RX), ay(YE) - U * RY * Math.sin(t)]);
    }
    return pg(c, p, extra);
  }
  // a cupped hand, open to the left, its palm at the right of the cup, the forearm going right and down
  function hand(c, sx, extra) {
    var p = [], k, t, x = ax(0) + sx, y = ay(YE), r = U * PALM;
    for (k = 0; k <= 30; k++) {
      t = (-75 + 5 * k) * Math.PI / 180;
      p.push([x + r * Math.cos(t), y - r * Math.sin(t)]);
    }
    return pl(c, p, extra) + ln(c, x + r, y, x + r + 0.3 * U, y + 0.35 * U, extra);
  }
  // the open arrow of a velocity, as open_arrow() of _s15_03a.py: a white shaft outlined in thin ink
  function openArrow(x1, x2, y) {
    var w = 0.035 * U, h = 0.13 * U, b = x2 - h;
    return pg("body", [[x1, y - w], [b, y - w], [b, y - 2.6 * w], [x2, y], [b, y + 2.6 * w], [b, y + w], [x1, y + w]],
      ' style="stroke-width:1"');
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var dt = 2 * (v.d / 100) / V, dp = 0 - M * V, F = dp / dt;
      return { d: v.d, v0: V, dtms: dt * 1000, dp: dp, F: F, w: Math.abs(F) / (M * G),
        say: v.d < DSHORT - TOL ? "short" : "give" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, i, A = "num a", L = K * m.d, dash = ' style="stroke-width:1.4"';
      // (a) the dashed hand and egg where they stop, then the hand and the egg at the touch
      out.push(egg("alt", L));
      out.push(hand("alt", L, dash));
      out.push(egg("body", 0, ' style="stroke-width:1.2"'));
      out.push(hand("line", 0, dash));
      // the give d between the two palms, with its value
      var p1 = ax(PALM), p2 = p1 + L, yd = ay(0.86);
      out.push(ln("muted", p1, ay(YE + 0.24), p1, ay(0.92), ' style="stroke-width:0.8"'));
      out.push(ln("muted", p2, ay(YE + 0.24), p2, ay(0.92), ' style="stroke-width:0.8"'));
      if (L >= 18) {
        out.push(ln("line", p1 + 4, yd, p2 - 4, yd, ' style="stroke-width:0.9"'));
        out.push(head("fill-ink head", p1, yd, -1, 0, 6));
        out.push(head("fill-ink head", p2, yd, 1, 0, 6));
      } else {
        out.push(ln("line", p1 - 14, yd, p1 - 4, yd, ' style="stroke-width:0.9"'));
        out.push(ln("line", p2 + 14, yd, p2 + 4, yd, ' style="stroke-width:0.9"'));
        out.push(head("fill-ink head", p1, yd, 1, 0, 6));
        out.push(head("fill-ink head", p2, yd, -1, 0, 6));
      }
      out.push(tx("num", (p1 + p2) / 2, ay(0.92) - 4, it("num", "d") + " = " + t.num(m.d, 0) + " cm", "middle"));
      // the velocity before the catch, and the push of the hand from the point where it touches the egg
      out.push(openArrow(ax(-0.7), ax(-0.16), yd));
      out.push(tx("num", ax(-0.43), ay(0.92) - 4, sym("num", "v", "initial"), "middle"));
      var x1 = ax(1.06 * RX), x2 = x1 - 0.8 * U;
      out.push(ln("line", x1, ay(YE), x2 + 8, ay(YE), ' style="stroke-width:2.2"'));
      out.push(head("fill-ink head", x2, ay(YE), -1, 0, 10));
      out.push(tx("lab", x2 - 4, ay(YE) + 20, WORDS.push[vi], "middle"));
      out.push(tx(A, x2 - 4, ay(YE) + 35, sym(A, "F", "avg") + " = " + t.num(m.F, 1) + " N", "middle"));
      // the positive direction, the direction of the egg
      out.push(ln("line", 14, ay(-0.14), 62, ay(-0.14), ' style="stroke-width:1"'));
      out.push(head("fill-ink head", 69, ay(-0.14), 1, 0, 7));
      out.push(tx("lab", 40, ay(-0.14) - 6, WORDS.pos[vi], "middle"));
      out.push(tx("lab", ax(0), SH - 4, WORDS.a[vi], "middle"));
      // (b) the speed of the egg against the time
      out.push(pl("axis", [[X0, YT - 10], [X0, FY], [X(124), FY]]));
      for (i = 0; i <= 120; i += 20) {
        out.push(ln("tick", X(i), FY, X(i), FY + 4));
        out.push(tx("num", X(i), FY + 14, t.num(i, 0), "middle"));
      }
      for (i = 0; i <= 6; i += 2) {
        out.push(ln("tick", X0 - 4, Y(i), X0, Y(i)));
        out.push(tx("num", X0 - 6, Y(i) + 3.5, t.num(i, 0), "end"));
      }
      out.push(tx("num", X0 + 6, YT - 10, it("num", "v") + " (m/s)"));
      out.push(tx("num", X(124) + 4, FY + 4, it("num", "t") + " (ms)"));
      var tri = function (ms) { return [[X(0), Y(0)], [X(0), Y(V)], [X(ms), Y(0)]]; };
      out.push(pg("fill-soft", tri(m.dtms)));
      out.push(pl("path", [[X(0), Y(V)], [X(m.dtms), Y(0)]], ' style="stroke-width:1.6"'));
      out.push(pl("alt", tri(2 * D2 / 100 / V * 1000)));
      // the label of this give beside its sloping side, to the right of the outline of 2 cm when the give is shorter
      var lt = Math.max(0.55 * m.dtms, 0.55 * 2 * D2 / 100 / V * 1000);
      out.push(tx(A, X(lt) + 8, Y(0.45 * V) + 2, it(A, "d") + " = " + t.num(m.d, 0) + " cm"));
      // the legend, in the empty corner at the upper right
      var kx = X(30);
      out.push(tx(A, kx, Y(5.6), "\u0394" + it(A, "t") + " = " + t.num(m.dtms, 0) + " ms"));
      out.push(tx("num", kx, Y(5.6) + 14, WORDS.area[vi] + it("num", "d")));
      out.push(pl("alt", [[kx, Y(5.6) + 24], [kx + 18, Y(5.6) + 24]]));
      out.push(tx("num", kx + 22, Y(5.6) + 28, it("num", "d") + " = " + t.num(D2, 0) + " cm"));
      out.push(tx("lab", X(60), SH - 4, WORDS.b[vi], "middle"));
      return out.join("");
    }
  };
})());
