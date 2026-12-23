/* F2, chapter 9, fig:lsq-weighted. The five lengths of the spring (simulated, seed 9010 of figs/F2/_f2_09.py) with
   their standard uncertainties: 1.5 mm for points 1, 2, 3 and 5, and u_4 = 1.5 mm x 2^k for the fourth, from 0.49 mm
   (k = -1.6) to 20.2 mm (k = 3.75). Computed from a formula. The weighted fit uses w_i = 1/u_i^2 (eq:lsq-chi2), the
   weighted centroid (eq:lsq-centroid-w) and the slope of eq:lsq-b-w; u(B) = 1/sqrt(S_xx) with the weighted S_xx. The
   share of point 4 is w_4/W. As in the still picture the vertical axis is L - L_r in mm, from -9 to 9, with the
   reference line L_r = AR + BR m (AR = 0.250 m and BR = 0.490 m/kg, round(SP_A, 2) and round(SP_B_ENDS, 2)), given in
   a note; straight lines stay straight and vertical distances keep their lengths. The points carry bars of +-u_i, cut
   with open ends at the edge of the panel; the dashed line is the fit with equal weights (0.487 m/kg), the solid line
   the weighted fit, and a double arrow beside point 4 marks its residual d_4 from the solid line. A legend gives both
   slopes. At the start, k = 2 and u_4 = 6.0 mm, the figure is the still picture figs/F2/f2-09-weighted.py: the points
   at 1.0, 1.0, 0.0, -2.0 and 1.0 mm, the solid line from 0.8 to 0.6 mm and the dashed from 0.8 to -0.4 mm between
   m = 0.1 and 0.5 kg, B = 0.4895 m/kg, a share of 1.5 % for point 4, and d_4 = -2.6 mm. */
