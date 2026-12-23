/* F4, chapter 5, fig:lpl-pulse. A pulse is a step on and a step off, so the response of an RC circuit to it is the
   difference of two shifted step responses. R = 1.0 kOhm and C = 1.0 uF give tau = RC = 1.0 ms; the input is 5 V from
   t = d to t = d + T, and the capacitor starts at 0 V. The reader sets the delay d and the length T.
   (a) The input pulse (ink) for t from 0 to 8 ms.
   (b) The step response from d, 5 (1 - e^(-(t - d)/tau)) for t > d (dashed, above the axis), minus the step response
   from d + T (dashed, below the axis), and their difference v_C (accent). The peak is 5 (1 - e^(-T/tau)) at the end
   of the pulse, and 1 ms later v_C has fallen by the factor e. Computed from a formula, not simulated. At the start,
   d = 1 ms and T = 1 ms, the figure is the still picture figs/F4/f4-05-pulse.py: peak 3.1606 V at 2 ms, and
   1.1627 V at 3 ms. */
phbFigure("pulse", (function () {
  var W = 400, H = 240, V0 = 5, TAU = 1, TMAX = 8;
  var X0 = 44, X1 = 388;
  var AT = 30, AB = 70;                     // (a): v from 0 to 6 V
  var BT = 104, BB = 206, BMAX = 6;         // (b): v from -6 to 6 V

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function PX(x) { return X0 + (X1 - X0) * x / TMAX; }
  function AY(y) { return AB - (AB - AT) * y / 6; }
  function BY(y) { return (BT + BB) / 2 - (BB - BT) / 2 * y / BMAX; }
  function step(t, d) { return t > d ? V0 * (1 - Math.exp(-(t - d) / TAU)) : 0; }
  function clamp(v) {
    return { d: Math.max(0, Math.min(3, v.d)), T: Math.max(0.1, Math.min(4, v.T)) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = clamp(v), pk = V0 * (1 - Math.exp(-c.T / TAU));
      return { peak: pk, tpeak: c.d + c.T, after: pk * Math.exp(-1 / TAU),
               say: c.T < TAU ? "short" : c.T > 3 * TAU ? "long" : "mid" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var c = clamp(v), d = c.d, e = c.d + c.T, vi = t.lang === "vi";
      // (a) the input
      out.push(ln("grid", PX(0), AY(5), PX(TMAX), AY(5)));
      out.push(ln("axis", PX(0), AB, PX(TMAX), AB), ln("axis", PX(0), AB, PX(0), AT - 6));
      out.push(tx("num", PX(0) - 4, AY(5) + 3.5, "5", "end"), tx("num", PX(0) - 4, AB + 3.5, "0", "end"));
      for (k = 1; k <= TMAX; k++) out.push(ln("tick", PX(k), AB, PX(k), AB - 3));
      out.push(poly("line", [PX(0), PX(d), PX(d), PX(e), PX(e), PX(TMAX)].map(function (x, i) {
        return f(x) + "," + f(i === 0 || i === 1 || i === 4 || i === 5 ? AY(0) : AY(V0));
      })));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", PX(0) + 6, AT - 10, (vi ? "vào" : "input") + " (V)",
        "start"));
      // (b) the two steps and their difference
      for (k = -6; k <= 6; k += 2) {
        if (k) out.push(ln("grid", PX(0), BY(k), PX(TMAX), BY(k)));
        out.push(tx("num", PX(0) - 4, BY(k) + 3.5, k < 0 ? "−" + String(-k) : String(k), "end"));
      }
      out.push(ln("axis", PX(0), BY(0), PX(TMAX), BY(0)), ln("axis", PX(0), BB, PX(0), BT));
      out.push(ln("axis", PX(0), BB, PX(TMAX), BB));
      for (k = 0; k <= TMAX; k++) {
        out.push(ln("tick", PX(k), BB, PX(k), BB - 4), tx("num", PX(k), BB + 13, String(k)));
      }
      out.push(tx("lab", PX(TMAX), BB + 27, it("t") + " (ms)", "end"), tx("lab", 8, BT - 12, "(b)", "start"));
      out.push(tx("lab", PX(0) + 6, BT - 6, it("v") + " (V)", "start"));
      var n = 640, up = [], dn = [], vc = [];
      for (k = 0; k <= n; k++) {
        var tt = TMAX * k / n, a = step(tt, d), b = step(tt, e);
        up.push(f(PX(tt)) + "," + f(BY(a)));
        dn.push(f(PX(tt)) + "," + f(BY(-b)));
        vc.push(f(PX(tt)) + "," + f(BY(a - b)));
      }
      out.push(poly("alt", up), poly("alt", dn), poly("path", vc));
      // a key above (b): the dashed steps and the accent difference
      var ky = BT - 12, kx = PX(TMAX) - 150;
      out.push(ln("alt", kx, ky - 3.5, kx + 18, ky - 3.5), tx("lab", kx + 22, ky, vi ? "hai bậc thang" : "two steps",
        "start"));
      out.push(ln("path", kx + 104, ky - 3.5, kx + 122, ky - 3.5), tx("lab", kx + 126, ky, it("v") +
        '<tspan class="sub" dy="2">C</tspan>', "start"));
      out.push(tx("lab a", PX(TMAX), 14, it("d") + " = " + t.num(d, 1) + " ms, " + it("T") + " = " +
        t.num(c.T, 1) + " ms", "end"));
      return out.join("");
    },
  };
})());
