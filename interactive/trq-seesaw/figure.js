/* S15, chapter 9, fig:trq-seesaw (03-trq-balance.md, ex:trq-seesaw), the moving version of the still
   figs/S15/s15-09-seesaw.py. A uniform board 5.0 m long, of mass 20 kg, turns about a pivot at its middle. A child of
   mass m1 sits r1 to the left of the pivot and a child of mass m2 sits r2 to the right. About the axis at the pivot,
   counterclockwise positive seen from the front, the torques are tau1 = +m1 g r1 and tau2 = -m2 g r2; the weight of
   the board acts at the pivot and gives no torque. The board balances when tau1 + tau2 = 0, that is m1 r1 = m2 r2
   (eq:trq-torque-balance). The torques are those of the board held level; when they do not add to zero the board is
   drawn turned by a fixed small angle (6 degrees) toward the larger torque, so the tilt shows which way the board
   starts to turn, not how far or how fast. At 6 degrees the lever arms are shorter by half a percent, too little to
   see. The drawing follows the still: the children sit upright on the board, each weight is an arrow straight down
   from the centre of the child (not to scale), dashed lines carry the lines of the weights and of the pivot below the
   ground, and the distances to the pivot are marked there. Under them stand the two torques and their sum, and a
   curved arrow above the axis shows the way of the net torque. At the start values (40 kg at 1.8 m, 30 kg at 2.4 m)
   the board is level, as in the still, with tau1 = 706 N m and tau2 = -706 N m. */