phbFigure("lsq-weights", (function () {
  var W = 400, H = 280, XL = 56, XR = 386, MLO = 0, MHI = 0.6;
  var YT = 30, YB = 226, DLO = -9, DHI = 9;                // the panel: L - L_r in mm
  var MS = [0.1, 0.2, 0.3, 0.4, 0.5], LS = [0.3, 0.349, 0.397, 0.444, 0.496], U0 = 0.0015;
  function f(x) { return Number(x).toFixed(2); }
  function X(m) { return XL + (m - MLO) / (MHI - MLO) * (XR - XL); }
  function Y(d) { return YB - (Math.max(DLO, Math.min(DHI, d)) - DLO) / (DHI - DLO) * (YB - YT); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the weighted least-squares line of the five points with the uncertainties u
  function fit(u) {
    var w = [], sw = 0, swx = 0, swy = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < MS.length; i++) { w.push(1 / (u[i] * u[i])); sw += w[i]; swx += w[i] * MS[i]; swy += w[i] * LS[i]; }
    var xm = swx / sw, ym = swy / sw;
    for (i = 0; i < MS.length; i++) {
      sxx += w[i] * (MS[i] - xm) * (MS[i] - xm);
      sxy += w[i] * (MS[i] - xm) * (LS[i] - ym);
    }
    var b = sxy / sxx;
    return { A: ym - b * xm, B: b, uB: Math.sqrt(1 / sxx), w: w, W: sw };
  }
  var EQ = fit([U0, U0, U0, U0, U0]);
  // the reference line of the still pictures: the rounded intercept and the rounded slope through the two end points
  var AR = Math.round(100 * EQ.A) / 100, BR = Math.round(100 * (LS[4] - LS[0]) / (MS[4] - MS[0])) / 100;
  function dev(m, l) { return 1e3 * (l - AR - BR * m); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u4 = U0 * Math.pow(2, v.k), p = fit([U0, U0, U0, u4, U0]);
      return { u4mm: 1e3 * u4, A: p.A, B: p.B, uB: p.uB, share: 100 * p.w[3] / p.W, r4: 1e3 * (LS[3] - p.A - p.B * MS[3]),
        Beq: EQ.B, Aeq: EQ.A, say: v.k < -1e-9 ? "more" : v.k > 1e-9 ? "less" : "equal" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, k, u = [1.5, 1.5, 1.5, m.u4mm, 1.5];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 15, vi ? "Năm chiều dài của lò xo (mô phỏng), điểm 4 có " + it("u") + sub("4") + " riêng"
        : "Five lengths of a spring (simulated), point 4 with its own " + it("u") + sub("4"), "start"));
      // the axes
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", X(0.1 * k), YB, X(0.1 * k), YB + 4));
        if (k % 2 === 0 && k < 6) out.push(tx("num", X(0.1 * k), YB + 15, t.num(0.1 * k, 1)));
      }
      for (k = -8; k <= 8; k += 2) {
        out.push(ln("tick", XL - 4, Y(k), XL, Y(k)));
        if (k % 4 === 0) out.push(tx("num", XL - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("num", XR - 36, YB + 15, it("m") + " (kg)", "start"),
        tx("num", XL + 6, YT + 4, it("L") + " − " + it("L") + sub("r") + " (mm)", "start"));
      // the legend and the reference line
      [["alt", vi ? "trọng số đều" : "equal weights", m.Beq, 3], ["path", vi ? "có trọng số" : "weighted", m.B, 4]]
        .forEach(function (e, j) {
          var y = Y(7.3 - 1.4 * j);
          out.push(ln(e[0], X(0.02), y, X(0.08), y),
            tx("num", X(0.09), y + 3.5, e[1] + ", " + it("B") + " = " + t.num(e[2], e[3]) + " m/kg", "start"));
        });
      out.push(tx("num", X(0.02), Y(4.5) + 3.5, it("L") + sub("r") + " = " + t.num(AR, 3) + " m + (" + t.num(BR, 3) +
        " m/kg) " + it("m"), "start"));
      // the two lines, in L - L_r
      out.push(ln("alt", X(0.05), Y(dev(0.05, m.Aeq + m.Beq * 0.05)), X(0.55), Y(dev(0.55, m.Aeq + m.Beq * 0.55))));
      out.push(ln("path", X(0.05), Y(dev(0.05, m.A + m.B * 0.05)), X(0.55), Y(dev(0.55, m.A + m.B * 0.55))));
      // the points with bars of +-u, open where the panel cuts them
      for (i = 0; i < MS.length; i++) {
        var d = dev(MS[i], LS[i]), lo = d - u[i], hi = d + u[i], x = X(MS[i]);
        out.push(ln("line", x, Y(lo), x, Y(hi)));
        if (lo > DLO) out.push(ln("line", x - 4, Y(lo), x + 4, Y(lo)));
        if (hi < DHI) out.push(ln("line", x - 4, Y(hi), x + 4, Y(hi)));
        out.push('<circle class="' + (i === 3 ? "dot-a" : "dot") + '" cx="' + f(x) + '" cy="' + f(Y(d)) + '" r="3"/>');
      }
      // the residual of point 4 from the solid line: a double arrow beside the point
      var x4 = X(MS[3] + 0.035), p4 = Y(dev(MS[3], LS[3])), q4 = Y(dev(MS[3], LS[3]) - m.r4), s4 = q4 > p4 ? 1 : -1;
      out.push(ln("path", x4, p4, x4, q4));
      if (Math.abs(q4 - p4) > 8) {
        out.push(ln("path", x4 - 3, p4 + 4 * s4, x4, p4), ln("path", x4 + 3, p4 + 4 * s4, x4, p4),
          ln("path", x4 - 3, q4 - 4 * s4, x4, q4), ln("path", x4 + 3, q4 - 4 * s4, x4, q4));
      }
      // the label below the point and below the end of the solid line, which it would cross when point 4 rules
      var y4 = Math.min(dev(MS[3], LS[3]), dev(0.55, m.A + m.B * 0.55)) - 1.2;
      out.push(tx("lab a", x4 + 5, Y(y4) + 4, it("d") + sub("4") + " = " + t.num(m.r4, 1) + " mm",
        "start"));
      // the results in words
      out.push(tx("lab a", 8, 258, it("u") + sub("4") + " = " + t.num(m.u4mm, 1) + " mm, " +
        (vi ? "phần trọng số " : "share of the weight ") + t.num(m.share, 1) + " %, " + it("B") + " = " + t.num(m.B, 4) +
        " m/kg", "start"));
      out.push(tx("num", 8, 274, vi ? it("d") + sub("4") + ": phần dư của điểm 4 so với đường liền"
        : it("d") + sub("4") + ": the residual of point 4 from the solid line", "start"));
      return out.join("");
    },
  };
})());
