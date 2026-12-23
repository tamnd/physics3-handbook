/* F2, chapter 9, fig:lsq-band. The band of the weighted pendulum line: the six values of T^2 against the length L
   (simulated, seed 9007 of figs/F2/_f2_09.py) with their u(T^2) alone, fitted with w_i = 1/u_i^2 (eq:lsq-b-w,
   eq:lsq-u-b, eq:lsq-u-a, eq:lsq-u-ab); this is the fit P of the module. Computed from a formula. The slider sets x_0
   from 0 to 2 m; y_0 = A + B x_0 and u^2(y_0) = u^2(A) + x_0^2 u^2(B) + 2 x_0 u(A, B) (eq:lsq-band), and the dashed
   curve leaves out the covariance term. (a) The points and the line with the band +-u(y_0) drawn fifty times wider.
   (b) u(y_0) against L, with its least value 1/sqrt(W) = 0.0029 s^2 at the weighted centroid, 0.737 m. At the start,
   x_0 = 2 m, the figure is the still picture figs/F2/f2-09-band.py: y_0 = 8.37161 s^2 with u = 0.00956 s^2, and
   0.01565 s^2 without the covariance. */
phbFigure("lsq-band", (function () {
  var W = 400, H = 324, XL = 56, XR = 386, LMAX = 2, K = 50;      // the band is drawn K times wider
  var YT = 28, YB = 136, TMAX = 9;                         // (a): T^2 in s^2
  var UT = 178, UB = 270, UMAX = 0.018;                    // (b): u in s^2
  var PL = [0.3, 0.54, 0.78, 1.02, 1.26, 1.5];
  var PT2 = [1.5301690000000003, 2.5063639225000003, 3.4659268900000004, 4.428288922500001, 5.3967936100000005,
    6.35695369];
  var PU = [0.005117621563105046, 0.00738385604869262, 0.006404270786985188, 0.007665424492147484,
    0.010306321357087509, 0.008976603292359461];
  function f(x) { return Number(x).toFixed(2); }
  function X(l) { return XL + l / LMAX * (XR - XL); }
  function Y(y) { return YB - Math.max(0, Math.min(TMAX, y)) / TMAX * (YB - YT); }
  function V(u) { return UB - Math.max(0, Math.min(UMAX, u)) / UMAX * (UB - UT); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the weighted fit P: A, B, u(A), u(B), u(A, B), the weighted centroid and W
  var P = (function () {
    var w = [], sw = 0, swx = 0, swy = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < PL.length; i++) { w.push(1 / (PU[i] * PU[i])); sw += w[i]; swx += w[i] * PL[i]; swy += w[i] * PT2[i]; }
    var xm = swx / sw, ym = swy / sw;
    for (i = 0; i < PL.length; i++) {
      sxx += w[i] * (PL[i] - xm) * (PL[i] - xm);
      sxy += w[i] * (PL[i] - xm) * (PT2[i] - ym);
    }
    var b = sxy / sxx;
    return { A: ym - b * xm, B: b, uB: Math.sqrt(1 / sxx), uA: Math.sqrt(1 / sw + xm * xm / sxx), cAB: -xm / sxx, xm: xm,
      W: sw };
  })();
  function u(x, cov) { return Math.sqrt(P.uA * P.uA + x * x * P.uB * P.uB + (cov ? 2 * x * P.cAB : 0)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var uy = u(v.x0, true), unc = u(v.x0, false);
      return { y0: P.A + P.B * v.x0, uy: uy, unc: unc, ratio: unc / uy, um: 1 / Math.sqrt(P.W), xm: P.xm, A: P.A, B: P.B,
        say: v.x0 > PL[PL.length - 1] + 1e-9 || v.x0 < PL[0] - 1e-9 ? "outside" : "inside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, k, x, pts = [], top = [], bot = [], uc = [], un = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "(a) Con lắc (mô phỏng): " + it("T") + "² theo " + it("L")
        : "(a) The pendulum (simulated): " + it("T") + "² against " + it("L"), "start"));
      for (k = 0; k <= 50; k++) {
        x = LMAX * k / 50;
        var y = P.A + P.B * x, w = K * u(x, true);
        top.push(f(X(x)) + "," + f(Y(y + w)));
        bot.unshift(f(X(x)) + "," + f(Y(y - w)));
        uc.push(f(X(x)) + "," + f(V(u(x, true))));
        un.push(f(X(x)) + "," + f(V(u(x, false))));
      }
      // (a): the band, the line, the points and the marker at x_0
      out.push('<polygon class="fill-soft" points="' + top.concat(bot).join(" ") + '"/>');
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (k = 0; k <= 4; k++) out.push(ln("tick", X(0.5 * k), YB, X(0.5 * k), YB + 4), tx("num", X(0.5 * k), YB + 15,
        t.num(0.5 * k, 1)));
      for (k = 0; k <= 8; k += 2) out.push(ln("tick", XL - 4, Y(k), XL, Y(k)), tx("num", XL - 6, Y(k) + 3.5, t.num(k, 0),
        "end"));
      out.push(tx("num", XL + 6, YT + 4, it("T") + "² (s²)", "start"));
      out.push(ln("path", X(0), Y(P.A), X(LMAX), Y(P.A + P.B * LMAX)));
      for (i = 0; i < PL.length; i++) pts.push('<circle class="dot" cx="' + f(X(PL[i])) + '" cy="' + f(Y(PT2[i])) + '" r="3"/>');
      out.push(pts.join(""));
      out.push(tx("lab a", X(1.6) + 6, Y(P.A + P.B * 1.6) + 18, (vi ? "dải" : "band") + " × " + K, "start"));
      out.push(ln("ref", X(v.x0), YT, X(v.x0), YB), ln("line", X(v.x0), Y(m.y0 - K * m.uy), X(v.x0), Y(m.y0 + K * m.uy)),
        '<circle class="dot-a" cx="' + f(X(v.x0)) + '" cy="' + f(Y(m.y0)) + '" r="3.5"/>');
      // (b): u(y_0) with and without the covariance, the least value at the centroid and the marker
      out.push(tx("lab", 8, UT - 14, vi ? "(b) " + it("u") + "(" + it("y") + sub("0") + ") theo " + it("L") +
        "; nét đứt: không có hiệp phương sai" : "(b) " + it("u") + "(" + it("y") + sub("0") + ") against " + it("L") +
        "; dashed: without the covariance", "start"));
      out.push(ln("axis", XL, UB, XR, UB), ln("axis", XL, UT, XL, UB));
      for (k = 0; k <= 4; k++) out.push(ln("tick", X(0.5 * k), UB, X(0.5 * k), UB + 4), tx("num", X(0.5 * k), UB + 15,
        t.num(0.5 * k, 1)));
      for (k = 0; k <= 3; k++) out.push(ln("tick", XL - 4, V(0.005 * k), XL, V(0.005 * k)), tx("num", XL - 6,
        V(0.005 * k) + 3.5, t.num(0.005 * k, 3), "end"));
      out.push(tx("num", XR - 30, UB + 28, it("L") + " (m)", "start"), tx("num", XL - 6, UT - 2, "s²", "end"));
      out.push('<polyline class="alt" points="' + un.join(" ") + '"/>', '<polyline class="path" points="' + uc.join(" ") +
        '"/>');
      out.push(ln("tick", X(m.xm), V(m.um) + 4, X(m.xm), V(m.um) + 12), tx("num", X(m.xm) - 5, V(m.um) + 22,
        it("x̄") + sub("w"), "start"));
      out.push(ln("ref", X(v.x0), UT, X(v.x0), UB), '<circle class="dot" cx="' + f(X(v.x0)) + '" cy="' + f(V(m.unc)) +
        '" r="3"/>', '<circle class="dot-a" cx="' + f(X(v.x0)) + '" cy="' + f(V(m.uy)) + '" r="3.5"/>');
      // the results in words
      out.push(tx("lab a", 8, UB + 30, it("x") + sub("0") + " = " + t.num(v.x0, 2) + " m: " + it("y") + sub("0") + " = " +
        t.num(m.y0, 5) + " s², " + it("u") + "(" + it("y") + sub("0") + ") = " + t.num(m.uy, 5) + " s²", "start"));
      out.push(tx("num", 8, UB + 46, (vi ? "không có hiệp phương sai: " : "without the covariance: ") + t.num(m.unc, 5) +
        " s²; " + (vi ? "nhỏ nhất " : "least ") + t.num(m.um, 4) + " s² " + (vi ? "tại " : "at ") + t.num(m.xm, 3) + " m",
        "start"));
      return out.join("");
    },
  };
})());
