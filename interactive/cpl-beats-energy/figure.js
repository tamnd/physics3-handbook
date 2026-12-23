/* M2, chapter 4, fig:cpl-beat-energy. Two equal pendulums of length L = 1.00 m and mass 1 kg, joined by a spring of
   the coupling ratio eps = k_c/k with k = m g/L (@eq:cpl-weak). Pendulum 1 starts at A = 5 cm and pendulum 2 at
   rest; the normal frequencies are omega1 = sqrt(g/L) and omega2 = omega1 sqrt(1 + 2 eps), and the motion is
   eq:cpl-general. E_n = m v_n^2/2 + k x_n^2/2 is the energy of pendulum n, and the spring holds
   k_c (x1 - x2)^2/2, so that the three add up to E = (k + k_c) A^2/2 at each instant. The reader sets eps and the
   time. The top left draws the two pendulums at the time of the slider (the swings 4.5 times larger than to scale),
   the top right the three energies as bars, and the plot E1/E (red) and E2/E (ink) over 85 s, with the dashed sum
   E1 + E2. The grey curve is E1/E of the still picture, figs/M2/m2-04-beat-energy.py (eps = 0.05); at the start
   values (eps = 0.05, t = 0) the red and ink curves are the curves of the still picture. The names of the curves
   stand in the right margin at the height where each curve ends, pushed apart so that they never meet. */
