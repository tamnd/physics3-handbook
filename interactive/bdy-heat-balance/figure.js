/* B1, chapter 4, fig:bdy-heat-balance. The heat flows of eq:bdy-heat-balance for the model person at rest of
   figs/B1/b1-04-heat-balance.py, the function flows(): P_conv = h_c A (T_s - T_a), P_rad = h_r A (T_s - T_a) with
   walls at the air temperature, P_evap the insensible 0.24 P_m below 30 °C in dry air, the whole rest from 30 °C in
   dry air (sweat), and 0 in humid air; P_store is what is left of P_m = 81.3 W. Left, the four bars, losses above
   zero and gains below, at 0.3 px for each watt. Right, P_store against T_a from 15 to 45 °C on the same scale, with
   a dot at the air temperature that the reader sets. */
phbFigure("bdy-heat-balance", (function () {
  var A = 1.85, PM = 81.3, HC = 3.4, HR = 4.5, TS = 33.0, EV = 0.24 * PM, LV = 2.42e6;
  var W = 360, H = 212, Y0 = 100, KY = 0.3;
  var BX = [52, 88, 124, 160], BW = 24;               // the centres of the four bars
  var X0 = 232, X1 = 344, T0 = 15, T1 = 45;           // the plot of P_store against T_a
  function PY(p) { return Y0 - KY * p; }
  function PX(t) { return X0 + (X1 - X0) * (t - T0) / (T1 - T0); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function P(sub) { return '<tspan class="it">P</tspan><tspan class="sub" dy="3">' + sub + "</tspan>"; }
  function flows(ta, hum) {
    var conv = HC * A * (TS - ta), rad = HR * A * (TS - ta), evap;
    if (hum) evap = 0;
    else evap = ta < 30 ? EV : PM - conv - rad;
    return [conv, rad, evap, PM - conv - rad - evap];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = flows(v.ta, v.hum === 1), say;
      if (r[2] > EV + 0.05) say = "sweat";
      else if (r[3] < -5) say = "cool";
      else if (r[3] <= 5) say = "balance";
      else say = v.hum === 1 ? "hot" : "warm";   // dry air below 30 °C: the insensible loss goes on
      return { conv: r[0], rad: r[1], evap: r[2], store: r[3], sw: r[2] / LV * 3.6e6, evapr: Math.round(r[2]),
        loss: Math.round(-r[3]), gain: Math.round(r[3]), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the grid, with the numbers on the left
      for (k = -200; k <= 200; k += 100) {
        out.push(ln(k === 0 ? "muted" : "grid", 30, PY(k), 182, PY(k)), ln(k === 0 ? "muted" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", 26, PY(k) + 3.5, t.num(k, 0).replace("-", "−"), "end"));
      }
      out.push(ln("axis", 30, PY(-260), 30, PY(270)));
      out.push(tx("lab", 34, 14, '<tspan class="it">P</tspan> (W)', "start"));
      // the four bars
      var val = [m.conv, m.rad, m.evap, m.store], cls = ["fill-ink", "fill-grid", "fill-soft", "fill-a"];
      var names = ["conv", "rad", "evap", "store"];
      for (k = 0; k < 4; k++) {
        var y1 = PY(Math.max(val[k], 0)), y2 = PY(Math.min(val[k], 0));
        if (y2 - y1 > 0.3) {
          out.push('<rect class="' + cls[k] + '" x="' + f(BX[k] - BW / 2) + '" y="' + f(y1) + '" width="' + BW +
            '" height="' + f(y2 - y1) + '"/>');
          out.push('<rect class="muted" x="' + f(BX[k] - BW / 2) + '" y="' + f(y1) + '" width="' + BW + '" height="' +
            f(y2 - y1) + '"/>');
        }
        out.push(tx("lab", BX[k] - 4, 204, P(names[k])));
      }
      // P_store against T_a, dry or humid as the reader sets
      var pts = [], seg = [];
      for (k = 0; k <= 120; k++) {
        var ta = T0 + k * (T1 - T0) / 120, s = flows(ta, v.hum === 1)[3];
        if (k > 0 && v.hum !== 1 && ta >= 30 && T0 + (k - 1) * (T1 - T0) / 120 < 30) { seg.push(pts); pts = []; }
        pts.push(f(PX(ta)) + "," + f(PY(s)));
      }
      seg.push(pts);
      seg.forEach(function (p) { out.push('<polyline class="path" points="' + p.join(" ") + '"/>'); });
      out.push(ln("axis", X0, PY(-260), X1, PY(-260)));
      for (k = 20; k <= 40; k += 10) {
        out.push(ln("tick", PX(k), PY(-260), PX(k), PY(-260) + 3), tx("num", PX(k), PY(-260) + 13, String(k)));
      }
      out.push(tx("lab", X0 + 2, 14, P("store"), "start"));
      out.push(tx("lab", X1, H - 4, '<tspan class="it">T</tspan><tspan class="sub" dy="3">a</tspan><tspan dy="-3"> (°C)</tspan>', "end"));
      out.push('<circle class="dot-a" cx="' + f(PX(v.ta)) + '" cy="' + f(PY(m.store)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
