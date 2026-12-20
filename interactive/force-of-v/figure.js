/* M1, chapter 3, fig:force-of-v. A body pushed from rest by a constant force F0 against a linear drag m v / tau:
   v(t) = v_t (1 - exp(-t/tau)) with the terminal speed v_t = F0 tau / m. The tangent at t = 0 has the slope F0/m and
   reaches v_t at t = tau. The grey curves are the three of the still picture, figs/M1/m1-03-equations-of-motion.py
   (F0/m = 10 N/kg, tau = 0.5, 1.0 and 2.0 s); at the start values the red curve is its middle one. When v_t passes
   21 m/s the speed axis grows to hold it. */
phbFigure("force-of-v", (function () {
  var REFS = [0.5, 1.0, 2.0], A0REF = 10;
  var W = 340, H = 210, X0 = 30, Y0 = 186, XS = 36, YH = 166;   // 8.4 s across, the speed range over YH px

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function curve(c, a0, tau, X, Y, top) {
    var pts = [], vt = a0 * tau;
    for (var k = 0; k <= 160; k++) {
      var tt = 8 * k / 160;
      pts.push(f(X(tt)) + "," + f(Y(Math.min(top, vt * (1 - Math.exp(-tt / tau))))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vt = v.a0 * v.tau;
      return { vt: vt, vtau: vt * (1 - Math.exp(-1)), t3: 3 * v.tau, say: "drag" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var top = m.vt <= 21 ? 23 : Math.ceil(m.vt * 1.1 / 10) * 10, step = top <= 25 ? 5 : 10, k;
      function X(tt) { return X0 + XS * tt; }
      function Y(s) { return Y0 - YH * s / top; }
      for (k = 1; k <= 8; k++) out.push(ln("grid", X(k), Y(0), X(k), Y(top)), tx("num", X(k), Y0 + 13, String(k)));
      for (k = step; k < top; k += step) {
        out.push(ln("grid", X(0), Y(k), X(8.4), Y(k)), tx("num", X0 - 4, Y(k) + 3.5, String(k), "end"));
      }
      out.push(ln("axis", X(0), Y(0), X(8.4), Y(0)), ln("axis", X(0), Y(0), X(0), Y(top)));
      out.push(tx("lab", X0 + 4, 12, '<tspan class="it">v</tspan> (m/s)', "start"));
      out.push(tx("lab", W - 2, Y0 - 6, '<tspan class="it">t</tspan> (s)', "end"));
      REFS.forEach(function (tau) {
        if (v.a0 === A0REF && Math.abs(tau - v.tau) < 1e-9) return;
        var vt = A0REF * tau;
        if (vt > top) return;
        out.push(curve("muted", A0REF, tau, X, Y, top));
        out.push(tx("num", X(8.3), Y(vt) - 4, "τ = " + t.num(tau, 1) + " s", "end"));
      });
      // the live curve, its terminal speed, and the tangent at t = 0 up to (tau, v_t)
      out.push(ln("ref", X(0), Y(m.vt), X(8.4), Y(m.vt)));
      out.push(ln("ref", X(0), Y(0), X(v.tau), Y(m.vt)));
      out.push(curve("path", v.a0, v.tau, X, Y, top));
      out.push('<circle class="dot-a" cx="' + f(X(v.tau)) + '" cy="' + f(Y(m.vt)) + '" r="3.4"/>');
      out.push('<circle class="dot" cx="' + f(X(v.tau)) + '" cy="' + f(Y(m.vtau)) + '" r="2.6"/>');
      out.push(tx("lab a", X(5.6), Y(m.vt) - 5, '<tspan class="it">v</tspan><tspan class="sub" dy="3">t</tspan>' +
        '<tspan dy="-3" dx="3">= ' + t.num(m.vt, 1) + " m/s</tspan>", "end"));
      return out.join("");
    },
  };
})());
