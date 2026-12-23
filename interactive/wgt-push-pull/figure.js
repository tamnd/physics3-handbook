/* S14, chapter 9, fig:wgt-push-pull. The book of ex:wgt-book-push, m = 2.0 kg, on a level table, with g = 9.81 m/s^2:
   its weight is F_g = m g = 19.62 N. The reader sets one force F on the top of the book: a push of a hand down
   (F > 0) or a pull of a cord up (F < 0). While the book stays at rest, the net force is zero, and the normal force
   of the table is F_N = m g + F. A surface can only push, so F_N is never below zero: at a pull equal to the weight
   it is zero and the book is about to lift, and a stronger pull lifts the book, with the net force -(m g + F) up.
   Left, the scene of the still picture, figs/S14/s14-09-push-pull.py: the table, the book, and the hand or the cord.
   Middle, the free-body diagram of the book, all arrows to one scale (K px for each newton), drawn as fbd() of
   figs/S14/_s14_09a.py: an upward force starts at the top of the box, the weight at the bottom, and the push of the
   hand ends at the top. Right, F_N against F, with the open circles at the two cases of the still. At the start
   value, a push of 5.0 N, it is panel (a) of the still; F = -5.0 N gives panel (b). */
phbFigure("wgt-push-pull", (function () {
  var G = 9.81, M = 2.0, FG = M * G, TOL = 1e-6;
  var W = 500, H = 240;
  var GY = 222, TX0 = 14, TX1 = 134, TY = 164;          // the floor, the ends of the table and the top of its top
  var BX = 74, BW = 58, BH = 14, LIFT = 6;              // the book: its middle, width, height, and its gap when lifted
  var FX = 245, FY = 150, BOXW = 40, BOXH = 14, K = 2.5;  // the free-body diagram: its box, and px for each newton
  var PX0 = 372, PX1 = 490, PY0 = 196, PY1 = 34;        // the graph: F from -25 to 25 N, F_N from 0 to 45 N
  var HAND = [[-0.5, -0.2], [-0.36, -0.06], [-0.18, -0.005], [0.1, 0.0], [0.2, 0.025], [0.26, 0.07], [0.3, 0.06],
    [0.29, 0.0], [0.22, -0.07], [0.05, -0.11], [-0.2, -0.14], [-0.4, -0.27]];   // the outline of _s14_09a.py
  var NAMES = {
    N: [["normal force", "of the table"], ["phản lực pháp tuyến", "của mặt bàn"]],
    g: [["weight"], ["trọng lượng"]],
    push: [["push", "of the hand"], ["lực đẩy", "của bàn tay"]],
    pull: [["pull", "of the cord"], ["lực kéo", "của sợi dây"]]
  };
  function PX(F) { return PX0 + (F + 25) * (PX1 - PX0) / 50; }
  function PY(N) { return PY0 - N * (PY0 - PY1) / 45; }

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
  // a name of one or two lines, its middle at the height y
  function name(c, x, y, lines, anchor) {
    var y0 = y + 4 - 6.5 * (lines.length - 1), s = "";
    lines.forEach(function (l, i) { s += '<tspan x="' + f(x) + '" y="' + f(y0 + 13 * i) + '">' + l + "</tspan>"; });
    return '<text class="' + c + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  var WIDE = ' style="stroke-width:1.8"';
  var GREY = ' style="stroke-width:1.8;stroke:var(--ink-3, #6b6b6b);fill:var(--ink-3, #6b6b6b)"';
  // the hand pressed palm down on the point (x, y), fingers to the right, the forearm off to the upper left
  function hand(x, y) {
    var S = 104, p = HAND.map(function (q) { return [x + S * q[0], y - S * -Math.min(q[1], 0)]; }), n = p.length;
    var d = "M " + f((p[n - 1][0] + p[0][0]) / 2) + " " + f((p[n - 1][1] + p[0][1]) / 2);
    for (var i = 0; i < n; i++) {
      var q = p[i], r = p[(i + 1) % n];
      d += " Q " + f(q[0]) + " " + f(q[1]) + " " + f((q[0] + r[0]) / 2) + " " + f((q[1] + r[1]) / 2);
    }
    return '<path class="ground" d="' + d + ' Z" style="stroke:var(--ink, #1a1a1a);stroke-width:1"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var raw = FG + v.F, say;
      if (v.F > TOL) say = "push";
      else if (v.F >= -TOL) say = "none";
      else if (raw > TOL) say = "pull";
      else if (raw >= -TOL) say = "edge";
      else say = "lift";
      return { F: v.F, Fg: FG, FN: raw > TOL ? raw : 0, net: say === "lift" ? -raw : 0, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, up = m.say === "lift" ? LIFT : 0, top = TY - BH - up;
      // the scene: the floor, the table, the book, and the hand or the cord on the middle of the top of the book
      out.push(ln("line", 4, GY, 146, GY));
      for (k = 0; k < 14; k++) out.push(ln("tick", 10 + 10 * k, GY, 4 + 10 * k, GY + 6));
      out.push(rect("ground", TX0 + 8, TY + 8, 10, GY - TY - 8), rect("ground", TX1 - 18, TY + 8, 10, GY - TY - 8));
      out.push(rect("ground", TX0, TY, TX1 - TX0, 8));
      out.push(rect("soft", BX - BW / 2, top, BW, BH), ln("line", BX - BW / 2 + 7, top, BX - BW / 2 + 7, top + BH,
        ' style="stroke-width:1"'));
      if (m.say === "push") out.push(hand(BX, top));
      if (m.F < -TOL) {
        out.push(ln("line", BX, top, BX, top - 56), rect("body", BX - 9, top - 63, 18, 7, ' rx="3"'));
      }
      // the free-body diagram of the book, all arrows to one scale
      var bt = FY - BOXH / 2, bb = FY + BOXH / 2, LN = K * m.FN, LF = K * Math.abs(m.F), right = FX + BOXW / 2 + 6;
      out.push(rect("soft", FX - BOXW / 2, bt, BOXW, BOXH));
      if (m.FN > 0.05) {
        out.push(arrow("force", FX - 8, bt, FX - 8, bt - LN));
        out.push(name("lab a", FX - 18, Math.min(bt - 0.6 * LN, bt - 13), NAMES.N[vi], "end"));
      } else {
        out.push(tx("lab a", FX - BOXW / 2 - 6, FY + 4, '<tspan class="it">F</tspan><tspan class="sub it" dy="3">N' +
          '</tspan><tspan dy="-3"> = 0</tspan>', "end"));
      }
      out.push(arrow("vel", FX, bb, FX, bb + K * FG, WIDE), name("lab", FX + 6, bb + K * FG / 2, NAMES.g[vi]));
      if (m.say === "push" && LF > 0.05) {
        out.push(arrow("vel", FX + 8, bt - LF, FX + 8, bt, GREY));
        out.push(name("lab", right, Math.min(bt - LF / 2, bt - 13), NAMES.push[vi]));
      } else if (m.F < -TOL) {
        out.push(arrow("vel", FX + 8, bt, FX + 8, bt - LF, GREY));
        out.push(name("lab", right, Math.min(bt - LF / 2, bt - 13), NAMES.pull[vi]));
      }
      // the graph of F_N against F: F_N = m g + F, and zero for a pull of more than the weight
      for (k = 10; k <= 40; k += 10) out.push(ln("grid", PX0, PY(k), PX1, PY(k)));
      for (k = 0; k <= 40; k += 10) out.push(tx("num", PX0 - 6, PY(k) + 3.5, String(k), "end"));
      for (k = -20; k <= 20; k += 10) {
        out.push(ln("tick", PX(k), PY0, PX(k), PY0 + 4), tx("num", PX(k), PY0 + 15, t.num(k, 0)));
      }
      out.push(ln("axis", PX0, PY0, PX1, PY0), ln("axis", PX0, PY0, PX0, PY(45)));
      out.push(tx("lab", PX0 - 22, 20, '<tspan class="it">F</tspan><tspan class="sub it" dy="3">N</tspan>' +
        '<tspan dy="-3"> (N)</tspan>', "start"));
      out.push(tx("num", PX0, PY0 + 30, vi ? "kéo" : "pull", "start"), tx("num", PX1, PY0 + 30, vi ? "ấn" : "push", "end"));
      out.push(tx("lab", (PX0 + PX1) / 2, PY0 + 31, '<tspan class="it">F</tspan> (N)'));
      out.push(ln("alt", PX0, PY(FG), PX1, PY(FG)), tx("num", PX0 + 3, PY(FG) - 4, vi ? "trọng lượng" : "weight", "start"));
      out.push('<polyline class="path" points="' + f(PX(-25)) + "," + f(PY(0)) + " " + f(PX(-FG)) + "," + f(PY(0)) +
        " " + f(PX(25)) + "," + f(PY(FG + 25)) + '"/>');
      [5, -5].forEach(function (q) {
        if (Math.abs(q - m.F) > 0.01) {
          out.push('<circle class="body" cx="' + f(PX(q)) + '" cy="' + f(PY(FG + q)) + '" r="2.6"/>');
        }
      });
      out.push('<circle class="dot-a" cx="' + f(PX(m.F)) + '" cy="' + f(PY(m.FN)) + '" r="3.6"/>');
      return out.join("");
    }
  };
})());
