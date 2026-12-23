/* T1, chapter 9, fig:frg-winter-day. A model of a winter day for a heat pump (sec:frg-real). The outside air has
   the mean of the slider and swings 4 K about it, warmest at three in the afternoon. The house at 21 °C loses
   250 W/K. The hot side of the fluid runs 5 K above the flow, the cold coils 6 K below the air, and the machine
   reaches 45 % of its Carnot limit. The day is summed over 1440 minutes. At the start values, -2 °C and 35 °C, the
   day needs 138 kW.h of heat for 47.3 kW.h of electrical energy, a mean coefficient of 2.9, as in the text and the
   still picture figs/T1/t1-09-winter-day.py. */
phbFigure("frg-winter", (function () {
  var W = 380, H = 260, X0 = 50, X1 = 340, Y0 = 200, Y1 = 20, PMAX = 10;
  var UA = 250, TIN = 21, AMP = 4, SHARE = 0.45, N = 1440;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function outside(v, t) { return v.mean + AMP * Math.cos(2 * Math.PI * (t - 15) / 24); }
  function need(v, t) { return UA * (TIN - outside(v, t)) / 1000; }
  function cop(v, t) {
    var th = v.flow + 5 + 273.15, tc = outside(v, t) - 6 + 273.15;
    return SHARE * th / (th - tc);
  }
  function px(t) { return X0 + (X1 - X0) * t / 24; }
  function py(p) { return Y0 - (Y0 - Y1) * Math.min(p, PMAX) / PMAX; }
  function curve(c, g, v) {
    var pts = [], t;
    for (t = 0; t <= 24.001; t += 0.25) pts.push([px(t), py(g(v, t))]);
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var heat = 0, elec = 0, i, t;
      for (i = 0; i < N; i++) {
        t = (i + 0.5) * 24 / N;
        heat += need(v, t) * 24 / N;
        elec += need(v, t) / cop(v, t) * 24 / N;
      }
      return { heat: heat, elec: elec, k: heat / elec, saved: heat - elec, say: "day" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 0; k <= 24; k += 6) {
        out.push('<line class="grid" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + Y1 + '"/>');
        out.push('<line class="tick" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(tx("num", px(k), Y0 + 15, String(k)));
      }
      for (k = 0; k <= PMAX; k += 2) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(k)) + '" x2="' + X1 + '" y2="' + f(py(k)) + '"/>');
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + f(py(k)) + '" x2="' + X0 + '" y2="' + f(py(k)) + '"/>');
        out.push(tx("num", X0 - 7, py(k) + 3, String(k), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(tx("lab", X1 + 8, Y0 + 30, it("t") + (vi ? " (giờ)" : " (h)"), "end"));
      out.push(tx("lab", X0 + 6, Y1 - 6, it("P") + " (kW)", "start"));
      out.push(curve("path", need, v));
      out.push(curve("line", function (w, s) { return need(w, s) / cop(w, s); }, v));
      // the key below the plot
      out.push('<line class="path" x1="' + X0 + '" y1="' + (Y0 + 45) + '" x2="' + (X0 + 24) + '" y2="' + (Y0 + 45) + '"/>');
      out.push(tx("lab", X0 + 30, Y0 + 49, vi ? "nhiệt cần " + t.num(m.heat, 0) + " kW.h" :
        "heat needed " + t.num(m.heat, 0) + " kW.h", "start"));
      out.push('<line class="line" x1="' + (X0 + 175) + '" y1="' + (Y0 + 45) + '" x2="' + (X0 + 199) + '" y2="' + (Y0 + 45) + '"/>');
      out.push(tx("lab", X0 + 205, Y0 + 49, (vi ? "điện " : "electrical ") + t.num(m.elec, 1) + " kW.h", "start"));
      return out.join("");
    },
  };
})());
