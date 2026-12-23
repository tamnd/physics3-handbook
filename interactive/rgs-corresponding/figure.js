/* T1, chapter 13, fig:rgs-reduced. The densities of liquid and gas in equilibrium for eight simple fluids and water
   [@lemmon2026], from coexistence.csv of data/T1/nist-webbook-real-gases. Each fluid is a row: its sign, the critical
   temperature (K) and density (mol/L), the reduced density of its liquid at 0.80 of the critical temperature, and rows
   of temperature, density of the liquid and density of the gas. The slider s takes the axes from kelvins and moles
   for each litre (s = 0) to the units of the critical point (s = 1): a temperature T is drawn at
   T/(290^(1-s) Tc^s) and a density r at r/(20^(1-s) rc^s). */
phbFigure("rgs-corresponding", (function () {
  var D = [
    ["Ne", 44.4, 24.1, 2.122, [
      [25.3, 61.30, 0.28], [28.0, 58.98, 0.60], [30.6, 56.49, 1.14], [33.3, 53.74, 1.98], [36.0, 50.59, 3.27],
      [38.6, 46.79, 5.26], [41.3, 41.72, 8.54], [44.0, 32.16, 16.33], [44.2, 30.17, 18.18]]],
    ["Ar", 150.687, 13.4074, 2.162, [
      [85.1, 35.26, 0.12], [94.2, 33.85, 0.27], [103.2, 32.33, 0.53], [112.3, 30.68, 0.96],
      [121.3, 28.82, 1.62], [130.3, 26.65, 2.64], [139.4, 23.85, 4.32], [148.4, 19.02, 8.08],
      [149.9, 17.16, 9.76]]],
    ["Kr", 209.48, 10.85, 2.191, [
      [118.4, 28.96, 0.10], [130.9, 27.79, 0.22], [143.5, 26.54, 0.43], [156.1, 25.17, 0.78],
      [168.6, 23.64, 1.32], [181.2, 21.84, 2.16], [193.8, 19.54, 3.55], [206.3, 15.54, 6.70],
      [208.4, 13.89, 8.14]]],
    ["Xe", 289.733, 8.4, 2.198, [
      [163.7, 22.48, 0.07], [181.1, 21.57, 0.16], [198.5, 20.60, 0.33], [215.9, 19.55, 0.59],
      [233.2, 18.36, 1.01], [250.6, 16.97, 1.64], [268.0, 15.19, 2.70], [285.4, 12.12, 5.09],
      [288.3, 10.87, 6.20]]],
    ["N₂", 126.192, 11.1839, 2.182, [
      [70.7, 29.83, 0.07], [78.2, 28.63, 0.18], [85.8, 27.35, 0.38], [93.4, 25.96, 0.70], [101.0, 24.40, 1.22],
      [108.5, 22.58, 2.03], [116.1, 20.28, 3.36], [123.7, 16.50, 6.20], [125.6, 14.38, 8.08]]],
    ["O₂", 154.581, 13.63, 2.176, [
      [86.6, 36.22, 0.10], [95.8, 34.77, 0.23], [105.1, 33.23, 0.48], [114.4, 31.54, 0.88],
      [123.7, 29.66, 1.51], [132.9, 27.46, 2.50], [142.2, 24.66, 4.12], [151.5, 20.07, 7.58],
      [153.8, 17.48, 9.86]]],
    ["CO", 132.86, 10.85, 2.205, [
      [74.4, 29.42, 0.07], [82.4, 28.20, 0.17], [90.3, 26.91, 0.36], [98.3, 25.50, 0.67], [106.3, 23.93, 1.17],
      [114.3, 22.10, 1.95], [122.2, 19.80, 3.25], [130.2, 16.15, 6.01], [132.2, 14.07, 7.86]]],
    ["CH₄", 190.564, 10.139, 2.170, [
      [106.7, 26.77, 0.08], [118.1, 25.73, 0.18], [129.6, 24.60, 0.36], [141.0, 23.38, 0.67],
      [152.5, 22.00, 1.14], [163.9, 20.38, 1.87], [175.3, 18.32, 3.07], [186.8, 14.93, 5.62],
      [189.6, 13.01, 7.34]]],
    ["H₂O", 647.096, 17.873728, 2.506, [
      [362.4, 53.61, 0.02], [401.2, 51.98, 0.08], [440.0, 49.99, 0.21], [478.9, 47.62, 0.49],
      [517.7, 44.79, 1.01], [556.5, 41.31, 1.95], [595.3, 36.73, 3.73], [634.2, 28.96, 8.21],
      [643.9, 24.57, 11.62]]],
  ];
  // the van der Waals equation: reduced temperature, reduced densities of the liquid and of the gas
  var VDW = [
    [0.5, 2.458, 0.022], [0.55, 2.388, 0.038], [0.6, 2.312, 0.060], [0.65, 2.230, 0.089], [0.7, 2.140, 0.128],
    [0.75, 2.042, 0.177], [0.8, 1.933, 0.240], [0.85, 1.807, 0.320], [0.9, 1.657, 0.426], [0.94, 1.507, 0.542],
    [0.97, 1.356, 0.668], [0.985, 1.250, 0.762], [0.995, 1.143, 0.861], [1, 1, 1],
  ];
  var W = 380, H = 250, X0 = 48, X1 = 344, Y0 = 212, Y1 = 26, XM = 3.2, YM = 1.1;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sx(x) { return X0 + (X1 - X0) * x / XM; }
  function sy(y) { return Y0 - (Y0 - Y1) * y / YM; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = D[v.k - 1];
      return { tc: d[1], rc: d[2], rl: d[3], say: v.k === 9 ?
        // the coolest point of water lies above the picture until the axes are stretched a little
        (d[4][0][0] / (Math.pow(290, 1 - v.s / 100) * Math.pow(d[1], v.s / 100)) > YM ? "hot" : "water") : v.s < 1 ? "own" : v.s < 100 ? "way" : "one" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = v.s / 100;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      function xt(x, lab) { out.push(ln("grid", sx(x), Y0, sx(x), Y1), tx("num", sx(x), Y0 + 15, lab)); }
      function yt(y, lab) { out.push(ln("grid", X0, sy(y), X1, sy(y)), tx("num", X0 - 5, sy(y) + 3.5, lab, "end")); }
      if (v.s < 1) {
        [0, 20, 40, 60].forEach(function (x) { xt(x / 20, t.num(x, 0)); });
        [0, 100, 200, 300].forEach(function (y) { yt(y / 290, t.num(y, 0)); });
      } else if (v.s === 100) {
        [0, 1, 2, 3].forEach(function (x) { xt(x, t.num(x, 0)); });
        [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (y) { yt(y, t.num(y, 1)); });
        out.push('<path class="alt" d="' + VDW.filter(function (q) { return q[1] <= XM; }).map(function (q, k) {
          return (k ? "L" : "M") + f(sx(q[1])) + " " + f(sy(q[0]));
        }).join("") + VDW.slice().reverse().map(function (q) {
          return "L" + f(sx(q[2])) + " " + f(sy(q[0]));
        }).join("") + '"/>');
      }
      var ty = v.s < 1 ? (vi ? "nhiệt độ (K)" : "temperature (K)") : v.s === 100 ?
        (vi ? "nhiệt độ rút gọn" : "reduced temperature") :
        (vi ? "nhiệt độ, đang đổi thang" : "temperature, axis on the way");
      var tr = v.s < 1 ? (vi ? "mật độ (mol/L)" : "density (mol/L)") : v.s === 100 ?
        (vi ? "mật độ rút gọn" : "reduced density") :
        (vi ? "mật độ, đang đổi thang" : "density, axis on the way");
      out.push(tx("lab", X0 - 18, 12, ty, "start"), tx("lab", X1 + 6, Y0 + 30, tr, "end"));
      D.forEach(function (d, i) {
        var on = i === v.k - 1;
        if (i === 8 && !on) return;
        var kt = Math.pow(290, 1 - s) * Math.pow(d[1], s), kr = Math.pow(20, 1 - s) * Math.pow(d[2], s);
        var top = null;
        d[4].forEach(function (q) {
          var y = q[0] / kt;
          if (y > YM) return;
          top = q;
          [q[1] / kr, q[2] / kr].forEach(function (x) {
            if (x > XM) return;
            out.push('<circle class="' + (on ? "dot-a" : "muted") + '" cx="' + f(sx(x)) + '" cy="' + f(sy(y)) +
              '" r="' + (on ? 3.4 : 2.2) + '"/>');
          });
        });
        if (on && top) out.push(tx("lab a", sx(top[1] / kr) + 8, sy(top[0] / kt) - 5, d[0], "start"));
      });
      return out.join("");
    },
  };
})());
