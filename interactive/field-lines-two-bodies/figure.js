/* M1, chapter 11, fig:field-lines-two-bodies. (a) The direction of the field of the Earth and the Moon on the grid of
   figs/M1/m1-11-field-lines-two-bodies.py (15 by 7 points, arrows of one length, the bodies drawn large), the zero
   point at 0.900 d, and the reader's point on the line with the pull of the Earth (ink) and of the Moon (accent),
   their lengths in proportion to their sizes. (b) The part g_x of the field on the line, in mm/s^2, from 0.6 d to
   where it passes 8 mm/s^2, with the zero at 0.900 d and the reader's point. */
phbFigure("field-lines-two-bodies", (function () {
  var GM_E = 3.986004e14, D = 3.844e8, Q = 1.0 / 81.30;
  var UNIT = GM_E / (D * D) * 1e3;                     // mm/s^2, the field of the Earth at the distance of the Moon
  var X0 = 1.0 / (1.0 + Math.sqrt(Q));                 // the zero point, in units of d
  var W = 420, H = 190, P = 170, EX = 34, YC = 92;     // (a): P px for d, the Earth at (EX, YC)
  var L = 290, R = 404, T = 22, B = 158;               // (b): x/d from 0.6 to 1, g_x from -8 to 8 mm/s^2
  function AX(x) { return EX + P * x; }
  function AY(y) { return YC - P * y; }
  function X(x) { return L + (R - L) * (x - 0.6) / 0.4; }
  function Y(g) { return B - (B - T) * (g + 8) / 16; }
  function field(x, y) {                               // in units of GM_E/d^2; the Earth at (0, 0), the Moon at (1, 0)
    var gx = 0, gy = 0;
    [[1.0, 0.0], [Q, 1.0]].forEach(function (b) {
      var dx = x - b[1], dy = y, r3 = Math.pow(Math.hypot(dx, dy), 3);
      gx -= b[0] * dx / r3; gy -= b[0] * dy / r3;
    });
    return [gx, gy];
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  // an arrow from (x1, y1) to (x2, y2) with a head of the size h
  function arrow(c, hc, x1, y1, x2, y2, h, extra) {
    var l = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / l, uy = (y2 - y1) / l, b = 0.45 * h;
    return ln(c, x1, y1, x2 - 0.8 * h * ux, y2 - 0.8 * h * uy, extra) + '<polygon class="' + hc + '" points="' +
      f(x2) + "," + f(y2) + " " + f(x2 - h * ux - b * uy) + "," + f(y2 - h * uy + b * ux) + " " +
      f(x2 - h * ux + b * uy) + "," + f(y2 - h * uy - b * ux) + '"/>';
  }
  // the grid of arrows of the still picture
  var GRID = [];
  for (var i = 0; i < 15; i++) {
    for (var j = 0; j < 7; j++) {
      var x = -0.12 + 1.26 * i / 14, y = -0.42 + 0.84 * j / 6;
      if (Math.hypot(x, y) < 0.09 || (Math.hypot(x, y) < 0.21 && y < 0) || Math.hypot(x - 1, y) < 0.05 ||
          (Math.abs(y) < 1e-9 && x > 1.0)) continue;
      var g = field(x, y), n = Math.hypot(g[0], g[1]), a = 0.048 * P;
      GRID.push(arrow("muted", "fill-ink", AX(x), AY(y), AX(x) + a * g[0] / n, AY(y) - a * g[1] / n, 3.6));
    }
  }
  var CURVE = [];
  for (var k = 0; k < 400; k++) {
    var xc = 0.6 + 0.37 * k / 399, gc = field(xc, 0)[0] * UNIT;
    if (gc > 8) break;
    CURVE.push(f(X(xc)) + "," + f(Y(gc)));
  }
  CURVE = '<polyline class="path" points="' + CURVE.join(" ") + '"/>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gE = UNIT / (v.x * v.x), gM = UNIT * Q / ((1 - v.x) * (1 - v.x)), gx = gM - gE;
      return { x: v.x, gE: gE, gM: gM, gx: gx, x0: X0, kkm: Math.round(v.x * D / 1e6),
        say: Math.abs(gx) < 0.1 ? "zero" : gx < 0 ? "earth" : "moon" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a) the field on the grid, the two bodies and the zero point
      out.push(GRID.join(""));
      out.push('<circle class="ground" cx="' + f(AX(0)) + '" cy="' + f(AY(0)) + '" r="' + f(0.0565 * P) + '"/>');
      out.push('<circle class="ground" cx="' + f(AX(1)) + '" cy="' + f(AY(0)) + '" r="' + f(0.026 * P) + '"/>');
      out.push(tx("num", AX(0), AY(-0.0565) + 11, vi ? "Trái Đất" : "Earth"));
      out.push(tx("num", AX(1) + 8, YC + 3.5, vi ? "Mặt Trăng" : "Moon", "start"));
      out.push('<circle class="dot-a" cx="' + f(AX(X0)) + '" cy="' + f(YC) + '" r="2.6"/>');
      out.push(tx("lab a", AX(X0), YC + 17, '<tspan font-weight="700">g</tspan> = 0'));
      // the reader's point and the two pulls on it, 6 px for 1 mm/s^2
      var px = AX(v.x), le = 6 * m.gE, lm = 6 * m.gM;
      out.push(arrow("force", "force head", px, YC - 14, px + lm, YC - 14, 7), '<line class="vel" x1="' + f(px) +
        '" y1="' + f(YC - 14) + '" x2="' + f(px - le + 5) + '" y2="' + f(YC - 14) + '"/>' +
        '<polygon class="vel head" points="' + f(px - le) + "," + f(YC - 14) + " " + f(px - le + 7) + "," +
        f(YC - 17.5) + " " + f(px - le + 7) + "," + f(YC - 10.5) + '"/>');
      out.push(ln("ref", px, YC - 3, px, YC - 20));
      out.push('<circle class="dot" cx="' + f(px) + '" cy="' + f(YC) + '" r="3"/>');
      out.push(tx("lab", px - le - 3, YC - 10, it("g") + sub("E"), "end"));
      out.push(tx("lab a", Math.min(px + lm + 3, W - 20), YC - 24, it("g") + sub("M"), "start"));
      // (b) the graph of g_x
      [0.6, 0.7, 0.8, 0.9, 1].forEach(function (x) {
        out.push(ln("grid", X(x), T, X(x), B), ln("tick", X(x), B, X(x), B + 3),
          tx("num", X(x), B + 13, t.num(x, x === 1 ? 0 : 1)));
      });
      [-8, -4, 0, 4, 8].forEach(function (g) {
        out.push(ln("tick", L - 3, Y(g), L, Y(g)), tx("num", L - 5, Y(g) + 3.5, String(g).replace("-", "\u2212"), "end"));
      });
      out.push(ln("axis", L, B, R + 4, B), ln("axis", L, B, L, T - 6), ln("muted", L, Y(0), R, Y(0)));
      out.push(tx("lab", (L + R) / 2, B + 28, it("x") + "\u2009/\u2009" + it("d")));
      out.push(tx("lab", L - 4, T - 10, it("g") + sub("x") + "\u2009/\u2009(mm/s²)", "middle"));
      out.push(CURVE);
      out.push('<circle class="dot-a" cx="' + f(X(X0)) + '" cy="' + f(Y(0)) + '" r="2.4"/>');
      out.push(tx("num", X(X0) - 4, Y(0) - 6, t.num(0.9, 3) + "\u2009" + it("d"), "end"));
      out.push('<circle class="dot" cx="' + f(X(v.x)) + '" cy="' + f(Y(m.gx)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
