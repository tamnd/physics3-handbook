/* B1, chapter 11, fig:wth-crossing. The temperature of a rising parcel, T - Gamma z with Gamma = g/c_p, and its dew
   point, T_d - Gamma_d z, against the height z from 0 to 3 km, with Gamma_d of eq:wth-dew-lapse at T_d for a layer at
   27 °C. They meet at the cloud base. G, M and R are those of figs/B1/_b1_07.py. */
phbFigure("wth-parcel", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 420, YT = 18, YB = 228, TA = 0, TB = 40, ZMAX = 3;
  var G = 9.80665, M = 0.0289644, R = 8.314462618, A = 17.625, B = 243.04;
  var GD = G / (3.5 * R / M) * 1000;            // K/km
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
  function dewLapse(td) { return M * G / (R * 300.15) * (B + td) * (B + td) / (A * B) * 1000; }
  function PX(T) { return X0 + (X1 - X0) * (T - TA) / (TB - TA); }
  function PY(z) { return YB - (YB - YT) * z / ZMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var td = Math.min(v.td, v.T), gd = dewLapse(td), zc = (v.T - td) / (GD - gd);
      return { zc: 1000 * zc, rule: 125 * (v.T - td), tc: v.T - GD * zc,
        say: zc <= 0 ? "fog" : zc > ZMAX ? "high" : "base" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var td = Math.min(v.td, v.T), gd = dewLapse(td), zc = m.zc / 1000, zt = Math.min(zc, ZMAX);
      for (k = 0; k <= 3; k++) {
        out.push(ln("grid", X0, PY(k), X1, PY(k)), tx("num", X0 - 6, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 40; k += 10) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 16, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("T") + " (°C)", "end"));
      out.push(tx("num", X0, YT - 8, it("z") + " (km)", "start"));
      // the parcel: solid up to the base, dotted above it; the dew point line
      // both lines stop at the top of the picture or at 0 °C, its left edge
      var z1 = Math.min(ZMAX, v.T / GD), z2 = Math.min(ZMAX, td / gd);
      out.push(ln("path", PX(v.T), PY(0), PX(v.T - GD * zt), PY(zt)));
      if (zt < z1) out.push(ln("alt", PX(v.T - GD * zt), PY(zt), PX(v.T - GD * z1), PY(z1)));
      out.push(ln("line", PX(td), PY(0), PX(td - gd * z2), PY(z2)));
      out.push(zc > 0
        ? tx("lab a", PX(v.T - GD * 0.25) + 8, PY(0.25), it("T"), "start")
        : tx("lab a", PX(v.T - GD * 0.5) - 6, PY(0.5) + 12, it("T"), "end"));
      out.push(zc > 0
        ? tx("lab", PX(td - gd * 0.25) - 8, PY(0.25), it("T") + sub("d"), "end")
        : tx("lab", PX(td - gd * 0.75) + 8, PY(0.75), it("T") + sub("d"), "start"));
      if (zc > 0 && zc <= ZMAX) {
        out.push(ln("ref", X0, PY(zc), X1, PY(zc)));
        out.push('<circle class="dot-a" cx="' + f(PX(m.tc)) + '" cy="' + f(PY(zc)) + '" r="4.5"/>');
        out.push(tx("lab", m.tc > 22 ? X0 + 6 : X1, PY(zc) - 6, (vi ? "chân mây, " : "cloud base, ") +
          t.num(m.zc, 0) + " m", m.tc > 22 ? "start" : "end"));
      }
      return out.join("");
    },
  };
})());
