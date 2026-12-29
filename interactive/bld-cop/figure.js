/* B2, chapter 5, fig:bld-cop. The coefficient K_fr of an air conditioner against the outdoor temperature t, as in
   figs/B2/b2-05-cop.py. The black curve is the Carnot limit of the room and the street, (t_room + 273.15)/(t -
   t_room) (eq:sdl-fridge-limit), cut at 30. The red curve is the limit between the coils: the coil indoors is
   gap_in below the room and the coil outdoors gap_out above the street (coil_limit() of figs/B2/_b2_05.py). The
   dashed curve is 0.45 of it, the share that real machines reach (Section 1). The dots are the rows of
   tbl:bld-daikin for a room at 27 °C (refs/daikin2024, p. 19); they do not move with the sliders. The readout gives
   the two limits, 0.45 of the limit of the coils, and the electricity that such a machine needs to move 3.52 kWh
   of heat, one hour at its rated capacity. At the start, a room at 27 °C, a street at 35 °C and gaps of 17 K and
   10 K, the limits are 37.5 and 8.09 (ex:bld-carnot and Section 1). */
phbFigure("bld-cop", (function () {
  var K0 = 273.15, W = 380, H = 240, X0 = 46, X1 = 345, Y0 = 205, Y1 = 22, TMIN = 20, TMAX = 48, KMAX = 30;
  var ROWS = [[20, 5.42], [25, 4.70], [30, 4.13], [32, 3.97], [35, 3.67], [40, 3.23], [46, 2.92]];
  var TXT = { en: ["Carnot", "coils", "0.45 of it"], vi: ["Carnot", "dàn", "0,45 lần"] };
  function f(x) { return Number(x).toFixed(2); }
  function px(t) { return X0 + (X1 - X0) * (t - TMIN) / (TMAX - TMIN); }
  function py(k) { return Y0 - (Y0 - Y1) * Math.min(k, KMAX) / KMAX; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function curve(c, k, t0) {
    var pts = [], t;
    for (t = t0; t <= TMAX + 1e-9; t += 0.1) if (k(t) > 0 && k(t) <= KMAX) pts.push(f(px(t)) + "," + f(py(k(t))));
    return pts.length > 1 ? '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>' : "";
  }
  function carnot(room, t) { return (room + K0) / (t - room); }
  function coil(v, t) { return (v.room - v.gi + K0) / (t + v.go - v.room + v.gi); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = coil(v, v.street);
      return { carnot: carnot(v.room, v.street), coil: c, real: 0.45 * c, elec: 3.52 / (0.45 * c),
               say: "limits" };
    },
    draw: function (v, m, t) {
      var L = t.lang === "vi" ? "vi" : "en", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, tc;
      for (k = 0; k <= KMAX; k += 5) {
        out.push(ln("grid", X0, py(k), X1, py(k)), ln("tick", X0 - 4, py(k), X0, py(k)));
        out.push(tx("num", X0 - 7, py(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 20; k <= 45; k += 5) {
        out.push(ln("tick", px(k), Y0, px(k), Y0 + 4), tx("num", px(k), Y0 + 15, t.num(k, 0)));
      }
      out.push(ln("ref", px(v.street), Y0, px(v.street), Y1));
      tc = v.room + (v.room + K0) / KMAX;
      out.push(curve("line", function (s) { return carnot(v.room, s); }, Math.max(TMIN, tc)));
      out.push(curve("path", function (s) { return coil(v, s); }, TMIN));
      out.push(curve("alt", function (s) { return 0.45 * coil(v, s); }, TMIN));
      ROWS.forEach(function (r) { out.push('<circle class="dot" cx="' + f(px(r[0])) + '" cy="' + f(py(r[1])) + '" r="2.8"/>'); });
      out.push('<circle class="dot-a" cx="' + f(px(v.street)) + '" cy="' + f(py(m.coil)) + '" r="3.5"/>');
      out.push('<circle class="dot-a" cx="' + f(px(v.street)) + '" cy="' + f(py(m.real)) + '" r="3.5"/>');
      if (m.carnot <= KMAX) out.push('<circle class="dot" cx="' + f(px(v.street)) + '" cy="' + f(py(m.carnot)) + '" r="3.5"/>');
      out.push(tx("lab", X1, Y1 + 10, TXT[L][0], "end"));
      out.push(tx("lab a", px(22), py(coil(v, 22)) - 7, TXT[L][1], "start"));
      out.push(tx("lab", px(22), py(0.45 * coil(v, 22)) - 10, TXT[L][2], "start"));
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 6, Y1 - 6, '<tspan class="it">K</tspan><tspan class="sub" dy="3">fr</tspan>', "start"));
      out.push(tx("lab", X1 + 8, Y0 + 28, '<tspan class="it">t</tspan> (°C)', "end"));
      return out.join("");
    },
  };
})());
