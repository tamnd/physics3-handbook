/* R1, chapter 4, fig:lrt-fizeau-shift. Fizeau's double shift of the fringes, as figs/R1/r1-04-fizeau-shift.py,
   eq:lrt-drag and eq:lrt-fizeau-shift. Tubes of L = 1.487 m, light of 530 nm (the choice of sec:lrt-fizeau-lab;
   the paper gives no wavelength). The water flows at w and has the index n; the drag coefficient is
   f = 1 - 1/n^2 and the double shift is 8 L n^2 f w/(lambda c). The graph shows the shift against w from 0 to
   10 m/s for the full drag (dashed), the drag of Fresnel and of relativity (solid) and an ether at rest (zero),
   with a dot at the speed that the reader sets. Fizeau's observation, 0.46 fringe at 7.059 m/s with the bar 0.45 to
   0.47 from the last printed digit, does not move. The start values are 7.059 m/s and n = 1.333, which give
   f = 0.4372 and 0.4106 fringe. */
phbFigure("lrt-fizeau", (function () {
  var W = 484, H = 260, C = 299792458, L = 1.487, LAM = 530e-9;
  var X0 = 62, X1 = 330, Y0 = 214, Y1 = 30, WMAX = 10, NMAX = 2;
  function f(x) { return Number(x).toFixed(2); }
  function X(w) { return X0 + w / WMAX * (X1 - X0); }
  function Y(s) { return Y0 - s / NMAX * (Y0 - Y1); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n2 = v.n * v.n, fd = 1 - 1 / n2, full = 8 * L * n2 * v.w / (LAM * C);
      return { f: fd, shift: fd * full, full: full, gain: fd * v.w, say: v.w > 0 ? "flow" : "still" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, out = [];
      var kf = 8 * L * v.n * v.n / (LAM * C), ks = m.f * kf;           // fringes per m/s
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 2, 4, 6, 8, 10].forEach(function (w) {
        out.push(ln("grid", X(w), Y0, X(w), Y1), ln("tick", X(w), Y0, X(w), Y0 + 4));
        out.push(tx("num", X(w), Y0 + 16, n(w, 0)));
      });
      [0, 0.5, 1, 1.5, 2].forEach(function (s) {
        out.push(ln("grid", X0, Y(s), X1, Y(s)), ln("tick", X0 - 4, Y(s), X0, Y(s)));
        out.push(tx("num", X0 - 7, Y(s) + 3.5, n(s, 1), "end"));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 34, it("w") + " (m/s)"));
      out.push(tx("lab", X0 + 6, Y1 - 12, "Δ" + it("N"), "start"));
      // the three predictions as lines through zero, cut at the top of the graph
      var wf = Math.min(WMAX, NMAX / kf), ws = ks > 0 ? Math.min(WMAX, NMAX / ks) : WMAX;
      out.push(ln("alt", X(0), Y(0), X(wf), Y(kf * wf)));
      out.push(ln("path", X(0), Y(0), X(ws), Y(ks * ws)));
      out.push(ln("line", X(0), Y(0), X(WMAX), Y(0)));
      // Fizeau's observation
      out.push(ln("line", X(7.059), Y(0.47), X(7.059), Y(0.45)), circ("dot", X(7.059), Y(0.46), 3.2));
      out.push(tx("lab", X(7.059) + 8, Y(0.46) + 14, "Fizeau", "start"));
      // the speed that the reader sets
      out.push(ln("ref", X(v.w), Y0, X(v.w), Y(Math.min(m.full, NMAX))));
      out.push(circ("dot-a", X(v.w), Y(m.shift), 4));
      if (m.full <= NMAX) { out.push(circ("soft", X(v.w), Y(m.full), 3.5)); }
      // the key and the numbers at the right
      var xr = 350;
      out.push(ln("alt", xr, 50, xr + 22, 50), tx("lab", xr + 28, 54, vi ? "kéo theo hoàn toàn" : "full drag", "start"));
      out.push(ln("path", xr, 70, xr + 22, 70), tx("lab a", xr + 28, 74, "Fresnel", "start"));
      out.push(ln("line", xr, 90, xr + 22, 90), tx("lab", xr + 28, 94, vi ? "ête đứng yên" : "ether at rest", "start"));
      out.push(tx("lab", xr, 130, it("n") + " = " + n(v.n, 3), "start"));
      out.push(tx("lab", xr, 150, it("f") + " = " + n(m.f, 4), "start"));
      out.push(tx("lab a", xr, 176, "Δ" + it("N") + " = " + n(m.shift, 3), "start"));
      out.push(tx("lab", xr, 196, (vi ? "hoàn toàn: " : "full: ") + n(m.full, 3), "start"));
      return out.join("");
    },
  };
})());
