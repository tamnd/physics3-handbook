/* S14, chapter 10, fig:frc-push-box. The box of ex:frc-box-start (BOX_* of figs/S14/_s14_10a.py): m = 10 kg on a
   level floor, mu_s = 0.5, mu_k = 0.4, g = 9.81 m/s^2, so F_N = m g = 98.1 N, the limit of static friction is
   mu_s F_N = 49.05 N and kinetic friction is mu_k F_N = 39.24 N. The reader sets the push F of the hand along the
   floor, and says whether the box is at rest or already sliding before this push.
   At rest: while F is below the limit, static friction matches the push, F_f = F, and a = 0. A push that reaches
   the limit starts the box, as in parts (b) and (d) of the example: the friction drops to mu_k F_N and
   a = (F - mu_k F_N) / m. Sliding: the friction is mu_k F_N whatever the push, so the box speeds up, keeps a steady
   speed (F = 39.24 N, part (c)) or slows down (it then stops, and static friction takes over).
   Left, the scene of the still figs/S14/s14-10-push-box.py: the floor, the box and the hand, and to the right of the
   box the two forces along the floor from a dot, to one scale (K px for each newton): the push in ink and the
   friction of the floor in the accent colour. Over the box, the acceleration while the box slides. Right, the
   friction against the push, as the still figs/S14/s14-10-friction-graph.py, with a dot at the push of the reader.
   At the start values, a push of 30 N on a box at rest, it is panel (a) of the still and part (a) of the example;
   49.05 N gives panels (b) and (c). */
