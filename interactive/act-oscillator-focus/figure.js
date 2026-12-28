/* M3, chapter 3, fig:act-second-variation. The oscillator of ex:act-oscillator: m = 1.0 kg, omega_0 = pi rad/s, a
   period of 2.0 s. The reader sets the time T of the true path; the figure gives the change of the action for the
   bends eps sin(n pi t/T), divided by eps^2, from eq:act-osc-bend, Delta S_n/eps^2 = (m T/4)(n^2 pi^2/T^2 -
   omega_0^2), for n = 1, 2 and 3. The bend n lowers the action when n pi/omega_0 < T, that is when T is longer than
   n seconds here; at T = n pi/omega_0 it leaves the action unchanged at second order (a kinetic focus). The plot
   shows the three curves against T, the line at the reader's T and the dots on it. */
phbFigure("act-oscillator-focus", (function () {
  var M = 1.0, W0 = Math.PI, HALF = Math.PI / W0;
  var W = 360, H = 200, X0 = 40, X1 = 300, YT = 22, YB = 172, TMAX = 3.5, YMIN = -8, YMAX = 12;
  var COL = ["", "path", "line", "alt"], TXT = ["", "num a", "num", "num"];
  function PX(T) { return X0 + (X1 - X0) * T / TMAX; }
  function PY(y) { return YB - (YB - YT) * (y - YMIN) / (YMAX - YMIN); }
  function bend(n, T) { return M * T / 4 * (n * n * Math.PI * Math.PI / (T * T) - W0 * W0); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.T / HALF, nf = Math.round(r), neg = 0, n;
      for (n = 1; n <= 3; n++) if (n < r - 1e-9) neg++;
      var say = nf >= 1 && Math.abs(r - nf) < 1e-6 ? "focus" : neg === 0 ? "minimum" : "saddle";
      return { D1: bend(1, v.T), D2: bend(2, v.T), D3: bend(3, v.T), neg: neg, nf: nf, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, n;
      for (k = YMIN; k <= YMAX; k += 4) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        out.push(tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 + 4, YT - 8, "Δ" + it("S") + sub(it("n")) + "/" + it("ε") + "²  (J s/m²)", "start"));
      out.push(tx("num", X1, YB + 27, it("T") + " (s)", "end"));
      // the three curves, from where they enter the plot at the top
      for (n = 1; n <= 3; n++) {
        var p = [];
        for (k = 1; k <= 350; k++) {
          var T = k / 100, y = bend(n, T);
          if (y <= YMAX && y >= YMIN) p.push(f(PX(T)) + "," + f(PY(y)));
        }
        out.push('<polyline class="' + COL[n] + '" points="' + p.join(" ") + '"/>');
        out.push(tx(TXT[n], X1 + 6, PY(Math.max(YMIN + 1, Math.min(YMAX, bend(n, TMAX)))) + 3.5,
          it("n") + " = " + t.num(n, 0), "start"));
      }
      // the reader's T and the dots on it
      out.push(ln("ref", PX(v.T), YT, PX(v.T), YB));
      var ys = [m.D1, m.D2, m.D3];
      for (n = 1; n <= 3; n++) {
        if (ys[n - 1] <= YMAX && ys[n - 1] >= YMIN) out.push(circ("dot-a", PX(v.T), PY(ys[n - 1]), 3.2));
      }
      out.push(tx("num a", PX(Math.min(v.T, 2.85)), YB + 27, it("T") + " = " + t.num(v.T, 2) + " s"));   // under the axis
      return out.join("");
    },
  };
})());
