/* Q2, chapter 6, fig:cmt-slit. The apparatus of Nairz, Arndt and Zeilinger (2002): first slit s, 1.13 m, second slit a,
   1.33 m, detector with the width d, C70 with one speed v. Fresnel waves from a point source, averaged over the first slit
   (a box) and the detector (a Gaussian). a goes in half steps of 2 from 0.05 um. Lengths in um. */
phbFigure("cmt-slit", (function () {
  var W = 440, HT = 214, MAG = 1 + 1.33 / 1.13, HM = 475.04e-6;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function num(t, x, d) { return t.num(x, d).replace("-", "\u2212"); }
  function slit(g) { return 0.05 * Math.pow(2, (g - 1) / 2); }
  function cs(x) {
    var y = Math.abs(x), a = Math.PI * y * y / 2, p = (1 + 0.926 * y) / (2 + 1.792 * y + 3.104 * y * y);
    var q = 1 / (2 + 4.142 * y + 3.492 * y * y + 6.67 * y * y * y), e = x < 0 ? -1 : 1;
    return [e * (0.5 + p * Math.sin(a) - q * Math.cos(a)), e * (0.5 - p * Math.cos(a) - q * Math.sin(a))];
  }
  /* the profile on both sides of the middle, after the first slit and the detector; wave is false for the shadow */
  function profile(a, v, wave) {
    var ll = HM / v.v * 1.33e6, r = 1.6 * (a * MAG / 2 + (wave ? 0.886 * ll / a : 0)) + v.s + 2 * v.d, n = 320, h = r / n;
    var k = Math.sqrt(2 * MAG / ll), raw = [], sum = [0], out = [], i, j, x, p, q, b = v.s * 1.33 / 1.13 / 2;
    var sg = v.d / 2.3548, m = Math.min(n, Math.round(3.5 * sg / h)), w = [], flat = [], y;
    for (i = 0; i <= 2 * n; i++) {
      x = (i - n) * h;
      if (wave) {
        p = cs((x / MAG + a / 2) * k); q = cs((x / MAG - a / 2) * k);
        raw.push((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1]));
      } else raw.push(Math.max(0, Math.min(1, (a * MAG / 2 - Math.abs(x)) / h + 0.5)));
      if (i) sum.push(sum[i - 1] + (raw[i] + raw[i - 1]) / 2);
    }
    function at(z) {
      var c = Math.max(0, Math.min(2 * n, z)), l = Math.min(2 * n - 1, Math.floor(c));
      return sum[l] + (sum[l + 1] - sum[l]) * (c - l);
    }
    for (i = 0; i <= 2 * n; i++) flat.push(at(i + b / h) - at(i - b / h));
    for (j = 0; j <= m; j++) w.push(Math.exp(-j * j * h * h / 2 / sg / sg));
    for (i = n; i <= 2 * n; i++) {
      y = w[0] * flat[i];
      for (j = 1; j <= m; j++) y += w[j] * ((flat[i - j] || 0) + (flat[i + j] || 0));
      out.push(y);
    }
    return { h: h, y: out };
  }
  function width(p) {
    var top = Math.max.apply(null, p.y) / 2, i = p.y.length - 1;
    while (p.y[i] < top) i--;
    return 2 * p.h * (i + (p.y[i] - top) / (p.y[i] - p.y[i + 1]));
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var a = slit(v.g), w = width(profile(a, v, true)), z = width(profile(a, v, false));
      return { a: a, w: w, z: z, say: w < 0.96 * z ? "thin" : w > 1.5 * z ? "waves" : w < z * 1.06 && a > 4 ? "shadow" : w < z * 1.06 ? "floor" : "both" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi", y0 = 168;
      function curve(p) {
        var top = Math.max.apply(null, p.y), l = [], i, x;
        for (i = -p.y.length + 1; i < p.y.length; i++) {
          x = i * p.h;
          if (Math.abs(x) <= 40) l.push(f(104 + 2.3 * x) + "," + f(y0 - 126 * p.y[Math.abs(i)] / top));
        }
        return l;
      }
      var s = curve(profile(m.a, v, false)), c = curve(profile(m.a, v, true)), pw = [], ps = [], g;
      out.push('<polygon class="fill-soft" points="' + s[0].split(",")[0] + "," + y0 + " " + s.join(" ") + " " +
        s[s.length - 1].split(",")[0] + "," + y0 + '"/>');
      out.push('<polyline class="path" fill="none" points="' + c.join(" ") + '"/>', ln("axis", 12, y0, 196, y0));
      [-40, -20, 0, 20, 40].forEach(function (x) {
        out.push(ln("axis", 104 + 2.3 * x, y0, 104 + 2.3 * x, y0 + 4), tx("num", 104 + 2.3 * x, y0 + 16, num(t, x, 0)));
      });
      out.push(tx("lab", 104, 206, vi ? "vị trí ở máy dò (µm)" : "place at the detector (µm)"));
      function px(a) { return 244 + 70 * Math.log(a / 0.05) / Math.LN10; }
      function py(w) { return y0 - 72 * Math.log(w / 1) / Math.LN10; }
      [0.1, 1, 10].forEach(function (a) {
        out.push(ln("grid", px(a), y0, px(a), 20), tx("num", px(a), y0 + 16, num(t, a, a < 1 ? 1 : 0)));
      });
      [1, 10, 100].forEach(function (w) {
        out.push(ln("grid", 244, py(w), 430, py(w)), tx("num", 239, py(w) + 4, num(t, w, 0), "end"));
      });
      for (g = 1; g <= 18; g++) {
        pw.push(f(px(slit(g))) + "," + f(py(width(profile(slit(g), v, true)))));
        ps.push(f(px(slit(g))) + "," + f(py(width(profile(slit(g), v, false)))));
      }
      out.push(ln("axis", 244, y0, 430, y0), ln("axis", 244, y0, 244, 20));
      out.push('<polyline class="ref" fill="none" points="' + ps.join(" ") + '"/>');
      out.push('<polyline class="path" fill="none" points="' + pw.join(" ") + '"/>');
      out.push('<circle class="fill-a" cx="' + f(px(m.a)) + '" cy="' + f(py(m.w)) + '" r="4.5"/>');
      out.push(tx("lab", 336, 206, vi ? "độ rộng khe (µm)" : "width of the slit (µm)"));
      out.push(tx("lab", 336, 13, vi ? "độ rộng chùm (µm)" : "width of the beam (µm)"));
      return out.join("");
    },
  };
})());