phbFigure("cpl-beats-energy", (function () {
  var G = 9.80665, L = 1.0, MASS = 1.0, A = 0.05, EREF = 0.05, TMAX = 85;
  var W = 340, H = 262, X0 = 34, X1 = 272, PT = 128, PB = 232;  // the plot: 0 to 85 s, 0 to 1.1 of E
  var PIV = [52, 112], YP = 18, LEN = 66, XSC = 4.5 * LEN / L;   // the pendulums: pivots, rod in px, px per m of swing

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function E(n, sub) {
    return '<tspan class="it">E</tspan><tspan class="sub" dy="3">' + n + '</tspan><tspan dy="-3">' + (sub || "\u200b") +
      "</tspan>";
  }
  function X(t) { return X0 + (X1 - X0) * t / TMAX; }
  function Y(e) { return PB - (PB - PT) * e / 1.1; }
  // the state at the time t for the coupling eps: [x1, x2, v1, v2], and the three energies as fractions of E
  function state(eps, t) {
    var w1 = Math.sqrt(G / L), w2 = w1 * Math.sqrt(1 + 2 * eps);
    var c1 = Math.cos(w1 * t), c2 = Math.cos(w2 * t), s1 = Math.sin(w1 * t), s2 = Math.sin(w2 * t);
    return [A * (c1 + c2) / 2, A * (c1 - c2) / 2, -A * (w1 * s1 + w2 * s2) / 2, -A * (w1 * s1 - w2 * s2) / 2];
  }
  function energies(eps, t) {
    var k = MASS * G / L, kc = eps * k, E0 = (k + kc) * A * A / 2, s = state(eps, t);
    return [(MASS * s[2] * s[2] + k * s[0] * s[0]) / 2 / E0, (MASS * s[3] * s[3] + k * s[1] * s[1]) / 2 / E0,
            kc * (s[0] - s[1]) * (s[0] - s[1]) / 2 / E0];
  }
  function curves(eps) {
    var e1 = [], e2 = [], sum = [];
    for (var k = 0; k <= 1700; k++) {
      var tt = TMAX * k / 1700, e = energies(eps, tt), x = f(X(tt));
      e1.push(x + "," + f(Y(e[0]))); e2.push(x + "," + f(Y(e[1]))); sum.push(x + "," + f(Y(e[0] + e[1])));
    }
    return [e1.join(" "), e2.join(" "), sum.join(" ")];
  }
  function spring(xa, ya, xb, yb) {
    var pts = [], n = 10, dx = xb - xa, dy = yb - ya, l = Math.sqrt(dx * dx + dy * dy), nx = -dy / l, ny = dx / l;
    pts.push(f(xa) + "," + f(ya));
    for (var k = 1; k < n; k++) {
      var g = 0.12 + 0.76 * k / n, h = k % 2 ? 3.5 : -3.5;
      pts.push(f(xa + dx * g + nx * h) + "," + f(ya + dy * g + ny * h));
    }
    pts.push(f(xb) + "," + f(yb));
    return '<polyline class="axis" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w1 = Math.sqrt(G / L), w2 = w1 * Math.sqrt(1 + 2 * v.eps), tb = 2 * Math.PI / (w2 - w1);
      var e = energies(v.eps, v.t);
      return { w1: w1, w2: w2, tb: tb, th: tb / 2, e1: e[0], e2: e[1], es: e[2], sum: e[0] + e[1] + e[2],
               smax: 100 * v.eps / (1 + v.eps), say: "flow" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var vi = t.lang === "vi";
      // the pendulums at the time of the slider, with the coupling spring at 0.45 of the rods
      var s = state(v.eps, v.t);
      out.push('<rect class="ground" x="22" y="' + (YP - 6) + '" width="120" height="6"/>');
      var bob = [];
      [0, 1].forEach(function (i) {
        var dx = XSC * s[i], bx = PIV[i] + dx, by = YP + Math.sqrt(LEN * LEN - dx * dx);
        bob.push([bx, by]);
        out.push(ln("ref", PIV[i], YP, PIV[i], YP + LEN + 10), ln("line", PIV[i], YP, bx, by));
        out.push('<circle class="body" cx="' + f(bx) + '" cy="' + f(by) + '" r="9"/>');
        out.push(tx("num", bx, by + 3.5, String(i + 1)));
      });
      var g = 0.45;
      out.push(spring(PIV[0] + g * (bob[0][0] - PIV[0]), YP + g * (bob[0][1] - YP),
                      PIV[1] + g * (bob[1][0] - PIV[1]), YP + g * (bob[1][1] - YP)));
      // the bars of the three energies, as fractions of E
      var BX = 214, BW = 116, rows = [[E(1), m.e1, "fill-a"], [E(2), m.e2, "fill-ink"],
        [vi ? "lò xo" : "spring", m.es, "fill-ink"]];
      rows.forEach(function (r, i) {
        var y = 20 + 26 * i;
        out.push(tx("lab", BX - 6, y + 9, r[0], "end"));
        out.push('<rect class="fill-grid" x="' + BX + '" y="' + y + '" width="' + BW + '" height="12"/>');
        out.push('<rect class="' + r[2] + '" x="' + BX + '" y="' + y + '" width="' + f(BW * Math.max(0, r[1])) +
          '" height="12"/>');
      });
      out.push(ln("line", BX + BW, 16, BX + BW, 88), tx("num", BX + BW, 100, "1"), tx("num", BX, 100, "0"));
      out.push(tx("num", BX + BW / 2, 100, vi ? "phần của <tspan class=\"it\">E</tspan>" :
        "fraction of <tspan class=\"it\">E</tspan>"));
      // the plot: axes, ticks, the grey curve of the still picture, the live curves and the time of the slider
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", X0 - 3, Y(y), X0, Y(y)), tx("num", X0 - 5, Y(y) + 3.5, t.num(y, y === 0.5 ? 1 : 0), "end"));
      });
      for (k = 0; k <= 80; k += 20) out.push(ln("tick", X(k), PB, X(k), PB + 3), tx("num", X(k), PB + 14, String(k)));
      out.push(ln("axis", X0, PB, X1, PB), ln("axis", X0, PB, X0, PT - 4));
      out.push(tx("lab", X1, PB + 27, '<tspan class="it">t</tspan> (s)', "end"));
      var live = curves(v.eps), ref = Math.abs(v.eps - EREF) > 1e-9;
      if (ref) out.push('<polyline class="muted" points="' + curves(EREF)[0] + '"/>');
      out.push('<polyline class="ref" points="' + live[2] + '"/>');
      out.push('<polyline class="line" points="' + live[1] + '"/>');
      out.push('<polyline class="path" points="' + live[0] + '"/>');
      out.push(ln("ref", X(v.t), PT - 4, X(v.t), PB));
      out.push('<circle class="dot-a" cx="' + f(X(v.t)) + '" cy="' + f(Y(m.e1)) + '" r="3"/>');
      out.push('<circle class="dot" cx="' + f(X(v.t)) + '" cy="' + f(Y(m.e2)) + '" r="3"/>');
      // the names in the right margin, at the end of each curve, at least 14 px apart and inside the plot
      var end = energies(v.eps, TMAX), names = [
        { y: Y(end[0] + end[1]) + 4, s: vi ? "tổng" : "sum", c: "num" },
        { y: Y(end[0]) + 4, s: E(1, "/<tspan class=\"it\">E</tspan>"), c: "lab a" },
        { y: Y(end[1]) + 4, s: E(2, "/<tspan class=\"it\">E</tspan>"), c: "lab" }];
      if (ref) names.push({ y: Y(energies(EREF, TMAX)[0]) + 4, s: "<tspan class=\"it\">ε</tspan> = " + t.num(EREF, 2),
        c: "num" });
      names.sort(function (a, b) { return a.y - b.y; });
      for (k = 1; k < names.length; k++) names[k].y = Math.max(names[k].y, names[k - 1].y + 14);
      var over = names[names.length - 1].y - (PB + 2);
      if (over > 0) {
        names.forEach(function (n) { n.y -= over; });
        for (k = names.length - 2; k >= 0; k--) names[k].y = Math.min(names[k].y, names[k + 1].y - 14);
      }
      names.forEach(function (n) { out.push(tx(n.c, X1 + 4, n.y, n.s, "start")); });
      return out.join("");
    },
  };
})());
