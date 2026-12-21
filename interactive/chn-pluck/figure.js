/* M2, chapter 5, fig:chn-pluck-motion. A chain of N = 20 masses with fixed ends, plucked at block p: block p at 1,
   the others on two straight lines to the walls, at rest. The mode coefficients are
   q_n = (2/(N + 1)) sum_j y_j sin(j n pi/(N + 1)) (eq:chn-coefficients), and the motion is
   y_j(t) = sum_n q_n cos(omega_n t) sin(j n pi/(N + 1)) with omega_n = 2 omega_0 sin(n pi/(2(N + 1))), the exact
   solution that the program `chain` also gives (pluck.csv). The share of the energy of mode n is omega_n^2 q_n^2 over
   the sum (eq:chn-mode-energy). The time is in periods of mode 1, T_1 = 2 pi/omega_1 = 42.04/omega_0. The top panel
   is the chain, with the start in grey; the bottom panel the shares on a logarithmic scale, in the accent, with the
   shares of the pluck at block 5 of the still picture, figs/M2/m2-05-pluck-motion.py, as grey outlines. */
phbFigure("chn-pluck", (function () {
  var N = 20, L = N + 1, W = 340, H = 256;
  var CX0 = 22, CX1 = 318, YC = 66, AMP = 46;            // the chain
  var BX0 = 40, BW = 13.5, Y0 = 226, DEC = 20;            // the bars: 20 px for each power of ten, from 1e-4 to 1

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function start(p) {
    var y = [0], j;
    for (j = 1; j <= N; j++) y.push(j <= p ? j / p : (L - j) / (L - p));
    y.push(0);
    return y;
  }
  function om(n) { return 2 * Math.sin(n * Math.PI / (2 * L)); }
  function modes(p) {
    var y = start(p), q = [0], e = [0], s = 0, n, j;
    for (n = 1; n <= N; n++) {
      var a = 0;
      for (j = 1; j <= N; j++) a += y[j] * Math.sin(j * n * Math.PI / L);
      q.push(2 / L * a);
      e.push(om(n) * om(n) * q[n] * q[n]);
      s += e[n];
    }
    for (n = 1; n <= N; n++) e[n] /= s;
    return { y: y, q: q, e: e };
  }
  var REF = modes(5);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = modes(v.p), srt = d.e.slice(1).sort(function (a, b) { return b - a; }), acc = 0, k = 0;
      while (acc < 0.99) acc += srt[k++];
      return { e1: 100 * d.e[1], e2: 100 * d.e[2], top4: 100 * (srt[0] + srt[1] + srt[2] + srt[3]), n99: k,
               say: d.e[1] >= 0.5 ? "most" : "spread" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var d = modes(v.p), w1t = 2 * Math.PI * v.tt / om(1), j, n, pts = [], ref = [];
      function CX(x) { return CX0 + (CX1 - CX0) * x / L; }
      function CY(y) { return YC - AMP * y; }
      for (j = 0; j <= L; j++) {
        var y = 0;
        if (j > 0 && j < L) for (n = 1; n <= N; n++) y += d.q[n] * Math.cos(om(n) * w1t) * Math.sin(j * n * Math.PI / L);
        pts.push([CX(j), CY(y)]);
        ref.push(f(CX(j)) + "," + f(CY(d.y[j])));
      }
      out.push(ln("grid", CX(0), YC, CX(L), YC));
      out.push(ln("line", CX(0), YC - 30, CX(0), YC + 30), ln("line", CX(L), YC - 30, CX(L), YC + 30));
      out.push('<polyline class="muted" points="' + ref.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>');
      for (j = 1; j < L; j++) {
        out.push('<circle class="dot" cx="' + f(pts[j][0]) + '" cy="' + f(pts[j][1]) + '" r="' + (j === v.p ? 3.2 : 1.9) + '"/>');
      }
      // the name of the pulled block, above its place at the start (the corner of the grey tent)
      out.push(tx("num", CX(v.p), YC - AMP - 6, '<tspan class="it">p</tspan> = ' + v.p));
      // the bars of the shares
      function BX(n) { return BX0 + BW * (n - 0.5); }
      function BY(e) { return Y0 - DEC * (4 + Math.log(Math.max(e, 1e-4)) / Math.LN10); }
      [1, 1e-2, 1e-4].forEach(function (e, i) {
        out.push(ln("grid", BX0, BY(e), BX0 + BW * N + 4, BY(e)));
        out.push(tx("num", BX0 - 4, BY(e) + 3.5, i === 0 ? "100%" : i === 1 ? "1%" : t.num(0.01, 2) + "%", "end"));
      });
      for (n = 1; n <= N; n++) {
        var h = Y0 - BY(d.e[n]);
        if (h > 0.4) {
          out.push('<rect class="fill-a" x="' + f(BX(n) - BW * 0.32) + '" y="' + f(Y0 - h) + '" width="' + f(BW * 0.64) +
            '" height="' + f(h) + '"/>');
        }
        if (v.p !== 5) {
          var hr = Y0 - BY(REF.e[n]);
          if (hr > 0.4) {
            out.push('<rect class="muted" x="' + f(BX(n) - BW * 0.42) + '" y="' + f(Y0 - hr) + '" width="' +
              f(BW * 0.84) + '" height="' + f(hr) + '"/>');
          }
        }
      }
      out.push(ln("axis", BX0, Y0, BX0 + BW * N + 4, Y0), ln("axis", BX0, Y0, BX0, BY(1) - 6));
      [1, 5, 10, 15, 20].forEach(function (n) { out.push(tx("num", BX(n), Y0 + 13, String(n))); });
      out.push(tx("lab", BX0 + 5, BY(1) - 8, '<tspan class="it">E</tspan><tspan class="sub it" dy="3">n</tspan>' +
        '<tspan dy="-3">/</tspan><tspan class="it">E</tspan>', "start"));
      out.push(tx("lab", W - 4, Y0 + 26, '<tspan class="it">n</tspan>', "end"));
      return out.join("");
    },
  };
})());
