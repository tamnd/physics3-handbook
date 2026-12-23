/* A1, chapter 10, fig:mwy-ngc3198. A dark halo for NGC 3198, as the still program figs/A1/a1-10-ngc3198.py. The data
   are the 43 points of NGC 3198 in SPARC (lelli2016, data/A1/rotation-galaxies): the radius R (kpc), the observed
   speed V_obs and its error, and the speeds V_gas and V_disk (km/s) that the gas (with helium) and the stellar disk
   give alone, V_disk for the mass-to-light ratio 1. With the ratio 0.5 of Lelli et al. the gas and the stars give
   V_bar^2 = V_gas |V_gas| + 0.5 V_disk^2. The reader adds a pseudo-isothermal halo, of density rho0 / (1 + (r/rc)^2),
   whose speed is v_h^2 = v_inf^2 [1 - (rc / r) atan(r / rc)]: v_inf is the speed it gives far out and rc the radius
   of its core. The total speed is sqrt(V_bar^2 + v_h^2). The model gives the mass of the halo inside the last point,
   R = 44.08 kpc, as v_h^2 R / G with G = 4.30091e-6 kpc (km/s)^2 per solar mass, its share of all the mass there
   (halo and gas and stars, 4.29e10 solar masses), the root mean square of total - V_obs over the 43 points, and the
   mean of total - V_obs over the 19 points beyond 10 kpc, which tells whether the halo is too light or too heavy.
   With no halo the total falls to 64.7 km/s at the last point, against 149 km/s; v_inf = 143 km/s and rc = 2.7 kpc
   fit the points best (the least sum of the squares of (total - V_obs) / err), with 19.0e10 solar masses of halo
   inside 44 kpc, 82 per cent of the mass. */
