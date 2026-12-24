/* B1, chapter 6, fig:cok-egg-profile. The model egg of sec:cok-egg: a sphere of water of the mass m, so
   R = (3m/(4 pi rho))^(1/3) with rho = 1000 kg/m^3, and D = 1.5e-7 m^2/s, at T0 at t = 0 with its surface held at the
   water temperature Tw from t = 0. With theta = (T - Tw)/(T0 - Tw) and tau = R^2/(pi^2 D),
       theta(r, t) = sum_{n >= 1} 2 (-1)^(n + 1) (R/(n pi r)) sin(n pi r/R) exp(-n^2 t/tau)
   (eq:cok-sphere-series), summed to n = 200 or until the exponent passes 45. The egg is soft-boiled when the edge of
   the yolk, r = 0.34^(1/3) R = 0.70 R, reaches 63 °C, from the full series by bisection, as figs/B1/_b1_06.py. It
   is hard-boiled when the centre reaches 85 °C, at t = tau ln(2 (Tw - T0)/(Tw - 85 °C)) by the first term
   (eq:cok-egg-time), as the text and its exercises use; the full series differs by 2 s at most. The reader sets m, T0 and Tw. Left: the egg in section,
   the left half at the soft time and the right half at the hard time, shaded where it is above 63 °C and darker
   above 85 °C, with the yolk dashed. Right: the temperature against r at the two times. */
