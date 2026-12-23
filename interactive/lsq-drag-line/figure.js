/* F2, chapter 9, fig:lsq-residuals. The five lengths L of a spring against the hanging mass m (simulated, seed 9010 of
   figs/F2/_f2_09.py, read to 1 mm) and a trial line L = A + B m that the reader moves. Computed from a formula. As in
   the still pictures the vertical axis is L - L_r in mm, with the reference line L_r = AR + BR m (AR = 0.250 m and
   BR = 0.490 m/kg, round(SP_A, 2) and round(SP_B_ENDS, 2)), so that millimetres show on a plot of 0.2 m; straight lines
   stay straight and vertical distances keep their lengths. The line turns about the mass m = 0.300 kg of the centroid:
   one slider sets its height L there (in m), the other its slope B, and A = height - 0.300 B. The residuals
   d_i = L_i - A - B m_i (eq:lsq-residual) are the vertical segments, with their values in mm, and S = sum d_i^2
   (eq:lsq-sum). The switch puts the least-squares line of eq:lsq-ab in place of the sliders. A line that leaves the
   panel is cut at its edge. The start, height 0.3972 m and B = 0.487 m/kg, is the least-squares line itself and the
   still picture figs/F2/f2-09-residuals.py: the points at 1.0, 1.0, 0.0, -2.0 and 1.0 mm, the line from 0.8 mm at
   m = 0.1 kg to -0.4 mm at m = 0.5 kg, A = 0.2511 m, residuals +0.2, +0.5, -0.2, -1.9 and +1.4 mm, S = 5.9e-6 m^2. */
phbFigure("lsq-drag-line", (function () {
  var W = 400, H = 300, XL = 56, XR = 386, MLO = 0, MHI = 0.6;
  var YT = 40, YB = 216, DLO = -6, DHI = 6;                // the panel: L - L_r in mm
  var MS = [0.1, 0.2, 0.3, 0.4, 0.5], LS = [0.3, 0.349, 0.397, 0.444, 0.496];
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
  // the least-squares line of the five points (eq:lsq-ab), once
  var FIT = (function () {
    var n = MS.length, sx = 0, sy = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < n; i++) { sx += MS[i]; sy += LS[i]; sxx += MS[i] * MS[i]; sxy += MS[i] * LS[i]; }
    var den = n * sxx - sx * sx, b = (n * sxy - sx * sy) / den, a = (sxx * sy - sx * sxy) / den, s = 0;
    for (i = 0; i < n; i++) s += (LS[i] - a - b * MS[i]) * (LS[i] - a - b * MS[i]);
    return { A: a, B: b, xm: sx / n, ym: sy / n, S: s };
  })();
  // the reference line of the still pictures: the rounded intercept and the rounded slope through the two end points
  var AR = Math.round(100 * FIT.A) / 100, BR = Math.round(100 * (LS[4] - LS[0]) / (MS[4] - MS[0])) / 100;
  function dev(m, l) { return 1e3 * (l - AR - BR * m); }
  // the part of the line ga + gb m (in mm) inside the panel, or null
  function clip(ga, gb) {
    var lo = MLO, hi = MHI;
    if (gb !== 0) {
      var p = (DLO - ga) / gb, q = (DHI - ga) / gb;
      lo = Math.max(lo, Math.min(p, q));
      hi = Math.min(hi, Math.max(p, q));
    } else if (ga < DLO || ga > DHI) return null;
    return lo < hi ? [lo, hi] : null;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var snap = v.ls >= 0.5, b = snap ? FIT.B : v.b, c = snap ? FIT.ym : v.yc, a = c - FIT.xm * b, s = 0, d = [], i;
      for (i = 0; i < MS.length; i++) { d.push(LS[i] - a - b * MS[i]); s += d[i] * d[i]; }
      return { A: a, B: b, yc: c, S6: 1e6 * s, ratio: s / FIT.S, Smin6: 1e6 * FIT.S, d1: 1e3 * d[0], d2: 1e3 * d[1],
        d3: 1e3 * d[2], d4: 1e3 * d[3], d5: 1e3 * d[4], say: s <= FIT.S * (1 + 1e-9) ? "least" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, k;
      var d = [m.d1, m.d2, m.d3, m.d4, m.d5], ga = 1e3 * (m.A - AR), gb = 1e3 * (m.B - BR);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 15, vi ? "Năm chiều dài của lò xo (mô phỏng) và một đường thử"
        : "Five lengths of a spring (simulated) and a trial line", "start"));
      out.push(tx("num", 8, 30, it("L") + sub("r") + " = " + t.num(AR, 3) + " m + (" + t.num(BR, 3) + " m/kg) " + it("m"),
        "start"));
      // the axes
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", X(0.1 * k), YB, X(0.1 * k), YB + 4));
        if (k % 2 === 0) out.push(tx("num", X(0.1 * k), YB + 15, t.num(0.1 * k, 1)));
      }
      for (k = DLO; k <= DHI; k += 2) {
        out.push(ln("tick", XL - 4, Y(k), XL, Y(k)), tx("num", XL - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("num", XR - 36, YB + 28, it("m") + " (kg)", "start"),
        tx("num", XL + 6, YT + 4, it("L") + " − " + it("L") + sub("r") + " (mm)", "start"));
      // the residuals: from each point to the trial line, cut at the edge of the panel
      for (i = 0; i < MS.length; i++) out.push(ln("ref", X(MS[i]), Y(dev(MS[i], LS[i])), X(MS[i]), Y(ga + gb * MS[i])));
      var seg = clip(ga, gb);
      if (seg) out.push(ln("path", X(seg[0]), Y(ga + gb * seg[0]), X(seg[1]), Y(ga + gb * seg[1])));
      for (i = 0; i < MS.length; i++) {
        var px = X(MS[i]), py = Y(dev(MS[i], LS[i]));
        out.push('<circle class="dot" cx="' + f(px) + '" cy="' + f(py) + '" r="3"/>');
        out.push(tx("num", px + 6, d[i] >= 0 ? py - 5 : py + 12, t.num(d[i], 1), "start"));
      }
      var cx = X(FIT.xm), cy = Y(dev(FIT.xm, FIT.ym));
      out.push('<circle class="soft" cx="' + f(cx) + '" cy="' + f(Y(dev(FIT.xm, m.yc))) + '" r="4"/>');
      out.push(ln("line", cx - 5, cy - 5, cx + 5, cy + 5), ln("line", cx - 5, cy + 5, cx + 5, cy - 5));
      // the sum of squares
      out.push(tx("lab a", 8, 262, it("S") + " = " + t.num(m.S6, 1) + " × 10⁻⁶ m², " + it("A") + " = " + t.num(m.A, 4) +
        " m, " + it("B") + " = " + t.num(m.B, 4) + " m/kg", "start"));
      out.push(tx("num", 8, 278, (vi ? "bình phương tối thiểu: " : "least squares: ") + it("S") + sub("min") + " = " +
        t.num(m.Smin6, 1) + " × 10⁻⁶ m²; " + (vi ? "dấu ×: trọng tâm của các điểm" : "cross: the centroid of the points"),
        "start"));
      out.push(tx("num", 8, 294, vi ? "Số bên cạnh mỗi điểm: phần dư " + it("d") + sub("i") + " theo mm"
        : "The number beside each point: its residual " + it("d") + sub("i") + " in mm", "start"));
      return out.join("");
    },
  };
})());
