/* Q1, chapter 11, fig:dbw-two-slit. Simulated electrons, not measured ones, arrive one at a time on a screen behind two
   slits. The model is that of the still picture figs/Q1/q1-11-two-slit.py, in units of the drawing: each slit alone
   gives the hump |psi_j|^2 = exp(-(x -+ 0.5)^2), and the two waves differ in phase by 2 pi x/0.35. With both slits open
   the density is |psi_1|^2 + |psi_2|^2 + 2 |psi_1| |psi_2| cos(2 pi x/0.35) (eq:dbw-two-slit); with a detector that
   records the slit of each electron it is |psi_1|^2 + |psi_2|^2. You set the number N of electrons, 10 to
   5000, and switches the detector on or off. For each setting of the detector one seeded generator (mulberry32, seed
   20261228 + det) draws the places by rejection: x uniform on (-3, 3) and a height uniform under the bound 3.2, which
   lies above both densities (their peaks are 3.12 and 1.56); the vertical place of a dot on the screen is uniform and
   carries no physics. The first N places are the same on every page. The dots are drawn on the screen, and below it
   their counts in bins of 0.0875, a quarter of the fringe spacing, with the expected counts as a curve. The readout
   is the fraction of the dots in the dark bands, where cos(2 pi x/0.35) < 0: in theory 0.252 with fringes and 0.500
   with the detector. */
phbFigure("electron-buildup", (function () {
  var S = 0.35, XM = 3, BOUND = 3.2, NMAX = 5000, BW = S / 4, NB = Math.round(2 * XM / BW);
  var W = 420, H = 260, X0 = 20, X1 = 400, YT = 14, YS = 134, YB = 236, HB = 80;
  var CACHE = [null, null];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function X(x) { return X0 + (x + XM) / (2 * XM) * (X1 - X0); }
  function hump(x, c) { return Math.exp(-(x - c) * (x - c)); }
  function dens(x, det) {
    var a = hump(x, 0.5), b = hump(x, -0.5);
    return det ? a + b : a + b + 2 * Math.sqrt(a * b) * Math.cos(2 * Math.PI * x / S);
  }
  // the places of the first NMAX electrons, drawn once for each setting of the detector
  function places(det) {
    if (CACHE[det]) return CACHE[det];
    var s = (20261228 + det) >>> 0, xs = new Float64Array(NMAX), ys = new Float64Array(NMAX), k = 0, x, y;
    function u() {
      s = (s + 0x6D2B79F5) >>> 0;
      var r = Math.imul(s ^ (s >>> 15), 1 | s);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    }
    while (k < NMAX) {
      x = 2 * XM * u() - XM;
      y = u();
      if (BOUND * u() < dens(x, det)) { xs[k] = x; ys[k] = y; k += 1; }
    }
    CACHE[det] = { x: xs, y: ys };
    return CACHE[det];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var P = places(v.det), dark = 0, i;
      for (i = 0; i < v.N; i += 1) if (Math.cos(2 * Math.PI * P.x[i] / S) < 0) dark += 1;
      return { N: v.N, dark: dark / v.N, say: v.N < 300 ? "few" : (v.det ? "mixed" : "fringes") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var P = places(v.det), cnt = [], i, b, top = 0, sc, pts = [], x, r = v.N > 2000 ? 0.9 : 1.3;
      out.push('<rect class="muted" x="' + f(X0) + '" y="' + f(YT) + '" width="' + f(X1 - X0) + '" height="' +
        f(YS - YT) + '"/>');
      for (i = 0; i < v.N; i += 1) {
        out.push('<circle class="dot" cx="' + f(X(P.x[i])) + '" cy="' + f(YT + 3 + P.y[i] * (YS - YT - 6)) + '" r="' +
          r + '"/>');
      }
      // the counts in bins, and the expected counts
      for (b = 0; b < NB; b += 1) cnt.push(0);
      for (i = 0; i < v.N; i += 1) cnt[Math.min(NB - 1, Math.floor((P.x[i] + XM) / BW))] += 1;
      for (b = 0; b < NB; b += 1) top = Math.max(top, cnt[b]);
      sc = HB / Math.max(top, v.N * BW * 3.12 / 3.5442, 1);
      for (b = 0; b < NB; b += 1) {
        if (cnt[b]) {
          out.push('<rect class="fill-soft" x="' + f(X(-XM + b * BW)) + '" y="' + f(YB - cnt[b] * sc) + '" width="' +
            f(X(BW) - X(0)) + '" height="' + f(cnt[b] * sc) + '"/>');
        }
      }
      for (i = 0; i <= 600; i += 1) {
        x = -XM + 2 * XM * i / 600;
        pts.push(f(X(x)) + "," + f(YB - v.N * BW * dens(x, v.det) / 3.5442 * sc));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("axis", X0, YB, X1, YB));
      out.push(tx("num", X0, YB + 16, vi ? "mô phỏng, " + t.num(v.N, 0) + " electron" :
        "simulated, " + t.num(v.N, 0) + " electrons", "start"));
      out.push(tx("lab a", X1, YB + 16, v.det ? (vi ? "có máy dò khe" : "which-path detector on") :
        (vi ? "không có máy dò" : "no detector"), "end"));
      return out.join("");
    },
  };
})());
