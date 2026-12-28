/* Q2, chapter 2, fig:sst-over. Two wells of 0.5 nm with walls of 10 eV and a barrier of the width b (nm) and the
   height w (eV) between them. The pair of levels comes from joining cosh or sinh in the
   barrier, sine in the well and the tail outside. The electron starts as (psi_e + psi_o)/sqrt(2) on the left,
   and s counts the time in units of h/(2 Delta) (eq:sst-over). Same numbers as figs/Q2/_q2_02b.py. */
phbFigure("sst-double", (function () {
  var EPS = Math.pow(1.054571817e-34, 2) / (2 * 9.1093837139e-31) / 1.602176634e-19 * 1e18;   // hbar^2/2m, eV nm^2
  var H = 2 * Math.PI * 1.054571817e-34 / 1.602176634e-19 * 1e15, A = 0.5, U = 10, XM = 0.9;
  var W = 420, HT = 226, X0 = 34, X1 = 204, X2 = 238, X3 = 408, Y0 = 198, Y1 = 34;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">&#8203;</tspan>'; }
  function line(fn, x0, x1, n, sx, sy) {
    for (var d = "", k = 0, x; k <= n; k++) {
      x = x0 + (x1 - x0) * k / n;
      d += (k ? "L" : "M") + f(sx(x)) + " " + f(sy(fn(x)));
    }
    return d;
  }
  // the wave number in the well, the tails outside and in the barrier, psi and its slope at the edge of the barrier
  function inner(v, e, odd) {
    var p = Math.sqrt((v.w - e) / EPS), c = Math.cosh(p * v.b / 2), s = Math.sinh(p * v.b / 2);
    return { k: Math.sqrt(e / EPS), q: Math.sqrt((U - e) / EPS), p: p, y: odd ? s : c, d: odd ? p * c : p * s };
  }
  function miss(v, e, odd) {
    var g = inner(v, e, odd), c = Math.cos(g.k * A), s = Math.sin(g.k * A);
    return -g.y * g.k * s + g.d * c + g.q * (g.y * c + g.d / g.k * s);
  }
  function level(v, odd) {                          // the lowest zero of the mismatch, by steps and then by halving
    var lo = 0.02, hi, k, q;
    while (miss(v, lo + 0.02, odd) > 0) lo += 0.02;
    for (hi = lo + 0.02, k = 0; k < 60; k++) {
      q = (lo + hi) / 2;
      if (miss(v, q, odd) > 0) lo = q; else hi = q;
    }
    return lo;
  }
  function raw(v, e, odd, x) {
    var g = inner(v, e, odd), r = Math.abs(x) - v.b / 2, s = odd && x < 0 ? -1 : 1, u = g.k * Math.min(r, A);
    if (r < 0) return odd ? Math.sinh(g.p * x) : Math.cosh(g.p * x);
    return s * (g.y * Math.cos(u) + g.d / g.k * Math.sin(u)) * Math.exp(-g.q * Math.max(0, r - A));
  }
  function norm(v, e, odd) {
    for (var s = 0, k = -400; k <= 400; k++) s += Math.pow(raw(v, e, odd, k / 200), 2);
    return 1 / Math.sqrt(s / 200);
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var e = level(v, false), o = level(v, true), d = o - e, r = v.s - 2 * Math.floor(v.s / 2);
      return { e: e, o: o, d: 1000 * d, t: H / 2 / d,
        say: r < 0.1 || r > 1.9 ? "left" : Math.abs(r - 1) < 0.1 ? "right" : Math.abs(r - 0.5) < 0.1 ||
          Math.abs(r - 1.5) < 0.1 ? "both" : r < 1 ? "going" : "back" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var ne = norm(v, m.e, false), no = norm(v, m.o, true), co = Math.cos(Math.PI * v.s), g = v.b / 2, d;
      function sx(x) { return X0 + (X1 - X0) * (x + XM) / (2 * XM); }
      function sr(x) { return X2 + (X3 - X2) * (x + XM) / (2 * XM); }
      function sy(w) { return Y0 - 64 * w / 10; }
      function sp(y) { return 84 - 23 * y; }
      function sd(y) { return Y0 - (Y0 - Y1) * y / 4.4; }
      function box(x, w) {
        return '<path class="line" fill="none" d="M' + [[-XM, U], [-g - A, U], [-g - A, 0], [-g, 0], [-g, v.w],
          [g, v.w], [g, 0], [g + A, 0], [g + A, U], [XM, U]].map(
          function (p) { return f(x(p[0])) + " " + f(w(p[1])); }).join("L") + '"/>';
      }
      out.push(tx("lab", X0, 16, vi ? "hai trạng thái" : "the two states", "start"));
      out.push(tx("lab", X2, 16, vi ? "mật độ" : "density", "start"));
      out.push(ln("grid", X0, sp(0), X1, sp(0)));
      d = line(function (x) { return ne * raw(v, m.e, false, x); }, -XM, XM, 240, sx, sp);
      out.push('<path class="path" d="' + d + '"/>');
      d = line(function (x) { return no * raw(v, m.o, true, x); }, -XM, XM, 240, sx, sp);
      out.push('<path class="ref" fill="none" d="' + d + '"/>');
      out.push(box(sx, sy));
      out.push(ln("path", sx(-g - A), sy(m.e), sx(g + A), sy(m.e)), ln("ref", sx(-g - A), sy(m.o), sx(g + A), sy(m.o)));
      out.push(tx("num", X0 - 5, sy(0) + 4, t.num(0, 0), "end"), tx("num", X0 - 5, sy(10) + 4, t.num(10, 0), "end"));
      out.push(tx("lab", X0 - 5, sy(5) + 4, "eV", "end"));
      d = line(function (x) {
        var a = ne * raw(v, m.e, false, x), b = -no * raw(v, m.o, true, x);
        return (a * a + b * b) / 2 + a * b * co;
      }, -XM, XM, 240, sr, sd);
      out.push('<path class="soft" d="' + d + "L" + f(X3) + " " + f(Y0) + "L" + f(X2) + " " + f(Y0) + 'Z"/>');
      out.push('<path class="path" d="' + d + '"/>', ln("axis", X2, Y0, X3, Y0));
      [-g - A, -g, g, g + A].forEach(function (x) { out.push(ln("ref", sr(x), Y0, sr(x), Y1 + 8)); });
      [-0.5, 0, 0.5].forEach(function (x) {
        out.push(ln("tick", sx(x), Y0, sx(x), Y0 + 4), tx("num", sx(x), Y0 + 16, t.num(x, x ? 1 : 0)));
        out.push(ln("tick", sr(x), Y0, sr(x), Y0 + 4), tx("num", sr(x), Y0 + 16, t.num(x, x ? 1 : 0)));
      });
      out.push(tx("lab", X1, Y0 + 16, "nm"), tx("lab", X3, Y0 + 16, "nm"));
      return out.join("");
    },
  };
})());
