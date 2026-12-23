/* F4, chapter 7, fig:sep-mix. A profile on the aluminium rod of ex:sep-aluminium (L = 30 cm, both ends at 0 C,
   D = 9.79e-5 m^2/s, tau1 = L^2/(pi^2 D) = 93.145 s) as a sum of its first five sine modes. The reader sets the
   weights w1 to w5 from -20 K to 20 K and the time t from 0 to 120 s. Mode n is multiplied by exp(-n^2 t/tau1).
   (a) T in C against x in cm, 0 to 30 cm and -25 to 45 C: the start (dashed) and the profile at t (accent), cut at
   the frame. (b) The weights at t (accent bars) and at the start (dashed outlines), -20 to 20 K.
   Computed from the formula, not simulated. At the start, w = (20, 0, 8, 0, 5) K and t = 5 s, the figure is the
   still picture figs/F4/f4-07-mix.py: the middle reads 15.326 C, and mode 1 by itself gives 18.955 C. */
phbFigure("sep-modes", (function () {
  var W = 400, H = 240;
  var TAU1 = 0.09 / (Math.PI * Math.PI * 9.79e-5), TMAX = 120, LCM = 30;
  var AX0 = 40, AX1 = 236, AT = 30, AB = 200, Y0 = -25, Y1 = 45;   // (a)
  var BX0 = 290, BX1 = 388, BT = 30, BB = 200, WM = 20;             // (b)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function weights(v) { return [v.w1, v.w2, v.w3, v.w4, v.w5].map(function (w) { return clamp(Number(w) || 0, -WM, WM); }); }
  function at(w, t) { return w.map(function (wn, k) { return wn * Math.exp(-(k + 1) * (k + 1) * t / TAU1); }); }
  function temp(b, x) {                                              // x in cm
    var s = 0, k;
    for (k = 0; k < b.length; k++) { s += b[k] * Math.sin((k + 1) * Math.PI * x / LCM); }
    return s;
  }
  function PX(x) { return AX0 + (AX1 - AX0) * x / LCM; }
  function PY(y) { return AB - (AB - AT) * (clamp(y, Y0, Y1) - Y0) / (Y1 - Y0); }
  function QX(n) { return BX0 + (BX1 - BX0) * (n - 0.4) / 5.2; }
  function QY(w) { return BB - (BB - BT) * (w + WM) / (2 * WM); }
  function profile(b) {
    var n = 300, pts = [], k, x;
    for (k = 0; k <= n; k++) { x = LCM * k / n; pts.push(f(PX(x)) + "," + f(PY(temp(b, x)))); }
    return pts.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = weights(v), t = clamp(Number(v.t) || 0, 0, TMAX), b = at(w, t), rest = 0, k, say;
      for (k = 1; k < 5; k++) { rest += Math.abs(b[k]); }
      if (t === 0) { say = "start"; }
      else if (rest >= 0.1) { say = "mixed"; }
      else if (Math.abs(b[0]) > 0) { say = "first"; }
      else { say = "gone"; }
      return { mid: temp(b, LCM / 2), first: b[0], rest: rest, say: say };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var w = weights(v), t = clamp(Number(v.t) || 0, 0, TMAX), b = at(w, t);
      // (a) the profiles
      [-20, 20, 40].forEach(function (y) {
        out.push(ln("grid", AX0, PY(y), AX1, PY(y)), tx("num", AX0 - 4, PY(y) + 3.5, minus(String(y)), "end"));
      });
      out.push(tx("num", AX0 - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", AX0, PY(0), AX1, PY(0)), ln("axis", AX0, AB, AX0, AT));
      [0, 10, 20, 30].forEach(function (x) {
        out.push(ln("tick", PX(x), PY(0), PX(x), PY(0) - 4), tx("num", PX(x), AB + 13, String(x)));
      });
      out.push(tx("lab", AX1, AB + 27, it("x") + " (cm)", "end"), tx("lab", AX0 + 6, AT - 6, it("T") + " (°C)", "start"));
      out.push('<polyline class="ref" points="' + profile(w) + '"/>');
      out.push('<polyline class="path" points="' + profile(b) + '"/>');
      // (b) the weights
      [-20, -10, 10, 20].forEach(function (q) {
        out.push(ln("grid", QX(0.4), QY(q), QX(5.6), QY(q)), tx("num", QX(0.4) - 4, QY(q) + 3.5, minus(String(q)), "end"));
      });
      out.push(tx("num", QX(0.4) - 4, QY(0) + 3.5, "0", "end"));
      out.push(ln("axis", QX(0.4), QY(0), QX(5.6), QY(0)), ln("axis", QX(0.4), BB, QX(0.4), BT));
      b.forEach(function (bn, k) {
        var n = k + 1, x0 = QX(n - 0.3), x1 = QX(n + 0.3), y0 = QY(0);
        out.push('<polygon class="fill-a" points="' + f(x0) + "," + f(y0) + " " + f(x1) + "," + f(y0) + " " +
          f(x1) + "," + f(QY(bn)) + " " + f(x0) + "," + f(QY(bn)) + '"/>');
        out.push('<polyline class="ref" points="' + f(x0) + "," + f(y0) + " " + f(x0) + "," + f(QY(w[k])) + " " +
          f(x1) + "," + f(QY(w[k])) + " " + f(x1) + "," + f(y0) + '"/>');
        out.push(tx("num", QX(n), BB + 13, String(n)));
      });
      out.push(tx("lab", QX(5.6), BB + 27, it("n"), "end"));
      out.push(tx("lab", QX(0.4) + 6, BT - 6, it("b") + '<tspan class="sub" dy="3">' + it("n") + '</tspan><tspan dx="3" dy="-3">(K)</tspan>', "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("t") + " = " + tr.num(t, 0) + " s", "end"));
      return out.join("");
    },
  };
})());
