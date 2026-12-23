/* T1, chapter 4, fig:cal-heating-curve. A mass m of ice from theta0 on a heater of 2.0 kW, with no heat lost, at the
   pressure of the air. The heat P t that the heater has given by the time t goes first into the ice (2100 J/(kg K)),
   then into the melting (L_f = 334 kJ/kg), the water (4186 J/(kg K)) and the boiling (L_v = 2256 kJ/kg), as in the
   still program figs/T1/t1-04-heating-curve.py. The whole curve is dashed; the part up to t is in the accent colour,
   with a dot at t. At the start values (1.0 kg from -20 °C, t = 1600 s) it is the still picture. */
phbFigure("cal-heating-curve", (function () {
  var P = 2000, CI = 2100, CW = 4186, LF = 334e3, LV = 2256e3, TMAX = 2400;
  var W = 380, H = 232, GX0 = 40, GX1 = 362, YB = 200, YT = 26, YLO = -40, YHI = 110;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(s) { return GX0 + (GX1 - GX0) * Math.min(s, TMAX) / TMAX; }
  function Y(T) { return YB - (YB - YT) * (T - YLO) / (YHI - YLO); }
  // the ends of the four stages, in seconds
  function ends(v) {
    var t1 = v.m * CI * (0 - v.theta0) / P, t2 = t1 + v.m * LF / P, t3 = t2 + v.m * CW * 100 / P;
    return [t1, t2, t3, t3 + v.m * LV / P];
  }
  // the temperature at the time s
  function temp(v, e, s) {
    if (s <= e[0]) return v.theta0 + P * s / (v.m * CI);
    if (s <= e[1]) return 0;
    if (s <= e[2]) return P * (s - e[1]) / (v.m * CW);
    return 100;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = ends(v), s = v.t, ice = 0, steam = 0, say;
      if (s <= e[0]) { ice = v.m; say = "ice-warms"; }
      else if (s <= e[1]) { ice = v.m * (e[1] - s) / (e[1] - e[0]); say = "melting"; }
      else if (s <= e[2]) { say = "water-warms"; }
      else if (s < e[3]) { steam = v.m * (s - e[2]) / (e[3] - e[2]); say = "boiling"; }
      else { steam = v.m; say = "steam"; }
      return { theta: temp(v, e, Math.min(s, e[3])), ice: ice, steam: steam, q: P * Math.min(s, e[3]) / 1000,
        t1: Math.round(e[0]), t2: Math.round(e[1]), t3: Math.round(e[2]), t4: Math.round(e[3]),
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var e = ends(v), k, all = [], now = [], s = Math.min(v.t, e[3]);
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= TMAX; k += 400) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = YLO; k <= 100; k += 20) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(ln("ref", GX0, Y(0), GX1, Y(0)));
      out.push(tx("lab", GX0 - 6, YT - 14, it("θ") + " (°C)", "start"));
      out.push(tx("lab", GX1, YB + 28, it("t") + " (s)", "end"));
      all.push(f(X(0)) + "," + f(Y(v.theta0)));
      for (k = 0; k < 4; k++) all.push(f(X(e[k])) + "," + f(Y(temp(v, e, e[k]))));
      out.push('<polyline class="alt" points="' + all.join(" ") + '"/>');
      now.push(f(X(0)) + "," + f(Y(v.theta0)));
      for (k = 0; k < 4 && e[k] < s; k++) now.push(f(X(e[k])) + "," + f(Y(temp(v, e, e[k]))));
      now.push(f(X(s)) + "," + f(Y(m.theta)));
      out.push('<polyline class="path" points="' + now.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(X(s)) + '" cy="' + f(Y(m.theta)) + '" r="3.4"/>');
      out.push(tx("lab", X(e[1]) + 8, Y(0) + 15, vi ? "nóng chảy" : "melting", "start"));
      if (e[3] - e[2] > 300) out.push(tx("lab", X((e[2] + Math.min(e[3], TMAX)) / 2), Y(100) - 7, vi ? "sôi" : "boiling"));
      return out.join("");
    },
  };
})());
