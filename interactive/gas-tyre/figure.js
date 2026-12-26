/* T1, chapter 2, fig:gas-opening. One tyre in a garage at 30 °C and on the next morning. The volume and the amount of air
   stay the same, so the absolute pressure follows the kelvin temperature (eq:gas-combined), and the gauge reads the
   pressure above the 101.3 kPa of the air around it. At the start values, 220 kPa and -5 °C, the gauge of the morning
   reads 182.9 kPa, as in the still program figs/T1/t1-02-opening.py. The needle turns 270 degrees for 300 kPa. */
phbFigure("gas-tyre", (function () {
  var AIR = 101.3, WARM = 30, T0 = 273.15, W = 380, H = 208;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function tyre(x, p, th, t, name) {
    var out = [], gx = x + 116, gy = 56, r = 27, k, a;
    function at(q, s) {
      a = Math.PI * (225 - 270 * q / 300) / 180;
      return [gx + s * Math.cos(a), gy - s * Math.sin(a)];
    }
    out.push(ln("line", x - 14, 178, x + 158, 178), circ("ground", x + 50, 126, 52), circ("body", x + 50, 126, 32));
    out.push(circ("ground", x + 50, 126, 8));
    out.push('<path class="line" d="M' + (x + 78) + " 110L" + (x + 94) + " 86L" + (gx - 15) + " " + (gy + 23) + '"/>');
    out.push(circ("body", gx, gy, r));
    for (k = 0; k <= 300; k += 50) out.push(ln("tick", at(k, r - 5)[0], at(k, r - 5)[1], at(k, r)[0], at(k, r)[1]));
    out.push(ln("force", gx, gy, at(p, r - 6)[0], at(p, r - 6)[1]), circ("dot", gx, gy, 2.2));
    out.push(tx("lab a", gx + 4, gy + r + 17, t.num(p, 0) + " kPa"));
    out.push(rect("body", x - 8, 34, 60, 22), tx("lab", x + 22, 49, t.num(th, 0) + " °C"));
    out.push(tx("lab", x + 72, 197, name));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var abs = (v.p + AIR) * (v.th + T0) / (WARM + T0), g = abs - AIR;
      return { abs: abs, g: g, abs0: v.p + AIR, dabs: 100 * Math.abs(abs / (v.p + AIR) - 1), dg: 100 * Math.abs(g / v.p - 1),
        th: v.th, say: v.th < WARM ? "cold" : v.th > WARM ? "hot" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        tyre(22, v.p, WARM, t, vi ? "trong nhà để xe" : "in the garage") +
        tyre(212, m.g, v.th, t, vi ? "sáng hôm sau" : "the next morning");
    },
  };
})());
