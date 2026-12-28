/* Q1, chapter 13, fig:sch-barrier. An electron of energy E (0.05 to 1.95 eV) at a barrier U0 = 2.0 eV high and a
   wide (0.05 to 1.5 nm). The model gives kappa a with kappa = sqrt(K2 (U0 - E)), K2 = 2 m_e/hbar^2 in per eV nm^2,
   the exact transmission T = 1/(1 + U0^2 sinh^2(kappa a)/(4 E (U0 - E))) and the estimate of eq:sch-tunnel,
   est = 16 (E/U0)(1 - E/U0) exp(-2 kappa a), with lgT = log10 T and ratio = est/T. The sentence is thin for
   kappa a < 1, middle for kappa a < 3 and thick beyond. The figure draws log10 T against the width from 0 to 1.5 nm
   for the chosen E, exact (solid) and estimate (dashed, from where it falls below 1), with a dot at the chosen width.
   The constants are those of fig:sch-barrier: h = 6.62607015e-34 J s, m_e = 9.1093837015e-31 kg. */
phbFigure("sch-tunnel", (function () {
  var H0 = 6.62607015e-34, ME = 9.1093837015e-31, EV = 1.602176634e-19, U0 = 2.0;
  var HB = H0 / (2 * Math.PI), K2 = 2 * ME * EV / (HB * HB) * 1e-18;
  var W = 440, H = 240, X0 = 55, X1 = 290, YT = 30, YB = 195, LO = -10;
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
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200b</tspan>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function dot(c, x, y) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="3.5"/>'; }
  function neg(s) { return s.replace("-", "\u2212"); }
  function PX(a) { return X0 + a / 1.5 * (X1 - X0); }
  function PY(lg) { return YT + lg / LO * (YB - YT); }
  function exact(E, a) {
    var s = Math.sinh(Math.sqrt(K2 * (U0 - E)) * a);
    return 1 / (1 + U0 * U0 * s * s / (4 * E * (U0 - E)));
  }
  function est(E, a) { return 16 * E / U0 * (1 - E / U0) * Math.exp(-2 * Math.sqrt(K2 * (U0 - E)) * a); }
  function curve(cls, fn, E, a0) {
    var pts = [], i, a, lg;
    for (i = 0; i <= 300; i += 1) {
      a = a0 + (1.5 - a0) * i / 300;
      lg = Math.max(LO, Math.log10(fn(E, a)));
      pts.push(f(PX(a)) + "," + f(PY(lg)));
    }
    return poly(cls, pts);
  }
  function sci(x, t) {
    var ex = Math.floor(Math.log10(x)), man = x / Math.pow(10, ex);
    if (man >= 9.995) { man /= 10; ex += 1; }
    if (ex === 0) return t.num(x, 2);
    return t.num(man, 2) + " × 10" + sup(neg(t.num(ex, 0)));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ka = Math.sqrt(K2 * (U0 - v.E)) * v.a, T = exact(v.E, v.a), e = est(v.E, v.a);
      return { ka: ka, T: T, est: e, lgT: Math.log10(T), ratio: e / T,
        say: ka < 1 ? "thin" : (ka < 3 ? "middle" : "thick") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x0 = 305;
      var kap = Math.sqrt(K2 * (U0 - v.E)), w0 = Math.max(0, Math.log(est(v.E, 0)) / (2 * kap));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 10));
      [0, 0.5, 1, 1.5].forEach(function (a) {
        out.push(ln("tick", PX(a), YB, PX(a), YB + 4),
          tx("num", PX(a), YB + 16, t.num(a, a === 0 || a === 1 ? 0 : 1)));
      });
      [-10, -8, -6, -4, -2, 0].forEach(function (lg) {
        out.push(ln("tick", X0 - 4, PY(lg), X0, PY(lg)),
          tx("num", X0 - 7, PY(lg) + 3.5, lg === 0 ? "1" : "10" + sup(neg(t.num(lg, 0))), "end"));
      });
      out.push(tx("num", X1 - 22, YB + 30, it("a") + " (nm)", "start"));
      out.push(tx("num", X0 + 6, YT - 12, it("T"), "start"));
      out.push(curve("path", exact, v.E, 0));
      out.push(curve("alt", est, v.E, w0));
      out.push(dot("dot-a", PX(v.a), PY(m.lgT)));
      out.push(tx("lab", x0, 50, it("U") + sub("0") + " = " + t.num(U0, 1) + " eV", "start"));
      out.push(tx("lab a", x0, 75, it("E") + " = " + t.num(v.E, 2) + " eV", "start"));
      out.push(tx("lab a", x0, 100, it("a") + " = " + t.num(v.a, 2) + " nm", "start"));
      out.push(tx("lab a", x0, 125, it("T") + " = " + sci(m.T, t), "start"));
      return out.join("");
    },
  };
})());
