/* B1, chapter 11, fig:wth-saturation. The saturation curve of the Magnus formula, p_s = 6.1094 exp(17.625 T /
   (243.04 + T)) hPa, from 0 to 40 °C and from 0 to 80 hPa, as the still picture; the air at (T, RH p_s) and the dew
   point T_d = 243.04 g / (17.625 - g), g = ln RH + 17.625 T / (243.04 + T) (eq:wth-dew-point). The words "near"
   apply when T - T_d is under 2 K. */
phbFigure("wth-dew-point", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 400, YT = 18, YB = 228, T1 = 40, PMAX = 80;
  var E0 = 6.1094, A = 17.625, B = 243.04;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function es(T) { return E0 * Math.exp(A * T / (B + T)); }
  function PX(T) { return X0 + (X1 - X0) * T / T1; }
  function PY(p) { return YB - (YB - YT) * p / PMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ps = es(v.T), g = Math.log(v.rh / 100) + A * v.T / (B + v.T), td = B * g / (A - g);
      return { ps: ps, pv: v.rh / 100 * ps, td: td, gap: v.T - td, say: v.T - td < 2 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var pts = [];
      for (k = 0; k <= 80; k += 20) {
        out.push(ln("grid", X0, PY(k), X1, PY(k)), tx("num", X0 - 6, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 40; k += 10) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 16, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("T") + " (°C)", "end"));
      out.push(tx("num", X0 + 6, YT + 10, it("p") + " (hPa)", "start"));
      for (k = 0; k <= 80; k++) pts.push(f(PX(k / 2)) + "," + f(PY(es(k / 2))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab a", PX(34), PY(es(38)), it("p") + sub("s") + "(" + it("T") + ")", "end"));
      var xa = PX(v.T), ya = PY(m.pv), xd = PX(Math.max(m.td, 0));
      out.push(ln("ref", xa, PY(m.ps), xa, ya));
      if (m.td >= 0) out.push(ln("ref", xa, ya, xd, ya), ln("ref", xd, ya, xd, YB));
      out.push('<circle class="dot" cx="' + f(xa) + '" cy="' + f(PY(m.ps)) + '" r="3.5"/>');
      out.push('<circle class="dot-a" cx="' + f(xa) + '" cy="' + f(ya) + '" r="4.5"/>');
      out.push(tx("lab", xa + 8, Math.min(ya + 16, YB - 6), vi ? "không khí" : "the air", "start"));
      if (m.td >= 0) {
        out.push(tx("lab", m.td < 15 ? xd + 6 : xd - 6, YB - 8, it("T") + sub("d") + " = " + t.num(m.td, 1) + " °C",
          m.td < 15 ? "start" : "end"));
      }
      return out.join("");
    },
  };
})());
