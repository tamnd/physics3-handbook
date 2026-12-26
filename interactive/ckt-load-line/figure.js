/* E2, chapter 1, fig:ckt-load-line. A lamp rated 6.0 V and 0.30 A, modelled as I = 0.30 A (V/6.0 V)^0.6, on a source
   V_s through a resistor R, as the still program figs/E2/e2-01-load-line.py. The load line V = V_s - I R meets the
   curve of the lamp at the operating point, found by bisection on V. The dashed line through the origin is a fixed
   resistor of 20 ohm, the lamp at its rated point. The start values V_s = 9.0 V and R = 10 ohm give the rated point,
   0.30 A and 6.0 V, of the still picture. */
phbFigure("ckt-load-line", (function () {
  var W = 400, H = 240, X0 = 52, X1 = 352, Y0 = 200, Y1 = 22, IMAX = 1.0, VMAX = 12;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3"></tspan>'; }
  function X(i) { return X0 + (X1 - X0) * i / IMAX; }
  function Y(v) { return Y0 - (Y0 - Y1) * v / VMAX; }
  function lampI(v) { return 0.30 * Math.pow(Math.max(v, 0) / 6.0, 0.6); }
  function lampV(i) { return 6.0 * Math.pow(Math.max(i, 0) / 0.30, 1 / 0.6); }
  // the crossing of the lamp with the load line V = vs - I r, by bisection on V
  function operate(vs, r) {
    var lo = 0, hi = vs, k, v;
    for (k = 0; k < 200; k++) {
      v = (lo + hi) / 2;
      if (lampI(v) > (vs - v) / r) { hi = v; } else { lo = v; }
    }
    v = (lo + hi) / 2;
    return [v, lampI(v)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = operate(v.vs, v.r), V = p[0], I = p[1];
      return { V: V, I: I, P: V * I, say: V > 6.05 ? "over" : V < 5.95 ? "under" : "rated" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts;
      out.push(ln("axis", X0, Y0, X1 + 10, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", X(k / 4), Y0, X(k / 4), Y0 + 4), tx("num", X(k / 4), Y0 + 15, t.num(k / 4, 2)));
      }
      for (k = 0; k <= 12; k += 2) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", X0 - 6, Y1 - 12, it("V") + " (V)", "start"), tx("lab", X1 + 10, Y0 + 30, it("I") + " (A)", "end"));
      // the fixed resistor of 20 ohm, dashed
      out.push(ln("alt", X(0), Y(0), X(0.6), Y(12)), tx("lab", X(0.6) + 4, Y(12) + 10, "20 Ω", "start"));
      // the lamp
      pts = [];
      for (k = 0; k <= 100; k++) { var i = 0.4 * k / 100; pts.push(f(X(i)) + "," + f(Y(Math.min(lampV(i), VMAX)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab a", X(0.36) - 4, Y(10.6), vi ? "bóng đèn" : "lamp", "end"));
      // the load line, cut at the edge of the plot
      var iEnd = Math.min(v.vs / v.r, IMAX);
      out.push(ln("line", X(0), Y(v.vs), X(iEnd), Y(v.vs - v.r * iEnd)));
      out.push(tx("lab", X(0) + 6, Y(v.vs) - 6, it("V") + sub("s") + " = " + t.num(v.vs, 1) + " V", "start"));
      // the operating point
      out.push(ln("ref", X(m.I), Y0, X(m.I), Y(m.V)), circ("dot-a", X(m.I), Y(m.V), 3.6));
      out.push(tx("lab", X(m.I) + 8, Y(m.V) + 4, "(" + t.num(m.I, 3) + " A" + (vi ? "; " : ", ") + t.num(m.V, 2) + " V)", "start"));
      return out.join("");
    },
  };
})());
