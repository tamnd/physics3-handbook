/* F1, chapter 1, fig:fer-shared-error. The errors of two guesses on the log scale, each with the spread s = ln 3, in
   400 simulated pairs, as figs/F1/f1-01-shared-error.py: (a) independent errors, rho = 0, stays; (b) the reader sets
   the correlation rho of the two errors from -1 to 1. The pairs are (s z1, s (rho z1 + sqrt(1 - rho^2) z2)), with
   z1 and z2 normal draws of a fixed seed (mulberry32 and the Box-Muller method), so they differ from the draws of
   the still picture. The error of the product is the sum of the two errors, read along the dashed diagonal; its
   spread is s sqrt(2 + 2 rho) (eq:fer-spread-cov), so the product is uncertain by the factor 3^sqrt(2 + 2 rho): 4.7 for
   rho = 0 and 9 for rho = 1 (sec A shared error). At the start value, rho = 1, the graph is like the still picture. */
phbFigure("fer-shared-error", (function () {
  var W = 340, H = 208, SIDE = 128, PY = 30, PXA = 38, PXB = 206, R = 4.8, N = 400, S = Math.log(3);

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  // the fixed draws: mulberry32 with the seed 1950, and normal pairs by the Box-Muller method
  var Z = (function () {
    var a = 1950, out = [], i;
    function rnd() {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    }
    for (i = 0; i < N; i++) {
      var u = rnd() || 1e-12, w = rnd(), r = Math.sqrt(-2 * Math.log(u));
      out.push([r * Math.cos(2 * Math.PI * w), r * Math.sin(2 * Math.PI * w)]);
    }
    return out;
  })();

  function panel(out, x0, rho, note, name) {
    function P(a, b) {
      a = Math.max(-R, Math.min(R, a)); b = Math.max(-R, Math.min(R, b));
      return [x0 + SIDE * (a + R) / (2 * R), PY + SIDE * (R - b) / (2 * R)];
    }
    out.push('<rect class="muted" x="' + f(x0) + '" y="' + f(PY) + '" width="' + SIDE + '" height="' + SIDE + '"/>');
    [-3, 0, 3].forEach(function (k) {
      var p = P(k, -R), q = P(-R, k), lab = k < 0 ? "−3" : String(k);
      out.push(ln("axis", p[0], p[1], p[0], p[1] + 4), tx("num", p[0], p[1] + 14, lab));
      out.push(ln("axis", q[0] - 4, q[1], q[0], q[1]), tx("num", q[0] - 6, q[1] + 3.5, lab, "end"));
    });
    var d0 = P(-R, -R), d1 = P(R, R);
    out.push(ln("ref", d0[0], d0[1], d1[0], d1[1]));
    var c = Math.sqrt(Math.max(0, 1 - rho * rho));
    Z.forEach(function (z) {
      var p = P(S * z[0], S * (rho * z[0] + c * z[1]));
      out.push('<circle class="dot-a" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="1.1" style="fill-opacity:.45"/>');
    });
    out.push(tx("lab", x0 + SIDE - 6, PY + 16, note, "end"));
    out.push(tx("lab", x0 + SIDE / 2, PY + SIDE + 42, name));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.sqrt(2 + 2 * v.rho);
      return { k: k, F: Math.pow(3, k), F0: Math.pow(3, Math.SQRT2),
        say: v.rho > 0.001 ? "shared" : v.rho < -0.001 ? "cancel" : "independent" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var rho = it("ρ") + " = ";
      panel(out, PXA, 0, rho + "0", en ? "(a) independent errors" : "(a) sai số độc lập");
      panel(out, PXB, v.rho, rho + t.num(v.rho, 2).replace(/0$/, "").replace(/[.,]0?$/, ""),
        en ? "(b) correlated errors" : "(b) sai số tương quan");
      [PXA, PXB].forEach(function (x0) {
        out.push(tx("lab", x0 + SIDE / 2, PY + SIDE + 27, (en ? "error of ln " : "sai số của ln ") + it("x") + sub("1")));
      });
      out.push(tx("lab", PXA - 30, PY - 10, (en ? "error of ln " : "sai số của ln ") + it("x") + sub("2"), "start"));
      return out.join("");
    },
  };
})());
