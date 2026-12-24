/* B1, chapter 6, fig:cok-slab-profiles. A slab of thickness L, at T0 = 5 °C everywhere at t = 0, with both faces
   held at Ts = 60 °C from t = 0, as the steak in the water bath of ex:cok-steak, with D = 1.4e-7 m^2/s. With x from
   the centre and theta = (T - Ts)/(T0 - Ts) the temperature is the series eq:cok-slab-series,
       theta = sum_{n >= 0} 4 (-1)^n / ((2n + 1) pi) cos((2n + 1) pi x / L) exp(-(2n + 1)^2 pi^2 D t / L^2),
   summed until the exponent passes 40. The reader sets L and the time t. The centre reaches Tc = 55 °C at
   t = L^2/(pi^2 D) ln((4/pi) (Ts - T0)/(Ts - Tc)) (eq:cok-slab-time). Left: T across the slab and the water at Ts
   on both sides, to one scale in cm. Right: the temperature at the centre against the time, with the slab of 2 cm
   dashed for comparison: a slab twice as thick takes four times as long. */
phbFigure("cok-slab", (function () {
  var W = 480, H = 240, YT = 30, YB = 204, TM = 70;
  var XL0 = 40, XL1 = 214, XR0 = 270, XR1 = 440, TMAX = 90;   // left: -2.5 to 2.5 cm; right: 0 to 90 min
  var D = 1.4e-7, T0 = 5, TS = 60, TC = 55;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // theta at xf = x/L from the centre (|xf| <= 1/2) and s = D t / L^2, from the series
  function theta(xf, s) {
    if (s <= 0) return Math.abs(xf) < 0.5 ? 1 : 0;
    var tot = 0, n, j;
    for (n = 0; n < 2000; n++) {
      j = 2 * n + 1;
      if (j * j * Math.PI * Math.PI * s > 40) break;
      tot += 4 * (n % 2 ? -1 : 1) / (j * Math.PI) * Math.cos(j * Math.PI * xf) * Math.exp(-j * j * Math.PI * Math.PI * s);
    }
    return Math.min(1, Math.max(0, tot));
  }
  function temp(th) { return TS + (T0 - TS) * th; }
  function PY(T) { return YB - (YB - YT) * T / TM; }
  function PXL(x) { return XL0 + (XL1 - XL0) * (x + 2.5) / 5; }    // x in cm from the centre
  function PXR(t) { return XR0 + (XR1 - XR0) * t / TMAX; }         // t in min

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = v.L / 100, s = D * v.t * 60 / (L * L), tc = temp(theta(0, s));
      var t55 = L * L / (Math.PI * Math.PI * D) * Math.log(4 / Math.PI * (TS - T0) / (TS - TC)) / 60;
      return { tc: tc, t55: t55, td: L * L / D / 60, say: tc >= TC ? "done" : "cold" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var L = v.L / 100, s = D * v.t * 60 / (L * L);
      // left: the slab, the water on both sides and T across
      out.push('<rect class="fill-grid" x="' + f(PXL(-v.L / 2)) + '" y="' + YT + '" width="' +
        f(PXL(v.L / 2) - PXL(-v.L / 2)) + '" height="' + (YB - YT) + '"/>');
      for (k = 0; k <= 3; k++) out.push(ln("grid", XL0, PY(20 * k), XL1, PY(20 * k)));
      for (k = 0; k <= 3; k++) out.push(tx("num", XL0 - 4, PY(20 * k) + 3.5, String(20 * k), "end"));
      for (k = -2; k <= 2; k++) {
        out.push(ln("tick", PXL(k), YB, PXL(k), YB + 3), tx("num", PXL(k), YB + 13, k < 0 ? "−" + (-k) : String(k)));
      }
      out.push(ln("ref", XL0, PY(TC), XL1, PY(TC)));
      var pts = [f(XL0) + "," + f(PY(TS)), f(PXL(-v.L / 2)) + "," + f(PY(TS))];
      for (k = 0; k <= 120; k++) {
        var xf = -0.5 + k / 120;
        pts.push(f(PXL(xf * v.L)) + "," + f(PY(temp(k === 0 || k === 120 ? 0 : theta(xf, s)))));
      }
      pts.push(f(XL1) + "," + f(PY(TS)));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot" cx="' + f(PXL(0)) + '" cy="' + f(PY(m.tc)) + '" r="3.5"/>');
      out.push(ln("axis", XL0, YB, XL1, YB), ln("axis", XL0, YB, XL0, YT - 6));
      out.push(tx("lab", XL0 + 4, YT - 10, it("T") + " (°C)", "start"));
      out.push(tx("lab", XL1, YB + 28, it("x") + " (cm)", "end"));
      out.push(tx("num", PXL(0), YT + 8, vi ? "bít tết" : "steak"));
      out.push(tx("num", XL1 - 2, PY(TS) - 5, it("T") + sub("s") + " = " + TS + " °C", "end"));

      // right: the centre against the time, for this L and for 2 cm
      for (k = 0; k <= 3; k++) out.push(ln("grid", XR0, PY(20 * k), XR1, PY(20 * k)));
      for (k = 0; k <= 3; k++) out.push(tx("num", XR0 - 4, PY(20 * k) + 3.5, String(20 * k), "end"));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", PXR(30 * k), YB, PXR(30 * k), YB + 3));
        if (k > 0) out.push(tx("num", PXR(30 * k), YB + 13, String(30 * k)));
      }
      out.push(ln("ref", XR0, PY(TC), XR1, PY(TC)), tx("num", XR1 + 6, PY(TC) + 3.5, String(TC), "start"));
      var a = [], b = [];
      for (k = 0; k <= 180; k++) {
        var tm = TMAX * k / 180;
        a.push(f(PXR(tm)) + "," + f(PY(temp(theta(0, D * tm * 60 / 4e-4)))));
        b.push(f(PXR(tm)) + "," + f(PY(temp(theta(0, D * tm * 60 / (L * L))))));
      }
      if (Math.abs(v.L - 2) > 1e-6) {
        out.push('<polyline class="alt" points="' + a.join(" ") + '"/>');
        if (v.L < 2) out.push(tx("num", PXR(3.5) + 6, PY(temp(theta(0, D * 210 / 4e-4))) + 4, "2 cm", "start"));
        else out.push(tx("num", PXR(75), PY(TS) - 5, "2 cm"));
      }
      out.push('<polyline class="path" points="' + b.join(" ") + '"/>');
      if (m.t55 <= TMAX) {
        out.push(ln("muted", PXR(m.t55), PY(TC), PXR(m.t55), YB));
        out.push('<circle class="dot-a" cx="' + f(PXR(m.t55)) + '" cy="' + f(PY(TC)) + '" r="3"/>');
      }
      out.push('<circle class="dot" cx="' + f(PXR(v.t)) + '" cy="' + f(PY(m.tc)) + '" r="3.5"/>');
      out.push(ln("axis", XR0, YB, XR1, YB), ln("axis", XR0, YB, XR0, YT - 6));
      out.push(tx("num", XR0 + 4, YT - 10, it("T") + sub("c") + " (°C)", "start"));
      out.push(tx("lab", XR1, YB + 28, it("t") + " (min)", "end"));
      out.push(tx("num", XR1, YT - 10, it("L") + " = " + t.num(v.L, 1) + " cm", "end"));
      return out.join("");
    },
  };
})());