phbFigure("trq-seesaw", (function () {
  var G = 9.81, L = 5.0, MB = 20, TOL = 1e-6;
  var SW = 560, SH = 300, K = 92, PX = 280, GY = 200, YB = 0.62, T = 0.06, ALPHA = 6, FW = 0.72;
  var YA = YB - T / 2, YD = GY + 33;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c +
      '" dy="-3">\u200b</tspan>';
  }
  function rm(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  // a point in metres (x from the pivot, y up from the ground) in the picture
  function P(x, y) { return [PX + K * x, GY - K * y]; }
  // an arrow from (x0, y0) to (x1, y1) in the picture, with a filled head of class hc
  function arrow(c, hc, x0, y0, x1, y1, w, h) {
    var dx = x1 - x0, dy = y1 - y0, n = Math.sqrt(dx * dx + dy * dy), ux = dx / n, uy = dy / n, bx = x1 - h * ux,
      by = y1 - h * uy;
    return ln(c, x0, y0, bx, by, ' style="stroke-width:' + w + '"') +
      pg(hc, [[x1, y1], [bx - uy * h * 0.4, by + ux * h * 0.4], [bx + uy * h * 0.4, by - ux * h * 0.4]]);
  }
  // an arc of radius R round (cx, cy) from a0 to a1 degrees (counterclockwise when a1 > a0) with a head at a1
  function on(cx, cy, R, a) { return [cx + R * Math.cos(a * Math.PI / 180), cy - R * Math.sin(a * Math.PI / 180)]; }
  function arcArrow(cx, cy, R, a0, a1) {
    var s = a1 > a0 ? 1 : -1, h = 9, w = 3.6, b = a1 - s * (h / R) * 180 / Math.PI, p0 = on(cx, cy, R, a0);
    var p1 = on(cx, cy, R, b), tip = on(cx, cy, R, a1), ux = tip[0] - p1[0], uy = tip[1] - p1[1];
    var n = Math.sqrt(ux * ux + uy * uy); ux /= n; uy /= n;
    return '<path class="line" d="M ' + f(p0[0]) + " " + f(p0[1]) + " A " + f(R) + " " + f(R) + " 0 0 " +
      (s > 0 ? 0 : 1) + " " + f(p1[0]) + " " + f(p1[1]) + '" style="fill:none;stroke-width:1.4"/>' +
      pg("fill-ink head", [tip, [p1[0] - uy * w, p1[1] + ux * w], [p1[0] + uy * w, p1[1] - ux * w]]);
  }
  // a child who sits on the board with the hip at (x, y) m and the height h m, facing +x (s = 1) or -x, as the
  // sitter of the still (figs/S15/_s15_08a.py); the shin stops above the ground. Gives back the centre of the child.
  function sitter(out, x, y, h, s) {
    var hip = [x, y], neck = [x + 0.03 * s * h, y + 0.42 * h], head = [neck[0] + 0.01 * s * h, neck[1] + 0.10 * h];
    var knee = [x + 0.26 * s * h, y], foot = [knee[0] + 0.03 * s * h, Math.max(y - 0.26 * h, 0.04)];
    var sh = [x + 0.025 * s * h, y + 0.36 * h], hand = [sh[0] + 0.26 * s * h, sh[1] - 0.12 * h];
    [[hip, neck], [hip, knee], [knee, foot], [sh, hand]].forEach(function (q) {
      var a = P(q[0][0], q[0][1]), b = P(q[1][0], q[1][1]);
      out.push(ln("line", a[0], a[1], b[0], b[1], ' style="stroke-width:2;stroke-linecap:round"'));
    });
    var c = P(head[0], head[1]);
    out.push(circ("body", c[0], c[1], K * 0.085 * h, ' style="stroke-width:1.4"'));
    return { c: [x, y + 0.18 * h], top: head[1] + 0.085 * h };
  }
  function tauText(c, i, v, t) {
    return sym(c, "\u03c4", i) + rm(c, " = " + (Math.abs(v) < 0.05 ? "0" : (v > 0 ? "+" : "\u2212") +
      t.num(Math.abs(v), 0) + " N m"));
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var Fg1 = v.m1 * G, Fg2 = v.m2 * G, t1 = v.r1 > 0 ? Fg1 * v.r1 : 0, t2 = v.r2 > 0 ? -(Fg2 * v.r2) : 0;
      var d = v.m1 * v.r1 - v.m2 * v.r2, net = Math.abs(d) < TOL ? 0 : t1 + t2, say;
      if (v.r1 < TOL && v.r2 < TOL) say = "pivots";
      else if (net === 0) say = Math.abs(v.m1 - v.m2) < TOL ? "same" : "balanced";
      else if (v.r2 < TOL) say = "pivot2";
      else if (v.r1 < TOL) say = "pivot1";
      else if (net > 0) say = v.m1 < v.m2 ? "leftlight" : "left";
      else say = v.m2 < v.m1 ? "rightlight" : "right";
      return { Fg1: Fg1, Fg2: Fg2, Fgb: MB * G, t1: t1, t2: t2, net: net, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], A = "num";
      var a = m.net > 0 ? ALPHA : m.net < 0 ? -ALPHA : 0, ca = Math.cos(a * Math.PI / 180),
        sa = Math.sin(a * Math.PI / 180);
      // a point of the board, u along it from the axis (left negative) and w across it, turned by a about the axis
      function B(u, w) { return [u * ca - w * sa, YA + u * sa + w * ca]; }
      function Bp(u, w) { var q = B(u, w); return P(q[0], q[1]); }
      // the ground, the pivot under the board, the level of the axis (dotted) when the board is turned, the board
      out.push(pg("ground", [[20, GY], [SW - 20, GY], [SW - 20, GY + 7], [20, GY + 7]]));
      out.push(ln("line", 20, GY, SW - 20, GY, ' style="stroke-width:1.2"'));
      var w0 = P(0, YB - T), wl = P(-0.25, 0), wr = P(0.25, 0);
      out.push(pg("ground", [w0, wl, wr], ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"'));
      if (a !== 0) {
        var l0 = P(-L / 2 - 0.1, YA), l1 = P(L / 2 + 0.1, YA);
        out.push(ln("muted", l0[0], l0[1], l1[0], l1[1], ' style="stroke-dasharray:4 3;stroke-width:1"'));
      }
      out.push(pg("ground", [Bp(-L / 2, -T / 2), Bp(L / 2, -T / 2), Bp(L / 2, T / 2), Bp(-L / 2, T / 2)],
        ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"'));
      // the children, the bigger the heavier (height as the cube root of the mass, 1.45 m for 40 kg as in the still)
      var h1 = 1.45 * Math.cbrt(v.m1 / 40), h2 = 1.45 * Math.cbrt(v.m2 / 40), q1 = B(-v.r1, T / 2), q2 = B(v.r2, T / 2);
      var c1 = sitter(out, q1[0], q1[1], h1, 1), c2 = sitter(out, q2[0], q2[1], h2, -1);
      var ax = P(0, YA);
      out.push(circ("body", ax[0], ax[1], 4.6, ' style="stroke-width:1.2"'), circ("dot", ax[0], ax[1], 1.3));
      // the weights straight down from the centres, the dashed lines of the weights and the pivot under the ground
      [[c1, -1, "1"], [c2, 1, "2"]].forEach(function (k) {
        // the label F_g beside the head of the arrow, below the board
        var c = k[0].c, len = Math.min(FW, c[1] - 0.08), p0 = P(c[0], c[1]), p1 = P(c[0], c[1] - len);
        out.push(circ("dot", p0[0], p0[1], 2));
        out.push(arrow("force", "force head", p0[0], p0[1], p1[0], p1[1], 2, 10));
        out.push(ln("muted", p1[0], p1[1] + 4, p1[0], YD + 6, ' style="stroke-dasharray:4 3;stroke-width:0.8"'));
        out.push(tx(A, p1[0] + k[1] * 6, p1[1] - 4, sym(A, "F", "g" + k[2]), k[1] < 0 ? "end" : "start"));
      });
      out.push(ln("muted", PX, GY + 7, PX, YD + 6, ' style="stroke-dasharray:4 3;stroke-width:0.8"'));
      // the masses above the heads, moved apart when the children are close
      var x1 = P(q1[0], 0)[0], x2 = P(q2[0], 0)[0], y1 = P(0, c1.top)[1] - 7, y2 = P(0, c2.top)[1] - 7;
      var m1t = rm(A, t.num(v.m1, 0) + " kg"), m2t = rm(A, t.num(v.m2, 0) + " kg");
      if (x2 - x1 > 58) { out.push(tx(A, x1, y1, m1t), tx(A, x2, y2, m2t)); }
      else {
        var xm = (x1 + x2) / 2, yt = Math.min(y1, y2);
        out.push(tx(A, xm - 4, yt, m1t, "end"), tx(A, xm + 4, yt, m2t, "start"));
      }
      // the distances to the pivot along the line under the ground, and the torques under them
      [[x1, v.r1, -1], [x2, v.r2, 1]].forEach(function (k) {
        var x = k[0], r = k[1], sg = k[2], xm = (x + PX) / 2;
        if (r > TOL) {
          if (Math.abs(x - PX) > 22) out.push(arrow("line", "fill-ink head", xm, YD, x, YD, 1, 7),
            arrow("line", "fill-ink head", xm, YD, PX, YD, 1, 7));
          else out.push(ln("line", x, YD, PX, YD, ' style="stroke-width:1"'));
          var xl = sg < 0 ? Math.min(xm, PX - 24) : Math.max(xm, PX + 24);
          out.push(tx(A, xl, YD + 16, rm(A, t.num(r, 1) + " m")));
        }
        var xt = sg < 0 ? Math.min(xm, PX - 56) : Math.max(xm, PX + 56);
        out.push(tx(A, xt, YD + 36, tauText(A, String(sg < 0 ? 1 : 2), sg < 0 ? m.t1 : m.t2, t)));
      });
      // the sum of the torques, and the way it turns the board as a curved arrow above the axis
      var sl = sym(A, "\u03c4", "1") + rm(A, " + ") + sym(A, "\u03c4", "2") + rm(A, " = " + (m.net === 0 ? "0" :
        (m.net > 0 ? "+" : "\u2212") + t.num(Math.abs(m.net), 0) + " N m"));
      out.push(tx(A, PX, YD + 60, sl));
      if (m.net !== 0) out.push(m.net > 0 ? arcArrow(ax[0], ax[1], 30, 55, 125) : arcArrow(ax[0], ax[1], 30, 125, 55));
      return out.join("");
    }
  };
})());
