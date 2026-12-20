/* M1, chapter 5, fig:rocket-dv-vs-mass-ratio. A rocket of n equal stages with the payload m_pay and the start mass
   m0 = x m_pay. Each stage multiplies the mass of the stack by k = x^(1/n), a tenth of each stage is tanks and
   engines, so each burns to the mass ratio r = 1 / (0.1 + 0.9 / k), and the final speed is n u ln r: staged_dv() of
   figs/M1/_m1_05.py. The dashed line is the rocket equation u ln x of a rocket with no tanks. The plot keeps its scale,
   0 to 20 km/s, so the reader sees every curve grow in proportion to u; the curves stop at the top of the plot. The
   names of the curves and of the speed of a low orbit sit in the margin right of the plot, at the height where each
   line ends, pushed at least 12 px apart. */
phbFigure("rocket-dv-vs-mass-ratio", (function () {
  var EPS = 0.1, ORBIT = 7.8, YMAX = 20;
  var W = 360, H = 214, X0 = 40, X1 = 280, Y0 = 176, KY = 7.5;
  function X(lg) { return X0 + (X1 - X0) * lg / 3; }
  function Y(v) { return Y0 - KY * v; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function staged(u, x, n) { var k = Math.pow(x, 1 / n), r = 1 / (EPS + (1 - EPS) / k); return n * u * Math.log(r); }
  // a curve of lg from 0 to 3, up to where it reaches the top of the plot; returns the points and the end
  function curve(c, fn) {
    var pts = [], end = null;
    for (var k = 0; k <= 150; k++) {
      var lg = 3 * k / 150, v = fn(lg);
      if (v > YMAX) {   // stop at the top, where the curve crosses it
        var lg0 = 3 * (k - 1) / 150, v0 = fn(lg0), lgx = lg0 + (lg - lg0) * (YMAX - v0) / (v - v0);
        pts.push(f(X(lgx)) + "," + f(Y(YMAX))); end = [lgx, YMAX]; break;
      }
      pts.push(f(X(lg)) + "," + f(Y(v)));
    }
    return { svg: '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>', end: end || [3, fn(3)] };
  }
  var DVSUB = '<tspan class="it">m</tspan><tspan class="sub" dy="3">0</tspan><tspan dy="-3">/</tspan>' +
    '<tspan class="it">m</tspan><tspan class="sub" dy="3">pay</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Math.pow(10, v.lg), dv = staged(v.u, x, v.n);
      return { x: x, n: v.n, dv: dv, ideal: v.u * Math.log(x), lim: v.u * Math.log(1 / EPS),
        gain: dv - staged(v.u, x, 1), say: v.n === 1 ? "one" : "many" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      for (k = 4; k <= YMAX; k += 4) {
        out.push(ln("grid", X0, Y(k), X1, Y(k)), tx("num", X0 - 4, Y(k) + 3.5, String(k), "end"));
      }
      out.push(tx("num", X0 - 4, Y0 + 3.5, "0", "end"));
      ["1", "10", "100", "1000"].forEach(function (s, i) { out.push(tx("num", X(i), Y0 + 13, s)); });
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y(YMAX + 0.6)));
      out.push(tx("lab", X0 - 26, 14, 'Δ<tspan class="it">v</tspan> (km/s)', "start"));
      out.push(tx("lab", X1, Y0 + 27, DVSUB, "end"));
      // a low orbit
      var names = [[Y(ORBIT), vi ? "quỹ đạo thấp" : "low orbit", "lab"]];
      out.push(ln("ref", X0, Y(ORBIT), X1, Y(ORBIT)));
      // the rocket equation, dashed; its name over the plot where it leaves the top, or in the margin
      var d = curve("alt", function (lg) { return v.u * lg * Math.LN10; });
      out.push(d.svg);
      var dname = '<tspan class="it">u</tspan> ln(' + DVSUB + '<tspan dy="-3">)</tspan>';
      if (d.end[0] < 3) out.push(tx("lab", Math.min(X(d.end[0]) + 4, W - 74), Y(YMAX) - 6, dname, "start"));
      else names.push([Y(d.end[1]), dname, "lab"]);
      // the stages: the others grey, the live one red
      [1, 2, 3].forEach(function (n) {
        var c = curve(n === v.n ? "path" : "muted", function (lg) { return staged(v.u, Math.pow(10, lg), n); });
        out.push(c.svg);
        names.push([Y(c.end[1]), vi ? n + " tầng" : n === 1 ? "1 stage" : n + " stages", n === v.n ? "lab a" : "lab"]);
      });
      names.sort(function (a, b) { return a[0] - b[0]; });
      for (k = 1; k < names.length; k++) names[k][0] = Math.max(names[k][0], names[k - 1][0] + 12);
      if (names[names.length - 1][0] > Y0 - 2) names[names.length - 1][0] = Y0 - 2;   // above the numbers of the axis
      for (k = names.length - 2; k >= 0; k--) names[k][0] = Math.min(names[k][0], names[k + 1][0] - 12);
      names.forEach(function (q) { out.push(tx(q[2], X1 + 5, q[0] + 3.5, q[1], "start")); });
      if (m.dv <= 20) out.push(circ("dot-a", X(v.lg), Y(m.dv), 3.6));   // above 20 km/s only the readout gives it
      return out.join("");
    },
  };
})());
