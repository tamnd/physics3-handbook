/* T1, chapter 6, fig:eng-carnot-pv. The Carnot cycle of 0.09622 mol of air (gamma = 1.40) between T_h and T_c. A is
   at 1.0 L on the hot isotherm, B at V_B on it; the adiabats take B and A down to T_c, so V_C = V_B k and V_D = k
   with k = (T_h/T_c)^(1/(gamma - 1)). Q_h = n R T_h ln V_B, Q_c = n R T_c ln(V_C/V_D) = n R T_c ln V_B, and the
   efficiency is 1 - T_c/T_h (eq:eng-carnot). At the start values, 500 K, 300 K and 2.0 L, the cycle is that of the
   still picture figs/T1/t1-06-carnot-pv.py and ex:eng-carnot: 277.3 J in, 166.4 J out, 110.9 J of work and 0.400.
   The axes grow with the cycle, so the loop always fits. The isotherms run on, thin and grey. */
phbFigure("eng-carnot", (function () {
  var R = 8.314, G = 1.4, N = 400 * 1.0 / (R * 500), VA = 1.0;
  var W = 380, H = 232, GX0 = 46, GX1 = 362, YB = 200, YT = 26;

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
  // a round step for an axis, 1, 2 or 5 times a power of ten, about a fifth of x, and the top that it gives
  function nice(x) {
    var e = Math.pow(10, Math.floor(Math.log(x / 5) / Math.LN10)), m = x / 5 / e, step = (m <= 2 ? 2 : m <= 5 ? 5 : 10) * e;
    return [Math.ceil(x / step) * step, step];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lnb = Math.log(v.vb / VA), qh = N * R * v.th * lnb, qc = N * R * v.tc * lnb, eta = 1 - v.tc / v.th, say;
      if (eta < 0.25) say = "close";
      else if (eta <= 0.55) say = "middle";
      else say = "far";
      return { qh: qh, qc: qc, w: qh - qc, eta: eta, ratio: qc / qh, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var K = Math.pow(v.th / v.tc, 1 / (G - 1)), VC = v.vb * K, VD = VA * K, PA = N * R * v.th / VA;
      var xv = nice(1.1 * VC), yp = nice(1.1 * PA), VHI = xv[0], PHI = yp[0];
      function X(V) { return GX0 + (GX1 - GX0) * V / VHI; }
      function Y(p) { return YB - (YB - YT) * p / PHI; }
      function seg(fn, va, vb) {
        var pts = [], j, V;
        for (j = 0; j <= 60; j++) { V = va + (vb - va) * j / 60; pts.push(f(X(V)) + "," + f(Y(fn(V)))); }
        return pts;
      }
      function isoT(T) { return function (V) { return N * R * T / V; }; }
      function adb(v0, p0) { return function (V) { return p0 * Math.pow(v0 / V, G); }; }
      var PB = N * R * v.th / v.vb;
      var loop = seg(isoT(v.th), VA, v.vb).concat(seg(adb(v.vb, PB), v.vb, VC), seg(isoT(v.tc), VC, VD),
        seg(adb(VA, PA), VD, VA));
      out.push('<polygon class="fill-soft" points="' + loop.join(" ") + '"/>');
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= VHI + 1e-9; k += xv[1]) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, xv[1] < 1 ? 1 : 0)));
      }
      for (k = 0; k <= PHI + 1e-9; k += yp[1]) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, yp[1] < 1 ? 1 : 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"));
      out.push(tx("lab", GX1, YB + 28, it("V") + " (L)", "end"));
      out.push('<polyline class="muted" points="' + seg(isoT(v.th), Math.max(0.9 * VA, N * R * v.th / PHI), VHI).join(" ") + '"/>');
      out.push('<polyline class="muted" points="' + seg(isoT(v.tc), Math.max(0.9 * VD, N * R * v.tc / PHI), VHI).join(" ") + '"/>');
      out.push('<polygon class="path" points="' + loop.join(" ") + '"/>');
      out.push(circ("dot-a", X(VA), Y(PA), 3), circ("dot-a", X(v.vb), Y(PB), 3), circ("dot-a", X(VC), Y(N * R * v.tc / VC), 3),
        circ("dot-a", X(VD), Y(N * R * v.tc / VD), 3));
      out.push(tx("lab", X(VA) + 6, Y(PA) - 4, "A", "start"), tx("lab", X(v.vb) + 6, Y(PB) - 4, "B", "start"),
        tx("lab", X(VC) + 4, Y(N * R * v.tc / VC) - 6, "C", "start"), tx("lab", X(VD), Y(N * R * v.tc / VD) + 15, "D"));
      out.push(tx("lab", GX1, YT, t.num(v.th, 0) + " K → " + t.num(v.tc, 0) + " K", "end"));
      out.push(tx("lab a", GX1, YT + 16, it("η") + " = " + t.num(m.eta, 3), "end"));
      return out.join("");
    },
  };
})());
