/* M2, chapter 8, fig:stw-pluck-motion. A string of length L plucked at d to the height h and released from rest.
   It moves as the sum of its modes, eq:stw-pluck-motion, with b_n = 2 h sin(n pi d/L)/(n^2 pi^2 (d/L)(1 - d/L))
   (eq:stw-pluck-coefficients). That sum is d'Alembert's solution, (F(x - v t) + F(x + v t))/2 with F the odd
   2L-periodic copy of the pluck, so the picture draws the two running corners exactly (figs/M2/_m2_08.py checks the
   series against them). Top: the string at the time t/T1 (accent) on the shape at release (grey). Bottom: the
   coefficients |b_n|/h of the modes 1 to 12 (accent bars) on those of the pluck at L/5 of the still pictures
   (grey outlines); an open circle marks a mode with a node at the pluck point. The share of the energy of the
   fundamental is eq:stw-energy-share, 2 sin^2(theta)/(theta (pi - theta)) with theta = pi d/L. At the start values,
   d = L/5 and t = 0, the string is the first panel of figs/M2/m2-08-pluck-motion.py and the bars are panel (c) of
   figs/M2/m2-08-pluck-point.py. */
phbFigure("stw-pluck-motion", (function () {
  var W = 340, H = 300, X0 = 30, XS = 280, YC = 70, YS = 40;     // the string: L over 280 px, h = 40 px
  var BY = 280, BS = 140, BX = 40, BW = 23;                       // the bars: |b_n|/h = 1 over 140 px, 23 px a mode

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function pluck(x, d) { return x <= d ? x / d : (1 - x) / (1 - d); }
  function ext(x, d) {                                   // the odd copy of period 2
    var u = ((x + 1) % 2 + 2) % 2 - 1;
    return u >= 0 ? pluck(u, d) : -pluck(-u, d);
  }
  function b(n, d) {
    var s = Math.sin(n * Math.PI * d);
    if (Math.abs(s) < 1e-12) return 0;
    return 2 * s / (n * n * Math.PI * Math.PI * d * (1 - d));
  }
  function share(d) { var th = Math.PI * d; return 2 * Math.pow(Math.sin(th), 2) / (th * (Math.PI - th)); }
  function gcd(a, c) { return c ? gcd(c, a % c) : a; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.d * 20), n0 = 20 / gcd(k, 20);
      return { b1: b(1, v.d), b2: b(2, v.d), e1: share(v.d), n0: n0, say: k === 10 ? "middle" : "node" };
    },
    draw: function (v, m, t) {
      var d = v.d, s = 2 * v.t, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, n;
      function X(x) { return X0 + XS * x; }
      function Y(y) { return YC - YS * y; }
      // the string: the line of rest, the two ends, the shape at release and the shape now
      out.push(ln("grid", X(0), YC, X(1), YC));
      out.push(ln("line", X(0), Y(1.15), X(0), Y(-1.15)), ln("line", X(1), Y(1.15), X(1), Y(-1.15)));
      var p0 = [], p1 = [];
      for (i = 0; i <= 400; i++) {
        var x = i / 400;
        p0.push(f(X(x)) + "," + f(Y(pluck(x, d))));
        p1.push(f(X(x)) + "," + f(Y(0.5 * (ext(x - s, d) + ext(x + s, d)))));
      }
      out.push('<polyline class="muted" points="' + p0.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + p1.join(" ") + '"/>');
      out.push(tx("num", X(0), Y(-1.15) + 11, "0"), tx("num", X(1), Y(-1.15) + 11, '<tspan class="it">L</tspan>'));
      out.push(tx("num", X(d), Y(-1.15) + 11, '<tspan class="it">d</tspan>'));
      out.push(ln("tick", X(d), Y(-1.15) - 3, X(d), Y(-1.15) + 1));
      out.push(tx("lab", X(0.5), 12, '<tspan class="it">t</tspan> = ' + t.num(v.t, 3) + ' <tspan class="it">T</tspan>' +
        '<tspan class="sub" dy="3">1</tspan>'));
      // the bars of |b_n|/h for the modes 1 to 12
      out.push(ln("axis", BX - 6, BY, BX + 12 * BW, BY), ln("axis", BX - 6, BY, BX - 6, BY - BS * 0.9));
      [0.25, 0.5, 0.75].forEach(function (y) {
        out.push(ln("grid", BX - 6, BY - BS * y, BX + 12 * BW, BY - BS * y), tx("num", BX - 9, BY - BS * y + 3.5, t.num(y, 2), "end"));
      });
      out.push(tx("lab", BX - 4, BY - BS * 0.9 - 4, '|<tspan class="it">b</tspan><tspan class="sub it" dy="3">n</tspan>' +
        '<tspan dy="-3">|/</tspan><tspan class="it">h</tspan>', "start"));
      for (n = 1; n <= 12; n++) {
        var cx = BX + (n - 0.5) * BW, bn = Math.abs(b(n, d)), br = Math.abs(b(n, 0.2));
        if (bn > 0) out.push('<rect class="fill-a" x="' + f(cx - 6) + '" y="' + f(BY - BS * bn) + '" width="12" height="' + f(BS * bn) + '"/>');
        else out.push('<circle class="body" cx="' + f(cx) + '" cy="' + f(BY - 3) + '" r="2.6"/>');
        if (Math.abs(d - 0.2) > 1e-9 && br > 0) {
          out.push('<rect class="muted" x="' + f(cx - 8) + '" y="' + f(BY - BS * br) + '" width="16" height="' + f(BS * br) + '"/>');
        }
        out.push(tx("num", cx, BY + 12, String(n)));
      }
      out.push(tx("lab", BX + 12 * BW + 4, BY + 12, '<tspan class="it">n</tspan>', "start"));
      return out.join("");
    },
  };
})());