phbFigure("mwy-halo", (function () {
  var W = 640, H = 330;
  var X0 = 62, X1 = 610, YT = 36, YB = 282;            // the graph (px)
  var RMAX = 46, VMAX = 240;
  var G = 4.30091e-6, YD = 0.5;
  var R = [0.32, 0.64, 0.96, 1.28, 1.61, 1.93, 2.24, 2.57, 2.89, 3.21, 3.54, 3.85, 4.17, 4.50, 4.82, 5.15, 5.46, 5.78,
    6.10, 6.43, 6.74, 7.06, 8.04, 9.04, 10.04, 11.04, 12.05, 14.05, 16.07, 18.13, 20.05, 22.12, 24.03, 26.10, 28.16,
    30.08, 32.14, 34.06, 36.12, 38.19, 40.10, 42.17, 44.08];
  var VO = [24.40, 43.30, 45.50, 58.50, 68.80, 76.90, 82.00, 86.90, 97.60, 100.00, 107.00, 113.00, 117.00, 119.00,
    127.00, 132.00, 134.00, 137.00, 140.00, 142.00, 144.00, 146.00, 147.00, 148.00, 152.00, 155.00, 156.00, 157.00,
    153.00, 153.00, 154.00, 153.00, 150.00, 149.00, 148.00, 146.00, 147.00, 148.00, 148.00, 149.00, 150.00, 150.00,
    149.00];
  var EV = [35.90, 16.30, 16.10, 15.40, 7.61, 10.30, 8.09, 7.60, 3.03, 5.31, 7.51, 7.32, 5.21, 5.67, 5.39, 4.34, 2.36,
    0.89, 2.84, 0.88, 1.23, 1.57, 3.00, 3.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00,
    2.00, 2.00, 2.00, 2.00, 2.00, 3.00, 3.00];
  var VG = [0.00, 0.00, 0.00, 0.35, 0.15, -0.05, -0.47, -0.95, -1.43, -1.14, -0.39, 0.36, 1.52, 3.07, 4.63, 6.02, 7.16,
    8.31, 9.46, 10.61, 11.77, 12.87, 16.39, 20.03, 23.68, 27.08, 30.11, 34.48, 36.43, 37.76, 39.83, 40.92, 41.77,
    43.71, 45.41, 45.29, 44.56, 44.81, 45.90, 46.75, 47.48, 48.93, 47.84];
  var VD = [63.28, 73.66, 78.98, 82.70, 84.22, 83.17, 87.04, 88.91, 88.98, 93.81, 101.22, 108.53, 115.51, 120.51,
    125.42, 129.40, 133.15, 136.45, 139.41, 141.85, 142.32, 140.94, 135.68, 130.79, 128.10, 126.67, 124.98, 118.12,
    108.22, 101.10, 96.40, 91.56, 87.03, 82.67, 79.06, 76.07, 73.27, 70.91, 68.62, 66.59, 64.84, 63.10, 61.63];
  var N = R.length, RL = R[N - 1];
  var B2 = R.map(function (r, i) { return VG[i] * Math.abs(VG[i]) + YD * VD[i] * VD[i]; });

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function pathd(c, pts) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + f(p[0]) + " " + f(p[1]); }).join("");
    return '<path class="' + c + '" d="' + d + '"/>';
  }
  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function X(r) { return X0 + r / RMAX * (X1 - X0); }
  function Y(v) { return YB - Math.max(0, Math.min(VMAX, v)) / VMAX * (YB - YT); }

  // the square of the speed of the halo at r (kpc), for v_inf (km/s) and the core radius rc (kpc)
  function halo2(r, vinf, rc) { return vinf * vinf * (1 - rc / r * Math.atan(r / rc)); }
  function bar2(r) {                                    // V_bar^2 between the points, by straight lines
    if (r <= R[0]) return B2[0] * r / R[0];
    for (var i = 1; i < N; i++) {
      if (r <= R[i]) return B2[i - 1] + (B2[i] - B2[i - 1]) * (r - R[i - 1]) / (R[i] - R[i - 1]);
    }
    return B2[N - 1];
  }

  function share(mh, mb) { return (100 * mh / (mh + mb)).toFixed(0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tot = [], sq = 0, out = 0, nout = 0;
      for (var i = 0; i < N; i++) {
        var t = Math.sqrt(Math.max(0, B2[i] + halo2(R[i], v.v, v.rc)));
        tot.push(t);
        sq += (t - VO[i]) * (t - VO[i]);
        if (R[i] >= 10) { out += t - VO[i]; nout++; }
      }
      var mh = halo2(RL, v.v, v.rc) * RL / G / 1e10, mb = B2[N - 1] * RL / G / 1e10;
      var res = out / nout;
      return {
        tot: tot, mh: mh, mb: mb, share: 100 * mh / (mh + mb), rms: Math.sqrt(sq / N), res: res,
        gap: String(Math.round(Math.abs(res))),
        vb_en: Math.sqrt(B2[N - 1]).toFixed(1), vb_vi: mark(Math.sqrt(B2[N - 1]).toFixed(1), true),
        mh_en: mh.toFixed(1), mh_vi: mark(mh.toFixed(1), true), share_en: share(mh, mb),
        say: v.v === 0 ? "none" : res < -5 ? "low" : res > 5 ? "high" : "fit",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 0; k <= 40; k += 10) out.push(ln("grid", X(k), YB, X(k), YT));
      for (k = 50; k <= 200; k += 50) out.push(ln("grid", X0, Y(k), X1, Y(k)));
      out.push(ln("axis", X0, YB, X1 + 10, YB), ln("axis", X0, YB, X0, YT - 4));
      for (k = 0; k <= 40; k += 10) out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 16, String(k)));
      for (k = 0; k <= 200; k += 50) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 7, Y(k) + 3, String(k), "end"));
      }
      out.push(tx("num", (X0 + X1) / 2 - 18, YB + 34, it("R") + " (kpc)", "start"));
      out.push(tx("num", X0 - 6, YT - 16, it("V") + " (km/s)", "start"));
      var pb = [], ph = [], pt = [];
      for (k = 0; k <= 200; k++) {
        var r = Math.max(0.05, k / 200 * RL), b2 = bar2(r), h2 = halo2(r, v.v, v.rc);
        pb.push([X(r), Y(Math.sqrt(Math.max(0, b2)))]);
        ph.push([X(r), Y(Math.sqrt(Math.max(0, h2)))]);
        pt.push([X(r), Y(Math.sqrt(Math.max(0, b2 + h2)))]);
      }
      out.push(pathd("line", pb));
      if (v.v > 0) out.push(pathd("alt", ph));
      out.push(pathd("path", pt));
      for (k = 0; k < N; k++) {
        out.push(ln("tick", X(R[k]), Y(VO[k] - EV[k]), X(R[k]), Y(VO[k] + EV[k])));
        out.push('<circle class="dot" cx="' + f(X(R[k])) + '" cy="' + f(Y(VO[k])) + '" r="2.6"/>');
      }
      // the key, in a row above the graph
      var KY = 16, keys = [["dot", vi ? "quan sát" : "observed"], ["line", vi ? "khí + sao" : "gas + stars"],
        ["alt", vi ? "quầng" : "halo"], ["path", vi ? "tổng" : "total"]];
      keys.forEach(function (q, j) {
        var kx = 235 + 100 * j;
        if (q[0] === "dot") out.push('<circle class="dot" cx="' + f(kx + 10) + '" cy="' + f(KY - 4) + '" r="2.6"/>');
        else out.push(ln(q[0], kx, KY - 4, kx + 20, KY - 4));
        out.push(tx(q[0] === "path" ? "lab a" : "lab", kx + 26, KY, q[1], "start"));
      });
      out.push(tx("num", X0 - 40, YB + 34, it("v") + sub("∞") + " = " + String(v.v) + " km/s, " + it("r") + sub("c") +
        " = " + mark(v.rc.toFixed(1), vi) + " kpc", "start"));
      return out.join("");
    },
  };
})());
