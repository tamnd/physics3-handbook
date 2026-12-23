/* T1, chapter 6, fig:eng-otto-pv. The Otto cycle of 0.0200 mol of air on the p-V diagram (der:eng-otto). State 1 is
   at 0.50 L, 100 kPa and 300 K; the compression ratio r sets V_2 = V_1/r, and the burning takes the gas to 2500 K
   at state 3. C_V = R/(gamma - 1). The efficiency is 1 - r^(1 - gamma) (eq:eng-otto) and the work is
   Q_h - Q_c. At the start values, r = 10 and gamma = 1.40, the cycle is that of the still picture
   figs/T1/t1-06-otto-pv.py: T_2 = 753.6 K, Q_h = 727.7 J, W_out = 438.0 J and eta = 0.602. */
phbFigure("eng-otto", (function () {
  var R = 8.314, V1 = 0.5, P1 = 100, T1 = 300, T3 = 2500, N = P1 * V1 / (R * T1);
  var W = 380, H = 232, GX0 = 46, GX1 = 362, YB = 200, YT = 26, VHI = 0.6, PHI = 18;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(V) { return GX0 + (GX1 - GX0) * V / VHI; }
  function Y(p) { return YB - (YB - YT) * p / PHI; }          // p in MPa
  // the points of the adiabat p V^gamma = p0 V0^gamma from va to vb, in the drawing
  function adiabat(p0, v0, g, va, vb) {
    var pts = [], k, V;
    for (k = 0; k <= 80; k++) {
      V = va + (vb - va) * k / 80;
      pts.push([X(V), Y(p0 * Math.pow(v0 / V, g))]);
    }
    return pts;
  }
  function str(pts) { return pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" "); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cv = R / (v.gamma - 1), k = Math.pow(v.r, v.gamma - 1), t2 = T1 * k, t4 = T3 / k;
      var qh = N * cv * (T3 - t2), qc = N * cv * (t4 - T1), say;
      if (v.r < 8) say = "low";
      else if (v.r <= 12) say = "petrol";
      else say = "knock";
      return { eta: 1 - 1 / k, w: qh - qc, qh: qh, t2: t2, p3: P1 * v.r * T3 / T1 / 1000, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var V2 = V1 / v.r, p2 = P1 * Math.pow(v.r, v.gamma) / 1000, p4 = p2 * T3 / m.t2 / Math.pow(v.r, v.gamma);
      var low = adiabat(P1 / 1000, V1, v.gamma, V1, V2), high = adiabat(m.p3, V2, v.gamma, V2, V1);
      out.push('<polygon class="fill-soft" points="' + str(low.concat(high)) + '"/>');
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", X(0.1 * k), YB, X(0.1 * k), YB + 4), tx("num", X(0.1 * k), YB + 15, t.num(0.1 * k, 1)));
      }
      for (k = 0; k <= PHI; k += 3) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (MPa)", "start"));
      out.push(tx("lab", GX1, YB + 28, it("V") + " (L)", "end"));
      out.push('<polyline class="path" points="' + str(low) + '"/>', '<polyline class="path" points="' + str(high) + '"/>');
      out.push(ln("path", X(V2), Y(p2), X(V2), Y(m.p3)), ln("path", X(V1), Y(p4), X(V1), Y(P1 / 1000)));
      out.push(circ("dot-a", X(V1), Y(P1 / 1000), 3), circ("dot-a", X(V2), Y(p2), 3), circ("dot-a", X(V2), Y(m.p3), 3),
        circ("dot-a", X(V1), Y(p4), 3));
      out.push(tx("lab", X(V1) + 8, Y(P1 / 1000) + 4, "1", "start"), tx("lab", X(V2) + 6, Y(p2) - 6, "2", "start"),
        tx("lab", X(V2) + 6, Y(m.p3) + 4, "3", "start"), tx("lab", X(V1) - 6, Y(p4) - 8, "4", "end"));
      out.push(tx("lab", GX1, YT, it("r") + " = " + t.num(v.r, 1) + ",  " + it("γ") + " = " + t.num(v.gamma, 2), "end"));
      out.push(tx("lab a", GX1, YT + 16, it("η") + " = " + t.num(m.eta, 3), "end"));
      return out.join("");
    },
  };
})());