phbFigure("cok-egg", (function () {
  var W = 480, H = 240, CX = 106, CY = 116, SC = 30;       // SC px per cm in the section
  var X0 = 268, X1 = 448, YT = 30, YB = 204, RM = 2.8, TM = 120;
  var D = 1.5e-7, RHO = 1000, YOLK = Math.pow(0.34, 1 / 3), TSOFT = 63, THARD = 85;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sphere(rf, s) {             // theta at r = rf R and t = s tau
    var tot = 0, k, g;
    for (k = 1; k <= 200; k++) {
      if (k * k * s > 45) break;
      g = rf < 1e-9 ? 1 : Math.sin(k * Math.PI * rf) / (k * Math.PI * rf);
      tot += 2 * (k % 2 ? 1 : -1) * g * Math.exp(-k * k * s);
    }
    return tot;
  }
  function stime(rf, th) {             // t/tau at which theta at rf falls to th
    var lo = 1e-4, hi = 20, mid, i;
    for (i = 0; i < 100; i++) {
      mid = (lo + hi) / 2;
      if (sphere(rf, mid) > th) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }
  function front(s, th) {              // the radius rf at which theta = th at the time s; theta falls outwards
    if (sphere(0, s) <= th) return 0;
    var lo = 0, hi = 1, mid, i;
    for (i = 0; i < 40; i++) {
      mid = (lo + hi) / 2;
      if (sphere(mid, s) > th) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }
  function half(r, side, c, op) {      // a half disc, on the left (side -1) or the right (side 1)
    return '<path class="' + c + '"' + (op ? ' fill-opacity="' + op + '"' : "") + ' d="M ' + f(CX) + " " + f(CY - r) +
      " A " + f(r) + " " + f(r) + " 0 0 " + (side > 0 ? 1 : 0) + " " + f(CX) + " " + f(CY + r) + ' Z"/>';
  }
  function PX(r) { return X0 + (X1 - X0) * r / RM; }
  function PY(T) { return YB - (YB - YT) * T / TM; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = Math.pow(3 * v.m / 1000 / (4 * Math.PI * RHO), 1 / 3), tau = R * R / (Math.PI * Math.PI * D);
      var ss = stime(YOLK, (v.tw - TSOFT) / (v.tw - v.t0)), sh = Math.log(2 * (v.tw - v.t0) / (v.tw - THARD));
      return { R: 100 * R, ts: tau * ss / 60, th: tau * sh / 60, tau: tau / 60, ss: ss, sh: sh,
        say: v.tw < 95 ? "slow" : "boil" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, j;
      var rp = SC * m.R, times = [m.ss, m.sh];
      // the section: the left half at the soft time, the right half at the hard time
      for (j = 0; j < 2; j++) {
        var side = j ? 1 : -1, s = times[j];
        var r63 = rp * front(s, (v.tw - TSOFT) / (v.tw - v.t0)), r85 = rp * front(s, (v.tw - THARD) / (v.tw - v.t0));
        out.push(half(rp, side, "bg"));
        if (r63 < rp - 0.2) out.push(half(rp, side, "fill-a", 0.3));
        if (r85 < rp - 0.2) out.push(half(rp, side, "bg"), half(rp, side, "fill-a", 0.6));
        if (r85 > 0.2 && r85 < rp - 0.2) out.push(half(r85, side, "bg"), half(r85, side, "fill-a", 0.3));
        if (r63 > 0.2) out.push(half(r63, side, "bg"));
      }
      out.push('<circle class="ref" cx="' + CX + '" cy="' + CY + '" r="' + f(YOLK * rp) + '"/>');
      out.push('<circle class="line" cx="' + CX + '" cy="' + CY + '" r="' + f(rp) + '"/>');
      out.push(ln("line", CX, CY - rp, CX, CY + rp));
      out.push(tx("num", CX - 8, 222, (vi ? "lòng đào " : "soft ") + t.num(m.ts, 1) + " min", "end"));
      out.push(tx("num", CX + 8, 222, (vi ? "chín " : "hard ") + t.num(m.th, 1) + " min", "start"));
      out.push('<rect class="fill-a" fill-opacity="0.3" x="10" y="8" width="10" height="10"/>');
      out.push(tx("num", 24, 17, (vi ? "trên " : "above ") + TSOFT + " °C", "start"));
      out.push('<rect class="fill-a" fill-opacity="0.6" x="104" y="8" width="10" height="10"/>');
      out.push(tx("num", 118, 17, (vi ? "trên " : "above ") + THARD + " °C", "start"));

      // the profiles: the water beyond R, the lines of 63 and 85 °C and the edge of the yolk
      out.push('<rect class="fill-grid" x="' + f(PX(m.R)) + '" y="' + YT + '" width="' + f(X1 - PX(m.R)) +
        '" height="' + (YB - YT) + '"/>');
      for (k = 0; k <= 6; k++) out.push(ln("grid", X0, PY(20 * k), X1, PY(20 * k)));
      for (k = 0; k <= 6; k++) out.push(tx("num", X0 - 4, PY(20 * k) + 3.5, String(20 * k), "end"));
      for (k = 1; k <= 5; k++) out.push(ln("tick", PX(0.5 * k), YB, PX(0.5 * k), YB + 3), tx("num", PX(0.5 * k), YB + 13, t.num(0.5 * k, 1)));
      out.push(ln("muted", X0, PY(TSOFT), PX(m.R), PY(TSOFT)), ln("muted", X0, PY(THARD), PX(m.R), PY(THARD)));
      out.push(ln("ref", PX(YOLK * m.R), YT, PX(YOLK * m.R), YB));
      for (j = 0; j < 2; j++) {
        var pts = [];
        for (k = 0; k <= 100; k++) pts.push(f(PX(m.R * k / 100)) + "," + f(PY(v.tw + (v.t0 - v.tw) * sphere(k / 100, times[j]))));
        pts.push(f(X1) + "," + f(PY(v.tw)));
        out.push('<polyline class="' + (j ? "path" : "line") + '" points="' + pts.join(" ") + '"/>');
      }
      out.push('<circle class="dot" cx="' + f(PX(YOLK * m.R)) + '" cy="' + f(PY(TSOFT)) + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(PX(0)) + '" cy="' + f(PY(THARD)) + '" r="3"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 10, it("T") + " (°C)", "start"));
      out.push(tx("lab", X1, YB + 28, it("r") + " (cm)", "end"));
      out.push(tx("num", PX(m.R) + 3, YB - 6, it("R"), "start"));
      out.push(tx("num", X1, YT - 10, it("R") + " = " + t.num(m.R, 2) + " cm", "end"));
      return out.join("");
    },
  };
})());
