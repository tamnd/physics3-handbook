/* Q2, chapter 3, fig:tnl-alpha-hill. The 82 nuclei of fig:tnl-opening in the order of their energies: symbol, Z, A, Q
   in MeV from AME2020, the half-life for alpha decay in s from NUBASE2020. n is the place in the list. r_1 = 1.46 fm
   A_d^(1/3), G is eq:tnl-gamow-hill and the half-life eq:tnl-alpha-life, as in figs/Q2/_q2_03b.py. */
phbFigure("tnl-alpha", (function () {
  var HC = 197.3269804, E2 = 1.4399645, U = 931.49410372, C = 2.99792458e23, R0 = 1.46;
  var LIST = [
    ["Th", 90, 232, 4.0816, 4.418e+17], ["U", 92, 238, 4.2699, 1.408e+17], ["U", 92, 236, 4.5730, 7.391e+14],
    ["Pu", 94, 244, 4.6656, 2.569e+15], ["Th", 90, 230, 4.7700, 2.379e+12], ["U", 92, 234, 4.8575, 7.747e+12],
    ["Ra", 88, 226, 4.8707, 5.049e+10], ["Pu", 94, 242, 4.9842, 1.183e+13], ["Cm", 96, 248, 5.1618, 1.199e+13],
    ["Pu", 94, 240, 5.2558, 2.070e+11], ["Po", 84, 206, 5.3270, 1.395e+07], ["Po", 84, 210, 5.4075, 1.196e+07],
    ["U", 92, 232, 5.4136, 2.174e+09], ["Cm", 96, 246, 5.4751, 1.485e+11], ["Po", 84, 204, 5.4849, 1.891e+06],
    ["Th", 90, 228, 5.5202, 6.035e+07], ["Rn", 86, 222, 5.5904, 3.302e+05], ["Pu", 94, 238, 5.5933, 2.768e+09],
    ["Po", 84, 202, 5.7010, 1.394e+05], ["Ra", 88, 224, 5.7889, 3.138e+05], ["Pu", 94, 236, 5.8671, 9.019e+07],
    ["Cm", 96, 244, 5.9016, 5.715e+08], ["Cf", 98, 254, 5.9269, 1.686e+09], ["Po", 84, 200, 5.9816, 6.222e+03],
    ["U", 92, 230, 5.9925, 1.748e+06], ["Po", 84, 218, 6.1148, 1.859e+02], ["Cf", 98, 250, 6.1285, 4.131e+08],
    ["Rn", 86, 210, 6.1590, 9.000e+03], ["Cm", 96, 242, 6.2156, 1.407e+07], ["Cf", 98, 252, 6.2169, 8.614e+07],
    ["Rn", 86, 208, 6.2607, 2.356e+03], ["Po", 84, 198, 6.3097, 1.853e+02], ["Rn", 86, 206, 6.3837, 5.487e+02],
    ["Rn", 86, 212, 6.3851, 1.434e+03], ["Rn", 86, 220, 6.4047, 5.560e+01], ["Th", 90, 226, 6.4525, 1.842e+03],
    ["Rn", 86, 204, 6.5467, 1.029e+02], ["Po", 84, 196, 6.6582, 5.989e+00], ["Cm", 96, 238, 6.6703, 2.063e+05],
    ["Ra", 88, 222, 6.6779, 3.360e+01], ["Rn", 86, 202, 6.7738, 1.244e+01], ["U", 92, 228, 6.7995, 5.600e+02],
    ["Cf", 98, 246, 6.8616, 1.285e+05], ["Po", 84, 216, 6.9063, 1.440e-01], ["Fm", 100, 256, 7.0253, 1.164e+05],
    ["Rn", 86, 200, 7.0434, 1.185e+00], ["Cm", 96, 236, 7.0670, 2.267e+03], ["Rn", 86, 218, 7.2625, 3.375e-02],
    ["Ra", 88, 214, 7.2726, 2.438e+00], ["Ra", 88, 208, 7.2731, 1.276e+00], ["Th", 90, 224, 7.2986, 1.040e+00],
    ["Fm", 100, 254, 7.3073, 1.167e+04], ["Cf", 98, 244, 7.3290, 1.560e+03], ["Rn", 86, 198, 7.3494, 6.925e-02],
    ["Cf", 98, 242, 7.5169, 3.433e+02], ["Ra", 88, 220, 7.5939, 1.810e-02], ["Po", 84, 190, 7.6933, 2.450e-03],
    ["U", 92, 226, 7.7008, 2.690e-01], ["Cf", 98, 240, 7.7110, 4.091e+01], ["Po", 84, 214, 7.8335, 1.635e-04],
    ["Ra", 88, 202, 7.8803, 4.100e-03], ["Th", 90, 222, 8.1326, 2.240e-03], ["Rn", 86, 216, 8.1978, 2.900e-05],
    ["No", 102, 254, 8.2262, 5.689e+01], ["Fm", 100, 246, 8.3793, 1.652e+00], ["U", 92, 216, 8.5306, 6.900e-03],
    ["Ra", 88, 218, 8.5403, 2.591e-05], ["No", 102, 252, 8.5487, 3.649e+00], ["No", 102, 256, 8.5815, 2.926e+00],
    ["U", 92, 224, 8.6282, 3.960e-04], ["U", 92, 218, 8.7748, 3.540e-04], ["Rf", 104, 256, 8.9257, 2.129e+00],
    ["Po", 84, 212, 8.9542, 2.944e-07], ["Th", 90, 220, 8.9732, 1.020e-05], ["Rf", 104, 258, 9.1961, 2.551e-01],
    ["Rn", 86, 214, 9.2085, 2.590e-07], ["U", 92, 222, 9.4812, 4.700e-06], ["Ra", 88, 216, 9.5258, 1.720e-07],
    ["Th", 90, 218, 9.8491, 1.220e-07], ["Sg", 106, 260, 9.9006, 1.707e-02], ["Hs", 108, 266, 10.3457, 3.947e-03],
    ["Hs", 108, 264, 10.5908, 1.000e+00]
  ];
  var W = 420, HT = 226, X0 = 34, X1 = 262, Y0 = 196, XA = 330, RM = 70;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sub" dy="-5">' + s + '</tspan><tspan dy="5">&#8203;</tspan>'; }
  function log10(x) { return Math.log(x) / Math.LN10; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var d = LIST[Math.round(v.n) - 1], ad = d[2] - 4, zd = d[1] - 2, mu = 4.0026 * ad / d[2] * U;
      var r1 = R0 * Math.pow(ad, 1 / 3), r2 = 2 * zd * E2 / d[3], b = Math.acos(Math.sqrt(r1 / r2));
      var g = 2 * r2 * Math.sqrt(2 * mu * d[3]) / HC * (b - Math.sin(b) * Math.cos(b));
      var t = Math.LN2 * 2 * r1 / (Math.sqrt(2 * d[3] / mu) * C) * Math.exp(g), x = log10(t / d[4]);
      return { q: d[3], r2: r2, g: g, lc: log10(t), lm: log10(d[4]),
        say: x < -2 ? "far" : x < -0.6 ? "short" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var d = LIST[Math.round(v.n) - 1], r1 = R0 * Math.pow(d[2] - 4, 1 / 3), z = 2 * (d[1] - 2) * E2;
      var p = "", a = "", i, r;
      function sx(x) { return X0 + (X1 - X0) * x / RM; }
      function sy(u) { return 152 - 4.1 * u; }
      function sl(l) { return Y0 - (Y0 - 30) * (l + 8) / 28; }
      for (i = 0; i <= 120; i++) {
        r = r1 * Math.pow(RM / r1, i / 120);
        p += "L" + f(sx(r)) + " " + f(sy(z / r));
        if (r < m.r2) a += "L" + f(sx(r)) + " " + f(sy(z / r));
      }
      out.push('<path class="soft" d="M' + f(sx(r1)) + " " + f(sy(m.q)) + a +
        "L" + f(sx(m.r2)) + " " + f(sy(m.q)) + 'Z"/>');
      out.push('<path class="path" fill="none" d="M' + f(X0) + " " + f(sy(-9)) + "L" +
        f(sx(r1)) + " " + f(sy(-9)) + p + '"/>');
      out.push(ln("ref", X0, sy(m.q), X1, sy(m.q)), tx("lab", X1 + 3, sy(m.q) + 4, it("Q"), "start"));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, 24), tx("lab", X0 + 4, 20, "MeV", "start"));
      [0, 10, 20, 30].forEach(function (u) {
        out.push(ln("grid", X0, sy(u), X1, sy(u)), tx("num", X0 - 5, sy(u) + 4, t.num(u, 0), "end"));
      });
      [0, 20, 40, 60].forEach(function (x) {
        out.push(ln("tick", sx(x), Y0, sx(x), Y0 + 4), tx("num", sx(x), Y0 + 16, t.num(x, 0)));
      });
      out.push(tx("lab", X1 + 4, Y0 + 16, "fm", "end"));
      out.push(tx("lab", (X0 + X1) / 2 + 30, 40, sup(String(d[2])) + d[0]));
      out.push(ln("axis", XA, Y0, XA, 24));
      [-6, 0, 6, 12, 18].forEach(function (l) {
        out.push(ln("tick", XA - 4, sl(l), XA + 4, sl(l)),
          tx("num", XA - 8, sl(l) + 4, l ? "10" + sup(t.num(l, 0).replace("-", "\u2212")) : "1", "end"));
      });
      out.push(tx("lab", XA + 25, 16, vi ? "chu kì bán rã (s)" : "half-life (s)"));
      out.push('<circle class="fill-a" cx="' + f(XA + 14) + '" cy="' + f(sl(m.lc)) + '" r="4"/>');
      out.push('<circle class="fill-ink" cx="' + f(XA + 36) + '" cy="' + f(sl(m.lm)) + '" r="4"/>');
      out.push(tx("num", XA + 14, Y0 + 14, vi ? "tính" : "computed"));
      out.push(tx("num", XA + 36, Y0 + 26, vi ? "đo" : "measured"));
      return out.join("");
    },
  };
})());
