/* F4, chapter 13, fig:var-chain. A chain of length l between two nails d apart, the right one h higher than the left
   (h < 0: lower). It hangs as the catenary z = a cosh((x - x0)/a) + c of eq:var-catenary. With S = sqrt(l^2 - h^2),
   the length and the nails give S = 2a sinh(d/2a), solved for u = d/2a by halving, and h/l = tanh((d - 2 x0)/2a),
   so x0 = d/2 - a artanh(h/l). The parabola of the same length through both nails, z = k x^2 + (h/d - k d) x, has its
   k found by halving on its length (Simpson's rule on 200 steps). The sag is the depth of the lowest point below the
   lower nail. Drawn to one scale, 115 px per metre, the span in the middle of the picture: the catenary in the
   accent, the parabola dashed and the level of the lower nail dashed. At the start, l = 2.0 m, d = 1.5 m and h = 0,
   it is ex:var-chain and figs/F4/f4-13-chain.py: a = 0.555 m, the sag 0.589 m and the parabola 0.600 m. */
phbFigure("var-chain", (function () {
  var W = 380, H = 270, Z0 = 86, S = 115;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function halve(g, lo, hi) {
    for (var k = 0; k < 100; k++) {
      var m = 0.5 * (lo + hi);
      if (g(m) < 0) lo = m; else hi = m;
    }
    return 0.5 * (lo + hi);
  }
  function clamp(v) {
    return [Math.max(1.6, Math.min(2.6, Number(v.len))), Math.max(0.6, Math.min(1.5, Number(v.span))),
      Math.max(-0.4, Math.min(0.4, Number(v.h)))];
  }
  function plen(k, d, h) {
    var n = 200, s = 0, j, x, b = h / d - k * d, z;
    for (j = 0; j <= n; j++) {
      x = d * j / n;
      z = 2 * k * x + b;
      s += (j === 0 || j === n ? 1 : (j % 2 ? 4 : 2)) * Math.sqrt(1 + z * z);
    }
    return s * d / n / 3;
  }
  function hang(l, d, h) {
    var sr = Math.sqrt(l * l - h * h) / d;
    var u = halve(function (u) { return Math.sinh(u) / u - sr; }, 1e-9, 20);
    var a = d / (2 * u), x0 = d / 2 - a * 0.5 * Math.log((1 + h / l) / (1 - h / l)), c = -a * Math.cosh(x0 / a);
    var low = Math.min(0, h), zc = x0 > 0 && x0 < d ? a + c : low;
    var k = halve(function (k) { return plen(k, d, h) - l; }, 0, 200), b = h / d - k * d, xv = -b / (2 * k);
    var zp = xv > 0 && xv < d ? -b * b / (4 * k) : low;
    return { a: a, x0: x0, c: c, k: k, b: b, sag: low - zc, psag: low - zp };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = clamp(v), r = hang(q[0], q[1], q[2]);
      return { a: r.a, sag: r.sag, psag: r.psag, say: Math.abs(q[2]) < 1e-9 ? "level" : "uneven" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var q = clamp(v), d = q[1], h = q[2], r = hang(q[0], d, h), XL = W / 2 - S * d / 2, j, x, cat = [], par = [];
      function P(x, z) { return [XL + S * x, Z0 - S * z]; }
      for (j = 0; j <= 120; j++) {
        x = d * j / 120;
        cat.push(P(x, r.a * Math.cosh((x - r.x0) / r.a) + r.c));
        par.push(P(x, r.k * x * x + r.b * x));
      }
      var low = Math.min(0, h), L = P(0, 0), R = P(d, h);
      out.push(ln("ref", XL - 14, Z0 - S * low, XL + S * d + 14, Z0 - S * low));
      out.push(poly("alt", par), poly("path", cat));
      out.push('<circle class="dot" cx="' + f(L[0]) + '" cy="' + f(L[1]) + '" r="3.5"/>');
      out.push('<circle class="dot" cx="' + f(R[0]) + '" cy="' + f(R[1]) + '" r="3.5"/>');
      // the span, above the higher nail
      var top = Z0 - S * Math.max(0, h) - 16;
      out.push(ln("tick", L[0], top - 4, L[0], top + 4), ln("tick", R[0], top - 4, R[0], top + 4));
      out.push(ln("muted", L[0], top, R[0], top));
      out.push(tx("num", W / 2, top - 6, tr.num(d, 2) + " m"));
      return out.join("");
    },
  };
})());
