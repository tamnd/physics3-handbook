/* Q2, chapter 12, fig:vwk-bond-curve. The ion H2+ with the two mixtures of the 1s states of its protons. r is the distance of the
   protons in Bohr radii. p and m are the energies of the sum and of the difference in eV, counted from a hydrogen atom and a free
   proton, and s is the overlap. */
phbFigure("vwk-bond", (function () {
  var W = 440, HT = 230, EH = 27.2114, Y = 188, H = 156, X = 36, S = 172, X2 = 256, S2 = 168;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function overlap(r) { return Math.exp(-r) * (1 + r + r * r / 3); }
  function energy(r, z) {
    var c = 1 / r - Math.exp(-2 * r) * (1 + 1 / r), a = Math.exp(-r) * (1 + r);
    return EH * (1 / r - (c + z * a) / (1 + z * overlap(r)));
  }
  function rho(x, r, z) {
    var w = Math.exp(-Math.abs(x + r / 2)) + z * Math.exp(-Math.abs(x - r / 2));
    return w * w / (2 * (1 + z * overlap(r)));
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      return { p: energy(v.r, 1), m: energy(v.r, -1), s: overlap(v.r),
        say: v.r > 6.95 ? "far" : v.r > 2.65 ? "pull" : v.r > 2.35 ? "well" : "push" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var g = H / 12, h = H / 1.6, i, r, x;
      function px(q) { return X + S * q / 8; }
      function ye(e) { return Y - g * (e + 4); }
      function xx(q) { return X2 + S2 * (q + 7) / 14; }
      [-4, 0, 4, 8].forEach(function (q) {
        out.push(ln("grid", X, ye(q), X + S, ye(q)), tx("num", X - 5, ye(q) + 4, t.num(q, 0).replace("-", "\u2212"), "end"));
      });
      [-1, 1].forEach(function (z) {
        var pts = [], den = [];
        for (i = 0; i <= 360; i++) { r = 0.8 + i / 50; if (energy(r, z) <= 8) pts.push([px(r), ye(energy(r, z))]); }
        for (i = 0; i <= 280; i++) { x = -7 + i / 20; den.push([xx(x), Y - h * rho(x, v.r, z)]); }
        [-v.r / 2, v.r / 2].forEach(function (q) { den.push([xx(q), Y - h * rho(q, v.r, z)]); });
        den.sort(function (a, b) { return a[0] - b[0]; });
        out.push(poly(z > 0 ? "path" : "line", pts), poly(z > 0 ? "path" : "line", den));
        r = z > 0 ? m.p : m.m;
        if (r <= 8) out.push('<circle class="' + (z > 0 ? "fill-a" : "fill-ink") + '" cx="' + f(px(v.r)) + '" cy="' + f(ye(r)) + '" r="4"/>');
      });
      out.push(ln("axis", X, Y, X + S, Y), ln("axis", X, Y, X, Y - H), ln("axis", X2, Y, X2 + S2, Y));
      [-v.r / 2, v.r / 2].forEach(function (q) {
        out.push('<circle class="fill-ink" cx="' + f(xx(q)) + '" cy="' + Y + '" r="4"/>');
      });
      [0, 2, 4, 6, 8].forEach(function (q) { out.push(tx("num", px(q), Y + 14, t.num(q, 0))); });
      [-6, -3, 0, 3, 6].forEach(function (q) { out.push(tx("num", xx(q), Y + 16, t.num(q, 0).replace("-", "\u2212"))); });
      out.push(tx("lab", X + S / 2, Y + 33, vi ? "khoảng cách R (bán kính Bohr)" : "distance R (Bohr radii)"));
      out.push(tx("lab", X + S / 2, 14, vi ? "năng lượng (eV)" : "energy (eV)"));
      out.push(tx("lab", X2 + S2 / 2, Y + 33, vi ? "vị trí trên đường nối (bán kính Bohr)" : "place on the line (Bohr radii)"));
      out.push(tx("lab", X2 + S2 / 2, 14, vi ? "mật độ của electron" : "density of the electron"));
      out.push(ln("path", X + 92, 42, X + 108, 42), tx("num", X + 113, 46, vi ? "tổng" : "sum", "start"));
      out.push(ln("line", X + 92, 57, X + 108, 57), tx("num", X + 113, 61, vi ? "hiệu" : "difference", "start"));
      return out.join("");
    },
  };
})());
