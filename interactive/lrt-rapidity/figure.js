/* R1, chapter 4, fig:lrt-rapidity. Several boosts in a row, as figs/R1/r1-04-rapidity.py (b), eq:lrt-rapidity and
   eq:lrt-rapidity-sum. Each boost has the speed beta_1 c and the rapidity phi_1 = artanh(beta_1); N boosts along one
   line have the rapidity N phi_1 and the speed tanh(N phi_1). The graph shows the speed after k boosts for k = 0 to
   10: filled dots up to the N that the reader sets, hollow dots beyond, and the Galilean sum k beta_1 dashed. The
   bar at the bottom shows the N equal rapidities laid end to end. The start values are those of ex:lrt-three-boosts:
   three boosts of 0.5c, so phi = 1.648 and beta = 26/28 = 0.9286. */
phbFigure("lrt-rapidity", (function () {
  var W = 470, H = 260;
  var X0 = 62, X1 = 300, Y0 = 186, Y1 = 26, KMAX = 10, BMAX = 2;
  var R0 = 62, RX = 18;                                        // the bar of rapidities: px per unit of rapidity
  function f(x) { return Number(x).toFixed(2); }
  function X(k) { return X0 + k / KMAX * (X1 - X0); }
  function Y(b) { return Y0 - b / BMAX * (Y0 - Y1); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function artanh(b) { return 0.5 * Math.log((1 + b) / (1 - b)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p1 = artanh(v.b1), p = v.n * p1, b = Math.tanh(p), g = v.n * v.b1;
      return { phi1: p1, phi: p, beta: b, gap: 1 - b, gamma: Math.cosh(p), gal: g, say: 1 - b < 5e-7 ? "near" : (g > 1 ? "over" : "under") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, out = [], k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k <= KMAX; k += 2) {
        out.push(ln("grid", X(k), Y0, X(k), Y1), ln("tick", X(k), Y0, X(k), Y0 + 4));
        out.push(tx("num", X(k), Y0 + 16, n(k, 0)));
      }
      [0, 0.5, 1, 1.5, 2].forEach(function (b) {
        out.push(ln("grid", X0, Y(b), X1, Y(b)), ln("tick", X0 - 4, Y(b), X0, Y(b)));
        out.push(tx("num", X0 - 7, Y(b) + 3.5, n(b, 1), "end"));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      out.push(tx("lab", X1 + 10, Y0 + 4, it("k"), "start"));
      out.push(tx("lab", X0 + 6, Y1 - 12, it("β"), "start"));
      out.push(ln("ref", X0, Y(1), X1, Y(1)));
      // the Galilean sum, up to the top of the graph
      var kg = Math.min(KMAX, BMAX / v.b1);
      out.push(ln("alt", X(0), Y(0), X(kg), Y(kg * v.b1)));
      // the speed after k boosts
      for (k = 0; k <= KMAX; k++) {
        var bk = Math.tanh(k * m.phi1);
        out.push(circ(k <= v.n ? "dot-a" : "soft", X(k), Y(bk), k === v.n ? 4.5 : 3));
      }
      out.push(tx("lab a", X(v.n), Y(m.beta) - 10, m.gap < 5e-7 ? "> " + n(0.999999, 6) : n(m.beta, 6), v.n > 8 ? "end" : "middle"));
      // the rapidities end to end
      var yb = 222, pmax = (W - 30 - R0) / RX;
      out.push(tx("lab", R0 - 8, yb + 4, it("φ"), "end"));
      for (k = 0; k < v.n; k++) {
        var a = k * m.phi1, b2 = Math.min((k + 1) * m.phi1, pmax);
        if (a >= pmax) { break; }
        out.push('<rect class="' + (k % 2 ? "fill-a" : "soft") + '" x="' + f(R0 + RX * a) + '" y="' + f(yb - 6) +
          '" width="' + f(RX * (b2 - a)) + '" height="12"/>');
      }
      for (k = 0; k <= Math.floor(pmax); k += 2) {
        out.push(ln("tick", R0 + RX * k, yb + 6, R0 + RX * k, yb + 10), tx("num", R0 + RX * k, yb + 22, n(k, 0)));
      }
      // the numbers at the right
      var xr = 326;
      out.push(tx("lab", xr, 56, (vi ? "mỗi phép: " : "each boost: ") + n(v.b1, 2) + it("c"), "start"));
      out.push(tx("lab", xr, 76, it("φ") + sub("1") + " = " + n(m.phi1, 3), "start"));
      out.push(tx("lab", xr, 104, it("N") + " = " + n(v.n, 0), "start"));
      out.push(tx("lab a", xr, 124, it("φ") + " = " + n(m.phi, 3), "start"));
      out.push(tx("lab a", xr, 144, it("β") + (m.gap < 5e-7 ? " > " + n(0.999999, 6) : " = " + n(m.beta, 6)), "start"));
      out.push(tx("lab", xr, 164, (vi ? "Galilei: " : "Galilean: ") + n(m.gal, 2), "start"));
      return out.join("");
    },
  };
})());
