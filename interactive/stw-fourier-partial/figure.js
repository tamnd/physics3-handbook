/* M2, chapter 8, fig:stw-square-partial. The partial sum S_N(x) = sum_{n=1}^{N} b_n sin(n pi x/L) of the sine
   series of (1) the constant h on [0, L], b_n = 4h/(n pi) for odd n and 0 for even n (eq:stw-square-coefficients),
   or (2) the pluck at L/5, b_n of eq:stw-pluck-coefficients with d = L/5 (figs/M2/m2-08-pluck-partial.py). As in
   the still picture, figs/M2/m2-08-square-partial.py, the sum (accent) is drawn on -L <= x <= 2L over the shape that
   the series repeats there (grey dashed): the square wave, or the odd copy of the pluck. For the square wave the
   dotted line is the limit of the first peak, 1.179h (fig:stw-gibbs-zoom). The model gives the highest point of
   the sum on the string: for the square wave the first peak, at x = L/(n + 1) with n the highest odd mode
   (sim:stw-series), and for the pluck the highest of 2001 points on the string. At the start values, the square
   wave and N = 9, the picture is panel 3 of the still. */
phbFigure("stw-fourier-partial", (function () {
  var W = 340, H = 196, X0 = 34, XS = 88, YC = 98, YS = 62;       // x from -1.15 L to 2 L, h = 62 px
  var D = 0.2;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + XS * (x + 1.15); }
  function Y(y) { return YC - YS * y; }
  function coef(kind, n) {
    if (kind === 1) return n % 2 === 1 ? 4 / (n * Math.PI) : 0;
    var s = Math.sin(n * Math.PI * D);
    return Math.abs(s) < 1e-12 ? 0 : 2 * s / (n * n * Math.PI * Math.PI * D * (1 - D));
  }
  function sum(kind, N, x) {
    var s = 0;
    for (var n = 1; n <= N; n++) s += coef(kind, n) * Math.sin(n * Math.PI * x);
    return s;
  }
  function shape(kind, x) {                     // the odd copy of period 2 of the shape on [0, 1]
    var u = ((x + 1) % 2 + 2) % 2 - 1, a = Math.abs(u), y;
    if (kind === 1) y = 1;
    else y = a <= D ? a / D : (1 - a) / (1 - D);
    return u >= 0 ? y : -y;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kind = v.kind, N = v.N, top, at, terms = 0, n;
      for (n = 1; n <= N; n++) if (coef(kind, n) !== 0) terms += 1;
      if (kind === 1) {
        var odd = N % 2 === 1 ? N : N - 1;
        at = 1 / (odd + 1);
        top = sum(1, N, at);
      } else {
        top = -1; at = 0;
        for (var i = 0; i <= 2000; i++) {
          var x = i / 2000, y = sum(2, N, x);
          if (y > top) { top = y; at = x; }
        }
      }
      return { top: top, at: at, terms: terms, over: 50 * (top - 1), say: kind === 1 ? "square" : "pluck" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i;
      [-1, 0, 1, 2].forEach(function (x) { out.push(ln("grid", X(x), Y(1.35), X(x), Y(-1.35))); });
      out.push(ln("axis", X(-1.15), YC, X(2), YC), ln("axis", X(-1.15), Y(1.35), X(-1.15), Y(-1.35)));
      // each name sits in a quarter next to its point where the curve never goes: the sum falls through x = -L and
      // x = L and rises through x = 0 and x = 2L
      [["−L", -1], ["0", 0], ["L", 1], ["2L", 2]].forEach(function (p) {
        var s = p[0].replace("L", '<tspan class="it">L</tspan>'), odd = p[1] === -1 || p[1] === 1;
        out.push(tx("num", X(p[1]) + 4, odd ? YC - 5 : YC + 12, s, "start"));
      });
      [[1, "h"], [-1, "−h"]].forEach(function (p) {
        out.push(ln("tick", X(-1.15) - 3, Y(p[0]), X(-1.15), Y(p[0])),
          tx("num", X(-1.15) - 5, Y(p[0]) + 3.5, p[1].replace("h", '<tspan class="it">h</tspan>'), "end"));
      });
      out.push(tx("lab", X(2) + 6, YC - 4, '<tspan class="it">x</tspan>', "start"));
      // the shape that the series repeats, in pieces between its jumps
      var pieces = [], cur = [], last = null;
      for (i = 0; i <= 630; i++) {
        var x = -1.15 + 3.15 * i / 630, y = shape(v.kind, x);
        if (last !== null && Math.abs(y - last) > 1.5) { pieces.push(cur); cur = []; }
        cur.push(f(X(x)) + "," + f(Y(y)));
        last = y;
      }
      pieces.push(cur);
      pieces.forEach(function (p) { out.push('<polyline class="ref" points="' + p.join(" ") + '"/>'); });
      if (v.kind === 1) {
        out.push('<line class="ref" style="stroke-dasharray:1 2" x1="' + f(X(-1.15)) + '" y1="' + f(Y(1.179)) +
          '" x2="' + f(X(2)) + '" y2="' + f(Y(1.179)) + '"/>');
        out.push(tx("num", X(2), Y(1.179) - 4, t.num(1.179, 3) + '<tspan class="it">h</tspan>', "end"));
      }
      var pts = [];
      for (i = 0; i <= 1260; i++) { var xx = -1.15 + 3.15 * i / 1260; pts.push(f(X(xx)) + "," + f(Y(sum(v.kind, v.N, xx)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(X(m.at)) + '" cy="' + f(Y(m.top)) + '" r="3"/>');
      out.push(tx("lab", X(0.5), 13, '<tspan class="it">N</tspan> = ' + v.N));
      return out.join("");
    },
  };
})());
