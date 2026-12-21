/* M2, chapter 6, fig:weq-chain-limit. Chains of N beads on the length L = 4.0 m, with fixed ends, the same total mass
   and the same tension, so that m/a and kappa a stay the same and long waves move at v on every chain
   (@sec:weq-continuum). The spacing is a = L/(N + 1) and kappa/m = (v/a)^2. Every row starts with the pulse
   y = gauss(x - 1.7 m, w = 0.45 m), sent to +x (start velocity -v y'), and the chain is stepped with velocity Verlet,
   m y_j'' = kappa (y_{j+1} - 2 y_j + y_{j-1}), dt about 0.1 a/v, as in figs/M2/_m2_06.py. The string at the bottom
   is the d'Alembert solution with fixed ends: the pulse runs to +x and comes back upside down from the end x = L. Rows: N = 8 (grey), the live N (accent), N = 48 (grey), the string (grey). The cord between two
   beads is straight, and the area of a bead goes with its mass M/N. The gap is the largest distance of a bead from
   the string at the same x, in percent of the start height. The names sit at the right ends of the rows. At N = 16
   and vt = 0 the picture is the still one, figs/M2/m2-06-chain-limit.py. */
phbFigure("weq-chain-to-string", (function () {
  var L = 4, WD = 0.45, XP = 1.7;
  var W = 340, H = 228, X0 = 12, PW = 250, AMP = 22, ROWS = [42, 94, 146, 198];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function g(x) { var u = (x - XP) / WD; return Math.exp(-u * u); }
  // the string: y = P(x - vt) - P(2L - x - vt), where P is the start shape on [0, L), zero on [-L, 0), with the
  // period 2L; the second term is the pulse turned over at the fixed end x = L
  function P(s) {
    s = ((s % (2 * L)) + 3 * L) % (2 * L) - L;   // now in [-L, L)
    return s >= 0 ? g(s) : 0;
  }
  function F(x, d) { return P(x - d) - P(2 * L - x - d); }
  // the chain of n beads after the pulse of the string has run d; heights in units of the start height
  function chain(n, d) {
    var a = L / (n + 1), w2 = 1 / (a * a), steps = Math.max(1, Math.ceil(d / (0.1 * a))), dt = d / steps;
    var y = [], u = [], ac = [], j, s;
    for (j = 0; j <= n + 1; j++) {
      var x = j * a, e = j === 0 || j === n + 1;
      y.push(e ? 0 : g(x));
      u.push(e ? 0 : 2 * (x - XP) / (WD * WD) * g(x));
      ac.push(0);
    }
    function acc() { for (j = 1; j <= n; j++) ac[j] = w2 * (y[j + 1] - 2 * y[j] + y[j - 1]); }
    if (d > 0) {
      acc();
      for (s = 0; s < steps; s++) {
        for (j = 1; j <= n; j++) { u[j] += 0.5 * dt * ac[j]; y[j] += dt * u[j]; }
        acc();
        for (j = 1; j <= n; j++) u[j] += 0.5 * dt * ac[j];
      }
    }
    return y;
  }
  function X(x) { return X0 + PW * x / L; }
  function row(out, n, d, y0, live) {
    var y = chain(n, d), a = L / (n + 1), r = Math.max(1.1, 3.4 * Math.sqrt(8 / n)), p = [], j;
    for (j = 0; j <= n + 1; j++) p.push(f(X(j * a)) + "," + f(y0 - AMP * y[j]));
    out.push('<polyline class="' + (live ? "path" : "muted") + '" points="' + p.join(" ") + '"/>');
    for (j = 1; j <= n; j++) {
      out.push('<circle class="' + (live ? "dot-a" : "fill-ink") + '" cx="' + f(X(j * a)) + '" cy="' + f(y0 - AMP * y[j]) +
        '" r="' + f(r) + '"/>');
    }
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.N, a = L / (n + 1), y = chain(n, v.d), gap = 0, j;
      for (j = 1; j <= n; j++) gap = Math.max(gap, Math.abs(y[j] - F(j * a, v.d)));
      gap = 100 * gap;
      if (gap < 1e-9) gap = 0;
      return { a: a, wa: WD / a, gap: gap, say: v.d === 0 ? "start" : gap >= 10 ? "coarse" : "close" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, p = [];
      ROWS.forEach(function (y0) {
        out.push(ln("axis", X(0), y0 - 5, X(0), y0 + 5), ln("axis", X(L), y0 - 5, X(L), y0 + 5));
      });
      row(out, 8, v.d, ROWS[0], false);
      row(out, v.N, v.d, ROWS[1], true);
      row(out, 48, v.d, ROWS[2], false);
      for (i = 0; i <= 400; i++) p.push(f(X(L * i / 400)) + "," + f(ROWS[3] - AMP * F(L * i / 400, v.d)));
      out.push('<polyline class="line" points="' + p.join(" ") + '"/>');
      var it = function (s) { return '<tspan class="it">' + s + "</tspan>"; };
      out.push(tx("lab", X(L) + 6, ROWS[0] + 4, it("N") + " = 8", "start"));
      out.push(tx("lab a", X(L) + 6, ROWS[1] + 4, it("N") + " = " + v.N, "start"));
      out.push(tx("lab", X(L) + 6, ROWS[2] + 4, it("N") + " = 48", "start"));
      out.push(tx("lab", X(L) + 6, ROWS[3] + 4, t.lang === "vi" ? "dây" : "string", "start"));
      return out.join("");
    },
  };
})());
