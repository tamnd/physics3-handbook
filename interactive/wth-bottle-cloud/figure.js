/* B1, chapter 11, fig:wth-bottle. The bottle after a fast release from p_1 to p_0 = 101.3 kPa: T_2 = T (p_0/p_1)^(2/7)
   in kelvin, p_v = RH p_s(T) p_0/p_1 with the Magnus p_s = 6.1094 exp(17.625 T/(243.04 + T)) hPa, and the dew point
   T_d = 243.04 u/(17.625 - u), u = ln(p_v/6.1094). Left, the bottle, grey with drops when T_2 < T_d; right, a scale
   from 10 to 36 °C with marks at T, T_d and T_2. */
phbFigure("wth-bottle-cloud", (function () {
  var W = 480, H = 280, P0 = 101.3, E0 = 6.1094, A = 17.625, B = 243.04;
  var SX = 300, SY0 = 250, SY1 = 30, S0 = 10, S1 = 36;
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
  function SY(T) { return SY0 - (SY0 - SY1) * (T - S0) / (S1 - S0); }
  var BODY = [[60, 250], [180, 250], [180, 90], [146, 56], [146, 34], [94, 34], [94, 56], [60, 90]];
  var DROPS = [[78, 110], [120, 130], [160, 100], [90, 170], [140, 190], [105, 220], [165, 160], [75, 230],
    [130, 85], [155, 225], [100, 140], [120, 200]];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t2 = (v.T + 273.15) * Math.pow(P0 / v.p1, 2 / 7) - 273.15, pv = v.rh / 100 * es(v.T) * P0 / v.p1;
      var u = Math.log(pv / E0), td = B * u / (A - u);
      return { t2: t2, pv: pv, td: td, gap: td - t2,
        say: v.p1 <= P0 + 1e-9 ? "none" : t2 < td ? "mist" : "clear" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var mist = m.say === "mist";
      out.push('<polygon class="' + (mist ? "fill-grid" : "bg") + '" points="' +
        BODY.map(function (p) { return p.join(","); }).join(" ") + '"/>');
      out.push('<rect class="fill-soft" x="60" y="228" width="120" height="22"/>');
      out.push('<polygon class="line" points="' + BODY.map(function (p) { return p.join(","); }).join(" ") + '"/>');
      out.push('<rect class="fill-ink" x="92" y="24" width="56" height="10"/>');
      if (mist) {
        for (k = 0; k < DROPS.length; k++) {
          out.push('<circle class="dot" cx="' + DROPS[k][0] + '" cy="' + DROPS[k][1] + '" r="2"/>');
        }
      }
      out.push(tx("lab", 120, 272, mist ? (vi ? "sương" : "mist") : (vi ? "trong" : "clear")));
      // the scale of temperature
      out.push(ln("axis", SX, SY0, SX, SY1));
      for (k = 10; k <= 35; k += 5) {
        out.push(ln("tick", SX - 4, SY(k), SX, SY(k)), tx("num", SX - 8, SY(k) + 4, t.num(k, 0), "end"));
      }
      out.push(tx("num", SX, SY1 - 10, it("T") + " (°C)"));
      var marks = [[v.T, it("T"), "line"], [m.td, it("T") + sub("d"), "ref"], [m.t2, it("T") + sub("2"), "path"]];
      marks.sort(function (a, b) { return b[0] - a[0]; });
      var last = -1e9;
      for (k = 0; k < marks.length; k++) {
        var y = SY(Math.max(S0, Math.min(S1, marks[k][0]))), ly = Math.max(y + 4, last + 16);
        last = ly;
        out.push(ln(marks[k][2], SX, y, SX + 40, y));
        out.push(tx(marks[k][2] === "path" ? "lab a" : "lab", SX + 48, ly, marks[k][1] + " = " +
          t.num(marks[k][0], 1) + " °C", "start"));
      }
      return out.join("");
    },
  };
})());
