/* F3, chapter 1, fig:vec-head-tail. a = (2, 0.6) and the b of the sliders in three panels, as in the still program
   figs/F3/f3-01-head-tail.py: (a) b from the tip of a and a + b from the first tail to the last tip, (b) both from one
   point with the dashed sides of the parallelogram and a + b on its diagonal, (c) a - b from the tip of b to the tip of
   a. a and b are ink, the sum and the difference are in the accent colour. At b = (0.8, 1.4) it is the still picture. */
phbFigure("vector-sum", (function () {
  var AX = 2, AY = 0.6, K = 34, W = 600, H = 186, PW = 200, OX = 58, OY = 120;

  function f(x) { return Number(x).toFixed(2); }
  function r6(x) { return Math.round(x * 1e9) / 1e9 + 0; }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bold(s) { return '<tspan font-weight="bold">' + s + "</tspan>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sx = AX + v.bx, sy = AY + v.by, b = Math.hypot(v.bx, v.by), a = Math.hypot(AX, AY), s = Math.hypot(sx, sy);
      var cr = AX * v.by - AY * v.bx, say = b < 1e-9 ? "zero" : Math.abs(cr) < 1e-9 && AX * v.bx + AY * v.by > 0 ? "line" : "any";
      return { sx: r6(sx), sy: r6(sy), dx: r6(AX - v.bx), dy: r6(AY - v.by), s: s, ab: a + b, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var vi = t.lang === "vi", A = [AX, AY], B = [v.bx, v.by], S = [AX + v.bx, AY + v.by], O = [0, 0];
      [0, 1, 2].forEach(function (k) {
        var x0 = OX + k * PW;
        function P(p) { return [x0 + K * p[0], OY - K * p[1]]; }
        function arrow(c, p, q) {
          var a = P(p), b = P(q), n = Math.hypot(b[0] - a[0], b[1] - a[1]);
          if (n < 1) return "";
          var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, h = Math.min(7, 0.5 * n), w = h * 0.45;
          var bx = b[0] - ux * h, by = b[1] - uy * h;
          return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(bx) + '" y2="' + f(by) +
            '"/><polygon class="' + c + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - uy * w) + "," +
            f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
        }
        // the label of the arrow p -> q at the fraction at, on the side away from the point far
        function name(c, p, q, s, far, at) {
          var a = P(p), b = P(q), n = Math.hypot(b[0] - a[0], b[1] - a[1]);
          if (n < 1) return "";
          var mx = a[0] + (at || 0.5) * (b[0] - a[0]), my = a[1] + (at || 0.5) * (b[1] - a[1]);
          var nx = -(b[1] - a[1]) / n, ny = (b[0] - a[0]) / n, g = P(far);
          if (nx * (g[0] - mx) + ny * (g[1] - my) > 0) { nx = -nx; ny = -ny; }
          return tx(c, mx + 9 * nx, my + 9 * ny + 4, s, nx > 0.35 ? "start" : nx < -0.35 ? "end" : "middle");
        }
        function tip(c, q, s) {               // the label beyond the tip of the arrow from O to q
          var b = P(q), o = P(O), dx = b[0] - o[0], dy = b[1] - o[1], n = Math.hypot(dx, dy);
          if (n < 1) return "";
          return tx(c, b[0] + 10 * dx / n, b[1] + 10 * dy / n + 4, s, dx / n > 0.4 ? "start" : dx / n < -0.4 ? "end" : "middle");
        }
        var o = P(O), sum = bold("a") + " + " + bold("b"), dif = bold("a") + " − " + bold("b");
        if (k === 0) {
          out.push(arrow("vel", O, A), arrow("vel", A, S), arrow("force", O, S));
          out.push(name("lab", O, A, bold("a"), S), name("lab", A, S, bold("b"), O), name("lab a", O, S, sum, A));
        } else if (k === 1) {
          out.push('<polyline class="ref" points="' + P(A).map(f).join(",") + " " + P(S).map(f).join(",") + " " +
            P(B).map(f).join(",") + '"/>');
          out.push(arrow("vel", O, A), arrow("vel", O, B), arrow("force", O, S));
          out.push(name("lab", O, A, bold("a"), B), name("lab", O, B, bold("b"), A), tip("lab a", S, sum));
        } else {
          out.push(arrow("vel", O, A), arrow("vel", O, B), arrow("force", B, A));
          out.push(name("lab", O, A, bold("a"), B), name("lab", O, B, bold("b"), A), name("lab a", B, A, dif, O));
        }
        out.push('<circle class="dot" cx="' + f(o[0]) + '" cy="' + f(o[1]) + '" r="2"/>');
        var cap = [["(a) head to tail", "(a) nối đầu với đuôi"], ["(b) parallelogram", "(b) hình bình hành"],
          ["(c) difference", "(c) hiệu"]][k][vi ? 1 : 0];
        out.push(tx("num", x0 + K, H - 8, cap));
      });
      return out.join("");
    },
  };
})());
