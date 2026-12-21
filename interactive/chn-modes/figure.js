/* M2, chapter 5, fig:chn-modes-n10. Mode n of a chain of N masses with fixed ends, y_0 = y_{N+1} = 0: block j moves
   as u_j cos(omega_n t) with u_j = sin(j n pi/(N + 1)) (eq:chn-sine-shape) and omega_n = 2 omega_0 sin(n pi/(2(N + 1)))
   (eq:chn-omega-n). The top panel is the chain at the time omega_n t, with the thin grey curve sin(n pi x/L) through
   the blocks (L = (N + 1) a), and, in the highest mode, the dashed arches of mode 1, as in the still picture
   figs/M2/m2-05-modes-n10.py. The bottom panel is the dispersion curve omega/omega_0 = 2 sin(ka/2) (eq:chn-dispersion)
   with the N modes of the chain on it at ka = n pi/(N + 1), grey, and the live one in the accent; the dashed line is
   the long-wave line omega = vk. A chain has only N modes, so a mode slider above N shows mode N. */
phbFigure("chn-modes", (function () {
  var W = 340, H = 254;
  var CX0 = 22, CX1 = 318, YC = 62, AMP = 40;            // the chain: the walls at CX0 and CX1, the swing AMP px
  var X0 = 40, XW = 260, Y0 = 222, YH = 72;              // the dispersion curve: ka from 0 to pi, omega/omega_0 to 2

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function om(n, N) { return 2 * Math.sin(n * Math.PI / (2 * (N + 1))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var N = v.N, m = Math.min(v.n, N), w = om(m, N), ratio = w / (m * om(1, N));
      var say = v.n > N ? "clamp" : m === N ? "top" : m === 1 ? "first" : ratio >= 0.95 ? "low" : "high";
      return { N: N, m: m, w: w, ratio: ratio, lam: 2 * (N + 1) / m, pct: Math.round(100 * (1 - ratio)), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var N = v.N, n = m.m, L = N + 1, c = Math.cos(v.ph * Math.PI / 180), k, j, pts;
      function CX(x) { return CX0 + (CX1 - CX0) * x / L; }
      function CY(y) { return YC - AMP * y; }
      // the chain: the line of rest, the walls, the arches of mode 1 in the highest mode, the curve, the blocks
      out.push(ln("grid", CX(0), YC, CX(L), YC));
      out.push(ln("line", CX(0), YC - 26, CX(0), YC + 26), ln("line", CX(L), YC - 26, CX(L), YC + 26));
      if (n === N) {
        [1, -1].forEach(function (s) {
          pts = [];
          for (k = 0; k <= 120; k++) pts.push(f(CX(L * k / 120)) + "," + f(CY(s * c * Math.sin(Math.PI * k / 120))));
          out.push(poly("ref", pts));
        });
      }
      pts = [];
      for (k = 0; k <= 240; k++) {
        var x = L * k / 240;
        pts.push(f(CX(x)) + "," + f(CY(c * Math.sin(n * Math.PI * x / L))));
      }
      out.push(poly("muted", pts));
      for (j = 1; j <= N; j++) {
        out.push('<circle class="dot-a" cx="' + f(CX(j)) + '" cy="' + f(CY(c * Math.sin(j * n * Math.PI / L))) +
          '" r="' + (N > 14 ? 2.8 : 3.4) + '"/>');
      }
      // the dispersion curve, its axes and the modes of the chain
      function X(ka) { return X0 + XW * ka / Math.PI; }
      function Y(w) { return Y0 - YH * w / 2; }
      out.push(ln("grid", X(Math.PI / 2), Y(0), X(Math.PI / 2), Y(2)), ln("grid", X(Math.PI), Y(0), X(Math.PI), Y(2)));
      out.push(ln("grid", X(0), Y(1), X(Math.PI), Y(1)), ln("grid", X(0), Y(2), X(Math.PI), Y(2)));
      out.push(ln("axis", X(0), Y(0), X(Math.PI) + 8, Y(0)), ln("axis", X(0), Y(0), X(0), Y(2) - 6));
      out.push(tx("num", X0 - 5, Y(0) + 3.5, "0", "end"), tx("num", X0 - 5, Y(1) + 3.5, "1", "end"),
        tx("num", X0 - 5, Y(2) + 3.5, "2", "end"));
      out.push(tx("num", X(0), Y0 + 13, "0"), tx("num", X(Math.PI / 2), Y0 + 13, "π/2"), tx("num", X(Math.PI), Y0 + 13, "π"));
      out.push(tx("lab", X0 + 5, Y(2) - 8, '<tspan class="it">ω</tspan>/<tspan class="it">ω</tspan>' +
        '<tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("lab", W - 4, Y0 + 26, '<tspan class="it">k</tspan><tspan class="it">a</tspan>', "end"));
      out.push(ln("ref", X(0), Y(0), X(2), Y(2)));
      out.push(tx("lab", X(2) - 4, Y(2) - 5, '<tspan class="it">ω</tspan> = <tspan class="it">v</tspan>' +
        '<tspan class="it">k</tspan>', "end"));
      pts = [];
      for (k = 0; k <= 120; k++) pts.push(f(X(Math.PI * k / 120)) + "," + f(Y(om(k, 119))));
      out.push(poly("line", pts));
      for (j = 1; j <= N; j++) {
        if (j === n) continue;
        out.push('<circle class="muted" cx="' + f(X(j * Math.PI / L)) + '" cy="' + f(Y(om(j, N))) + '" r="2.4"/>');
      }
      out.push(ln("ref", X(n * Math.PI / L), Y(0), X(n * Math.PI / L), Y(m.w)));
      out.push('<circle class="dot-a" cx="' + f(X(n * Math.PI / L)) + '" cy="' + f(Y(m.w)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