phbFigure("frc-push-box", (function () {
  var G = 9.81, M = 10, MUS = 0.5, MUK = 0.4, FN = M * G, LIM = MUS * FN, KIN = MUK * FN, TOL = 1e-6;
  var W = 520, H = 236;
  var FL = 122, BX = 92, BW = 64, BH = 50;                  // the floor, and the left side, width and height of the box
  var DX = 230, DY = FL - BH / 2, K = 1.2;                  // the dot of the forces along the floor; px for each newton
  var X0 = 352, X1 = 506, Y0 = 196, Y1 = 40, XM = 80, YM = 70;   // the graph: push 0 to 80 N, friction 0 to 70 N
  var HAND = [[-0.5, -0.2], [-0.36, -0.06], [-0.18, -0.005], [0.1, 0.0], [0.2, 0.025], [0.26, 0.07], [0.3, 0.06],
    [0.29, 0.0], [0.22, -0.07], [0.05, -0.11], [-0.2, -0.14], [-0.4, -0.27]];   // the outline of _s14_09a.py
  var NAMES = {
    push: ["push of the hand", "lực đẩy của tay"],
    fric: ["friction of the floor", "lực ma sát của sàn"],
    rest: ["at rest", "đứng yên"],
    slides: ["slides", "trượt"],
    xlab: ["push (N)", "lực đẩy (N)"]
  };
  function GX(F) { return X0 + (X1 - X0) * F / XM; }
  function GY(f) { return Y0 - (Y0 - Y1) * f / YM; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  function sym(s, i) {   // an italic symbol with an italic subscript
    return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var WIDE = ' style="stroke-width:1.8"';
  var GREY = ' style="stroke-width:1.3;stroke:var(--ink-3, #6b6b6b);fill:var(--ink-3, #6b6b6b)"';
  // the open hand of _s14_09a turned "right": the palm flat on the left side of the box at the height y, fingers up,
  // the forearm off below to the left
  function hand(x, y) {
    var S = 62, p = HAND.map(function (q) { return [x + S * Math.min(q[1], 0), y - S * q[0]]; }), n = p.length;
    var d = "M " + f((p[n - 1][0] + p[0][0]) / 2) + " " + f((p[n - 1][1] + p[0][1]) / 2);
    for (var i = 0; i < n; i++) {
      var q = p[i], r = p[(i + 1) % n];
      d += " Q " + f(q[0]) + " " + f(q[1]) + " " + f((q[0] + r[0]) / 2) + " " + f((q[1] + r[1]) / 2);
    }
    return '<path class="body" d="' + d + ' Z" style="stroke-width:1"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = v.F, moving = v.s >= 0.5, ff, net, say;
      if (!moving && F < LIM - TOL) {          // static friction matches the push
        ff = F;
        net = 0;
        say = F <= TOL ? "none" : "rest";
      } else {                                  // the box slides: kinetic friction, whatever the push
        ff = KIN;
        net = F - KIN;
        if (!moving && F <= LIM + TOL) say = "start";
        else if (Math.abs(net) <= TOL) { net = 0; say = "steady"; }
        else say = net > 0 ? "slides" : "slows";
      }
      return { F: F, ff: ff, net: net, a: net / M, slow: -net / M, FN: FN, lim: LIM, kin: KIN, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, sliding = m.say !== "rest" && m.say !== "none", top = FL - BH;
      // the scene: the floor, the box and the hand on its left side
      out.push(ln("line", 8, FL, 200, FL));
      for (k = 0; k < 16; k++) out.push(ln("tick", 14 + 12 * k, FL, 8 + 12 * k, FL + 6));
      out.push(rect("ground", BX, top, BW, BH, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.5"'));
      out.push(hand(BX - 0.5, FL - 34));
      if (sliding) {   // short lines behind the hand, which moves with the box
        out.push(ln("muted", BX - 64, FL - 8, BX - 34, FL - 8), ln("muted", BX - 64, FL - 15, BX - 34, FL - 15));
      }
      // the acceleration while the box slides, 14 px for each m/s^2, over the box
      if (sliding && Math.abs(m.a) > 1e-9) {
        var ax = BX + BW / 2, al = 14 * m.a, ay = top - 12;
        out.push(arrow("vel", ax, ay, ax + al, ay, GREY));
        out.push(tx("lab", ax + al + (al > 0 ? 5 : -5), ay + 4, '<tspan class="it">a</tspan>', al > 0 ? "start" : "end"));
      }
      // the forces along the floor from a dot, to one scale
      if (m.F > TOL) {
        out.push(arrow("vel", DX, DY, DX + K * m.F, DY, WIDE));
        out.push(tx("lab", DX + 4, DY - 10, NAMES.push[vi], "start"));
      }
      if (m.ff > TOL) {
        out.push(arrow("force", DX, DY, DX - K * m.ff, DY));
        out.push(tx("lab a", Math.max(DX - K * m.ff, 178), DY + 19, NAMES.fric[vi], "start"));
      }
      out.push('<circle class="dot" cx="' + f(DX) + '" cy="' + f(DY) + '" r="2.4"/>');
      // the graph of the friction against the push
      for (k = 20; k < YM; k += 20) out.push(ln("grid", X0, GY(k), X1, GY(k)));
      for (k = 0; k < YM; k += 20) out.push(tx("num", X0 - 5, GY(k) + 3.5, t.num(k, 0), "end"));
      for (k = 0; k <= XM; k += 20) out.push(ln("tick", GX(k), Y0, GX(k), Y0 + 4), tx("num", GX(k), Y0 + 15, t.num(k, 0)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      out.push(tx("lab", X0 - 26, Y1 - 14, sym("F", "f") + " (N)", "start"));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 30, NAMES.xlab[vi]));
      out.push(ln("ref", GX(LIM), GY(LIM), GX(LIM), Y1, ' style="stroke-dasharray:1.5 2.5"'));
      if (v.s >= 0.5) out.push(ln("alt", GX(0), GY(KIN), GX(LIM), GY(KIN)));   // the kinetic friction of a sliding box
      out.push(ln("path", GX(0), GY(0), GX(LIM), GY(LIM)), ln("path", GX(LIM), GY(KIN), GX(XM), GY(KIN)));
      out.push(ln("ref", GX(LIM), GY(LIM), GX(LIM), GY(KIN)));
      out.push('<circle class="dot-a" cx="' + f(GX(LIM)) + '" cy="' + f(GY(LIM)) + '" r="2.2"/>');
      out.push(tx("lab a", GX(LIM) - 6, GY(LIM) - 3, sym("μ", "s") + sym("F", "N"), "end"));
      out.push(tx("lab a", GX(70), GY(KIN) + 16, sym("μ", "k") + sym("F", "N")));
      out.push(tx(sliding ? "num" : "num a", (X0 + GX(LIM)) / 2, Y1 + 4, NAMES.rest[vi]));
      out.push(tx(sliding ? "num a" : "num", (GX(LIM) + X1) / 2 + 2, Y1 + 4, NAMES.slides[vi]));
      out.push('<circle class="dot-a" cx="' + f(GX(m.F)) + '" cy="' + f(GY(m.ff)) + '" r="3.8" ' +
        'style="stroke:var(--paper, #fff);stroke-width:1"/>');
      return out.join("");
    }
  };
})());
