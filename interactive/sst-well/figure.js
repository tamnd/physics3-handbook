/* Q2, chapter 2, fig:sst-circle. A square well of the depth u (eV) and the width a (nm) for an electron. Left: the
   circle of the radius z0 and the branches z tan z (even) and -z cot z (odd), eq:sst-circle. Right: the well with its
   levels and normalized states. The crossings come from n pi/2 - asin(z/z0) = z by halving, eq:sst-iterate.
   Same numbers as figs/Q2/_q2_02.py. */
phbFigure("sst-well", (function () {
  var EPS = Math.pow(1.054571817e-34, 2) / (2 * 9.1093837139e-31) / 1.602176634e-19 * 1e18;   // hbar^2/2m, eV nm^2
  var W = 420, HT = 226, OX = 26, OY = 198, S = 20.5, TOP = 8, X0 = 250, X1 = 410, Y0 = 198, Y1 = 34;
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
  function zero(n, z0) {
    var lo = (n - 1) * Math.PI / 2, hi = Math.min(n * Math.PI / 2, z0), k, q;
    for (k = 0; k < 60; k++) {
      q = (lo + hi) / 2;
      if (n * Math.PI / 2 - Math.asin(Math.min(1, q / z0)) > q) lo = q; else hi = q;
    }
    return lo;
  }
  function radius(v) { return v.a / 2 * Math.sqrt(v.u / EPS); }
  function shape(n, z0, z, x) {
    var y = Math.sqrt(z0 * z0 - z * z), s = Math.abs(2 * x), g = n % 2 ? Math.cos : Math.sin, r;
    r = s <= 1 ? g(z * s) : g(z) * Math.exp(-y * (s - 1));
    return (n % 2 || x > 0 ? r : -r) / Math.sqrt(0.5 + 0.5 / y);
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var z0 = radius(v), n = 1 + Math.floor(2 * z0 / Math.PI), z = zero(1, z0), zn = zero(n, z0);
      var top = v.u * Math.pow(zn / z0, 2);
      return { z0: z0, n: n, e1: v.u * Math.pow(z / z0, 2), en: top,
        say: n === 1 ? (z0 < 0.6 ? "shallow" : "one") : v.u - top < 0.04 * v.u ? "rim" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var n, z, q, d, y, e, k, h = v.a / 2;
      function px(q) { return OX + S * q; }
      function py(q) { return OY - S * q; }
      function sx(x) { return X0 + (X1 - X0) * (x + 0.8) / 1.6; }
      function sy(w) { return Y0 - (Y0 - Y1) * w / 16; }
      out.push(ln("axis", OX, OY, px(TOP) + 4, OY), ln("axis", OX, OY, OX, py(TOP) - 2));
      out.push(tx("lab", OX, 16, vi ? "đường tròn" : "the circle", "start"));
      out.push(tx("lab", X0, 16, vi ? "giếng và các mức" : "the well and its levels", "start"));
      for (q = 0; q <= 8; q += 2) {
        out.push(ln("tick", px(q), OY, px(q), OY + 4), tx("num", px(q), OY + 16, t.num(q, 0)));
      }
      out.push(tx("lab", px(TOP) + 10, OY + 4, it("z"), "start"), tx("lab", OX - 8, py(TOP) + 6, it("ζ"), "end"));
      for (n = 1; n <= 5; n++) {                      // the branches, up to the edge of the plot
        for (d = "", k = 0; k <= 120; k++) {
          q = 1 - k / 120;                            // small steps where the branch is steep
          z = (n - 1 + 0.999 * (1 - q * q * q)) * Math.PI / 2;
          y = n % 2 ? z * Math.tan(z) : -z / Math.tan(z);
          if (z > TOP || y > TOP || y < -0.01) continue;
          d += (d ? "L" : "M") + f(px(z)) + " " + f(py(Math.max(0, y)));
        }
        if (d) out.push('<path class="' + (n % 2 ? "line" : "ref") + '" fill="none" d="' + d + '"/>');
      }
      for (d = "", k = 0; k <= 60; k++) {
        q = k * Math.PI / 120;
        d += (k ? "L" : "M") + f(px(m.z0 * Math.cos(q))) + " " + f(py(m.z0 * Math.sin(q)));
      }
      out.push('<path class="path" d="' + d + '"/>');
      d = [[-0.8, v.u], [-h, v.u], [-h, 0], [h, 0], [h, v.u], [0.8, v.u]].map(function (p) {
        return f(sx(p[0])) + " " + f(sy(p[1]));
      }).join("L");
      out.push('<path class="line" fill="none" d="M' + d + '"/>');
      for (n = 1; n <= m.n; n++) {
        z = zero(n, m.z0); e = v.u * Math.pow(z / m.z0, 2);
        y = Math.sqrt(m.z0 * m.z0 - z * z);
        out.push('<circle class="dot" cx="' + f(px(z)) + '" cy="' + f(py(y)) + '" r="3"/>');
        out.push(ln("ref", X0, sy(e), X1, sy(e)));
        out.push('<path class="path" d="' + line(shape.bind(null, n, m.z0, z), -0.8 / v.a, 0.8 / v.a, 240,
          function (x) { return sx(x * v.a); }, function (w) { return sy(e) - 6 * w; }) + '"/>');
      }
      [0, 5, 10, 15].forEach(function (w) { out.push(tx("num", X0 - 5, sy(w) + 4, t.num(w, 0), "end")); });
      out.push(tx("lab", X0 - 5, Y1 - 2, "eV", "end"));
      [-0.5, 0, 0.5].forEach(function (x) {
        out.push(ln("tick", sx(x), Y0, sx(x), Y0 + 4), tx("num", sx(x), Y0 + 16, t.num(x, x ? 1 : 0)));
      });
      out.push(tx("lab", X1, Y0 + 16, "nm"));
      return out.join("");
    },
  };
})());
