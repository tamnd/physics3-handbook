/* T1, chapter 9, fig:frg-cycle (b). The ideal vapour-compression cycle of isobutane on a T-s diagram, between the
   temperature T_c of the evaporator and T_h of the condenser. TAB is the saturation table of
   data/T1/nist-webbook-fluids/extract/isobutane.csv [@lemmon2026], one row each 5 K: T (K), p (MPa), h_l, s_l, h_v,
   s_v (kJ/kg and kJ/(kg K)). The states are those of cycle() in figs/T1/_t1_09.py and of examples/T1/cycle/fridge.go:
   1 saturated vapour at T_c; 2 at the pressure of T_h with s2 = s1, inside the dome for these sliders; 3 saturated
   liquid at T_h; 4 after the throttle, with h4 = h3. Then q_c = h1 - h4, w = h2 - h1 and K_fr = q_c/w. The shaded
   area under 4 to 1 is T_c (s1 - s4) = q_c. At the start values, -25 °C and 40 °C, the cycle is that of
   tbl:frg-states and of the still picture figs/T1/t1-09-cycle.py: q_c = 224.7 kJ/kg, w = 81.7 kJ/kg and K = 2.75. */
phbFigure("frg-cycle", (function () {
  var W = 380, H = 240, X0 = 50, X1 = 330, Y0 = 210, Y1 = 20, SMAX = 2.6, TMAX = 420;
  var TAB = [
    [203.15, 0.0047753, 51.439, 0.37487, 463.48, 2.4031], [208.15, 0.0067146, 61.380, 0.42319, 469.63, 2.3845],
    [213.15, 0.0092683, 71.413, 0.47081, 475.85, 2.3683], [218.15, 0.012576, 81.540, 0.51774, 482.14, 2.3541],
    [223.15, 0.016797, 91.764, 0.56405, 488.49, 2.3419], [228.15, 0.022107, 102.09, 0.60976, 494.89, 2.3315],
    [233.15, 0.028702, 112.51, 0.65491, 501.35, 2.3227], [238.15, 0.036797, 123.04, 0.69955, 507.85, 2.3154],
    [243.15, 0.046622, 133.68, 0.74369, 514.40, 2.3095], [248.15, 0.058427, 144.43, 0.78738, 520.99, 2.3048],
    [253.15, 0.072477, 155.30, 0.83064, 527.61, 2.3013], [258.15, 0.089053, 166.29, 0.87351, 534.26, 2.2989],
    [263.15, 0.10845, 177.40, 0.91601, 540.93, 2.2975], [268.15, 0.13098, 188.63, 0.95816, 547.63, 2.2969],
    [273.15, 0.15696, 200.00, 1.0000, 554.34, 2.2972], [278.15, 0.18672, 211.50, 1.0415, 561.06, 2.2982],
    [283.15, 0.22061, 223.15, 1.0828, 567.78, 2.3000], [288.15, 0.25899, 234.94, 1.1239, 574.50, 2.3023],
    [293.15, 0.30222, 246.88, 1.1647, 581.21, 2.3051], [298.15, 0.35067, 258.98, 1.2053, 587.90, 2.3085],
    [303.15, 0.40472, 271.24, 1.2458, 594.57, 2.3123], [308.15, 0.46477, 283.67, 1.2861, 601.21, 2.3165],
    [313.15, 0.53121, 296.28, 1.3263, 607.80, 2.3211], [318.15, 0.60444, 309.07, 1.3664, 614.34, 2.3259],
    [323.15, 0.68490, 322.06, 1.4064, 620.82, 2.3309], [328.15, 0.77299, 335.25, 1.4464, 627.22, 2.3361],
    [333.15, 0.86916, 348.66, 1.4863, 633.53, 2.3414], [338.15, 0.97385, 362.29, 1.5263, 639.72, 2.3467],
    [343.15, 1.0875, 376.17, 1.5664, 645.77, 2.3520], [348.15, 1.2107, 390.31, 1.6065, 651.64, 2.3572],
    [353.15, 1.3438, 404.73, 1.6469, 657.31, 2.3621], [358.15, 1.4874, 419.46, 1.6874, 662.73, 2.3667],
    [363.15, 1.6420, 434.54, 1.7283, 667.86, 2.3708], [368.15, 1.8081, 450.00, 1.7696, 672.62, 2.3743],
    [373.15, 1.9865, 465.90, 1.8114, 676.94, 2.3769], [378.15, 2.1778, 482.33, 1.8539, 680.70, 2.3785],
    [383.15, 2.3826, 499.39, 1.8974, 683.74, 2.3785], [388.15, 2.6019, 517.26, 1.9423, 685.81, 2.3765],
    [393.15, 2.8366, 536.26, 1.9893, 686.46, 2.3714], [398.15, 3.0880, 557.01, 2.0400, 684.81, 2.3610],
    [403.15, 3.3578, 581.25, 2.0985, 678.44, 2.3396]
  ];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function row(T) {
    var k;
    for (k = 0; k < TAB.length; k++) if (Math.abs(TAB[k][0] - T) < 0.01) return TAB[k];
    return null;
  }
  function px(s) { return X0 + (X1 - X0) * s / SMAX; }
  function py(T) { return Y0 - (Y0 - Y1) * T / TMAX; }
  function pts(list) { return list.map(function (p) { return f(px(p[0])) + "," + f(py(p[1])); }).join(" "); }
  function states(tc, th) {
    var c = row(tc + 273.15), h = row(th + 273.15), s1 = c[5], h1 = c[4];
    var x2 = (s1 - h[3]) / (h[5] - h[3]), h2 = h[2] + x2 * (h[4] - h[2]);
    var x4 = (h[2] - c[2]) / (c[4] - c[2]), s4 = c[3] + x4 * (c[5] - c[3]);
    return { T1: c[0], T2: h[0], s1: s1, s3: h[3], s4: s4, h1: h1, h2: h2, h3: h[2], x2: x2, x4: x4 };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = states(v.tc, v.th), qc = s.h1 - s.h3, w = s.h2 - s.h1, k = qc / w, kc = s.T1 / (s.T2 - s.T1);
      return { qc: qc, w: w, k: k, carnot: kc, x4: s.x4, share: Math.round(100 * k / kc), say: "cycle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = states(v.tc, v.th), k, dome = [], vap = [];
      for (k = 0; k <= 2; k++) {
        out.push('<line class="grid" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + Y1 + '"/>');
        out.push('<line class="tick" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(tx("num", px(k), Y0 + 15, String(k)));
      }
      for (k = 0; k <= 400; k += 100) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(k)) + '" x2="' + X1 + '" y2="' + f(py(k)) + '"/>');
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + f(py(k)) + '" x2="' + X0 + '" y2="' + f(py(k)) + '"/>');
        out.push(tx("num", X0 - 7, py(k) + 3, String(k), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(tx("lab", X1 + 8, Y0 + 28, it("s") + " (kJ/(kg K))", "end"));
      out.push(tx("lab", X0 + 6, Y1 - 6, it("T") + " (K)", "start"));
      // the shaded heat q_c under 4 to 1, the saturation dome, and the cycle
      out.push('<polygon class="fill-soft" points="' + pts([[s.s4, 0], [s.s1, 0], [s.s1, s.T1], [s.s4, s.T1]]) + '"/>');
      // the two sides of the dome, left open at the last row (403.15 K): the critical point is not in TAB
      for (k = 0; k < TAB.length; k++) { dome.push([TAB[k][3], TAB[k][0]]); vap.push([TAB[k][5], TAB[k][0]]); }
      out.push('<polyline class="muted" points="' + pts(dome) + '"/>');
      out.push('<polyline class="muted" points="' + pts(vap) + '"/>');
      out.push('<polyline class="path" points="' + pts([[s.s4, s.T1], [s.s1, s.T1], [s.s1, s.T2], [s.s3, s.T2]]) + '"/>');
      out.push('<line class="alt" x1="' + f(px(s.s3)) + '" y1="' + f(py(s.T2)) + '" x2="' + f(px(s.s4)) + '" y2="' + f(py(s.T1)) + '"/>');
      out.push(tx("lab", px(s.s1) + 6, py(s.T1) + 14, "1", "start"));
      out.push(tx("lab", px(s.s1) + 6, py(s.T2) - 4, "2", "start"));
      out.push(tx("lab", px(s.s3) - 6, py(s.T2) - 4, "3", "end"));
      out.push(tx("lab", px(s.s4) - 6, py(s.T1) + 14, "4", "end"));
      out.push(tx("lab a", (px(s.s1) + px(s.s4)) / 2, py(s.T1 / 2) + 4, it("q") + '<tspan class="sub" dy="2">c</tspan>'));
      out.push(tx("lab", X0 + 10, 40, it("K") + '<tspan class="sub" dy="2">fr</tspan><tspan dy="-2"> = ' + t.num(m.k, 2) + "</tspan>", "start"));
      out.push(tx("lab", X0 + 10, 58, "Carnot " + t.num(m.carnot, 2), "start"));
      return out.join("");
    },
  };
})());
