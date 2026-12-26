/* T1, chapter 3, fig:hwk-opening. Joule's paddle wheel, not to scale. Two weights of 26.3 kg together fall 1.6 m at a time,
   20 falls in a trial, as in sec:hwk-joule. The work is W = m g d for the whole distance d, and it warms the water by
   W/(M c), with c = 4186 J/(kg K) and M the mass of the water, in which the can and the wheel are counted; the small losses
   that Joule corrected are left out. At the start value the weights hang half way, as in the still program figs/T1/t1-03-opening.py. */
phbFigure("hwk-paddle", (function () {
  var G = 9.81, LEAD = 26.3, C = 4186, FALL = 1.6, W = 380, H = 226, CX = 138, S = 52, YG = 196;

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
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // an arrow of the class c from (x1, y1) to (x2, y2), with a head of the size h
  function arrow(c, x1, y1, x2, y2, h) {
    var dx = x2 - x1, dy = y2 - y1, r = Math.sqrt(dx * dx + dy * dy) || 1;
    dx *= h / r; dy *= h / r;
    return ln(c, x1, y1, x2 - dx, y2 - dy) + '<path class="' + c + ' head" d="M' + f(x2) + " " + f(y2) + "L" +
      f(x2 - dx - dy * 0.42) + " " + f(y2 - dy + dx * 0.42) + "L" + f(x2 - dx + dy * 0.42) + " " +
      f(y2 - dy - dx * 0.42) + 'Z"/>';
  }
  function X(x) { return CX + S * x; }
  function Y(y) { return YG - S * y; }
  function box(c, x0, y0, x1, y1) { return rect(c, X(x0), Y(y1), S * (x1 - x0), S * (y1 - y0)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = LEAD * G * v.d, dT = w / (C * v.m);
      return { falls: v.d / FALL, work: w / 1000, dT: dT, say: v.d === 0 ? "wound" : v.d < 32 ? "falling" : "trial" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s, k;
      var h = Math.round(10 * v.d) % 16 / 16, y0, arm = 0.12 + 0.28 * Math.abs(Math.cos(2.5 * (v.d - 16.8))), top = 1.15;
      if (v.d > 0 && h === 0) h = 1;      // the weights stand on the floor at the end of a fall
      y0 = 1.1 * (1 - h);
      out.push(ln("line", X(-2.6), YG, X(2.6), YG));
      out.push(box("fill-soft", -0.65, 0, 0.65, top));
      [0.36, 0.64].forEach(function (y) { out.push(box("ground", -0.65, y - 0.03, -0.44, y + 0.03), box("ground", 0.44, y - 0.03, 0.65, y + 0.03)); });
      [0.22, 0.5, 0.78].forEach(function (y) { out.push(box("fill-ink", -arm, y - 0.035, arm, y + 0.035)); });
      out.push('<path class="line" d="M' + f(X(-0.65)) + " " + f(Y(1.3)) + "V" + YG + "H" + f(X(0.65)) + "V" + f(Y(1.3)) + '"/>');
      out.push(box("ground", -0.72, 1.3, 0.72, 1.39), ln("line", X(0), Y(0.12), X(0), Y(2.35)), box("ground", -0.28, 1.95, 0.28, 2.3));
      for (s = -1; s <= 1; s += 2) {
        out.push(ln("line", X(1.95 * s), YG, X(1.95 * s), Y(2.1)));
        out.push('<circle class="body" cx="' + f(X(1.95 * s)) + '" cy="' + f(Y(2.1)) + '" r="' + f(0.17 * S) + '"/>');
        out.push(ln("line", X(0.28 * s), Y(2.27), X(1.95 * s), Y(2.27)), ln("line", X(2.12 * s), Y(2.1), X(2.12 * s), Y(y0 + 0.45)));
        out.push(rect("ground", X(2.12 * s) - 8, Y(y0 + 0.45), 16, 0.45 * S));
        if (h < 1) out.push(arrow("vel", X(2.12 * s) + 15 * s, Y(y0 + 0.4), X(2.12 * s) + 15 * s, Y(y0), 7));
      }
      // the thermometer in the lid, and the same one drawn large, from 0 to 1 K of warming
      out.push(rect("body", X(0.42) - 2.5, Y(2.0) + 6, 5, 1.0 * S - 6), circ("fill-a", X(0.42), Y(0.98), 3));
      out.push(rect("body", 318, 34, 10, 152), rect("fill-a", 320.5, 180 - 140 * m.dT, 5, 4 + 140 * m.dT), circ("fill-a", 323, 190, 8));
      for (k = 0; k <= 10; k += 2) out.push(ln("tick", 328, 180 - 14 * k, 333, 180 - 14 * k), tx("num", 336, 183.5 - 14 * k, t.num(k / 10, 1), "start"));
      out.push(tx("lab", 318, 22, vi ? "ấm lên (K)" : "warming (K)"));
      out.push(tx("lab", X(0), YG + 18, (vi ? "nước " : "water ") + t.num(v.m, 1) + " kg"));
      out.push(tx("lab", X(-1.62), Y(2.27) - 14, vi ? "ròng rọc" : "pulley"), tx("lab", X(0), Y(2.27) - 14, vi ? "tang trống" : "drum"));
      return out.join("");
    },
  };
})());
