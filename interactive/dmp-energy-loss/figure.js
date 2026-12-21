/* M2, chapter 2, fig:dmp-q-slice. The oscillator x'' + gamma x' + omega0^2 x = 0 with Q = omega0/gamma, released from
   rest. At the turning point that starts cycle n, t = n T_d with T_d = 2 pi/omega_d, the energy is all potential, so
   E_n/E0 = e^(-n gamma T_d) exactly, and each cycle loses the fraction 1 - e^(-gamma T_d), close to 2 pi/Q when Q is
   large. Each bar is E_n; its top, in the accent, is the loss of cycle n, E_n - E_(n+1). The grey outlines are the
   bars of the still picture, figs/M2/m2-02-q-slice.py (Q = 50), when the live Q is another. The bracket marks the
   loss of the cycle that the reader picks; its name sits over the next bar, so no bar covers it. */
phbFigure("dmp-energy-loss", (function () {
  var QREF = 50;
  var W = 340, H = 196, X0 = 30, Y0 = 170, YS = 140, SLOT = 28, BW = 8.4;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x1, y1, x2, y2) {
    return '<rect class="' + c + '" x="' + f(Math.min(x1, x2)) + '" y="' + f(Math.min(y1, y2)) + '" width="' +
      f(Math.abs(x2 - x1)) + '" height="' + f(Math.abs(y2 - y1)) + '"/>';
  }
  function X(n) { return X0 + 16 + SLOT * n; }
  function Y(e) { return Y0 - YS * e; }
  function step(Q) {                       // gamma T_d, in units with omega0 = 1
    var g = 1 / Q;
    return g * 2 * Math.PI / Math.sqrt(1 - g * g / 4);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var frac = 1 - Math.exp(-step(v.Q)), ratio = 2 * Math.PI / frac;
      return {
        frac: frac, q2: 2 * Math.PI / v.Q, ratio: ratio, en: Math.exp(-v.n * step(v.Q)), q: v.Q,
        say: Math.abs(ratio - v.Q) / v.Q < 0.1 ? "close" : "far",
      };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n;
      [0.5, 1].forEach(function (e) {
        out.push(ln("grid", X0, Y(e), X(7.6), Y(e)), tx("num", X0 - 4, Y(e) + 3.5, t.num(e, e < 1 ? 1 : 0), "end"));
      });
      out.push(tx("num", X0 - 4, Y(0) + 3.5, "0", "end"));
      var s = step(v.Q), sr = step(QREF);
      for (n = 0; n < 8; n++) {
        var hi = Math.exp(-n * s), lo = Math.exp(-(n + 1) * s);
        out.push(rect("fill-grid", X(n) - BW, Y(0), X(n) + BW, Y(lo)), rect("fill-a", X(n) - BW, Y(lo), X(n) + BW, Y(hi)));
        out.push(rect("muted", X(n) - BW, Y(0), X(n) + BW, Y(hi)));
        if (v.Q !== QREF) out.push(rect("ref", X(n) - BW - 2, Y(0), X(n) + BW + 2, Y(Math.exp(-n * sr))));
        out.push(tx("num", X(n), Y0 + 13, String(n)));
      }
      out.push(ln("axis", X0, Y(0), X(7.7), Y(0)), ln("axis", X0, Y(0), X0, Y(1.1)));
      out.push(tx("lab", X0 + 4, 11, '<tspan class="it">E</tspan><tspan class="sub it" dy="3">n</tspan>' +
        '<tspan dy="-3">/</tspan><tspan class="it">E</tspan><tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("lab", X(7.6), Y0 + 13, '<tspan class="it">n</tspan>', "start"));
      // the bracket of the loss of cycle n, right of its bar, and its name over the next bar
      var e1 = Math.exp(-v.n * s), e2 = Math.exp(-(v.n + 1) * s), bx = X(v.n) + BW + 3;
      out.push('<path class="line" d="M ' + f(bx) + " " + f(Y(e1)) + " h 3 V " + f(Y(e2)) + ' h -3"/>');
      out.push(tx("lab a", bx + 5, Math.min(Y(e2) - 5, Y(e1) + 1), "Δ<tspan class=\"it\">E</tspan>", "start"));
      // the two fractions of the still picture, with the live numbers
      out.push(tx("lab", X(4.5) - 6, Y(0.94), "Δ<tspan class=\"it\">E</tspan>/<tspan class=\"it\">E</tspan> = " +
        t.num(m.frac, 3) + ",  2π/<tspan class=\"it\">Q</tspan> = " + t.num(m.q2, 3), "start"));
      return out.join("");
    },
  };
})());
