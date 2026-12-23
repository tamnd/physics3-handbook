/* S14, chapter 3, fig:acc-stopping-bars (sec:acc-stopping). A car stops from the speed v = 0.44704 m/s per mph. For
   the thinking time t_r it keeps its speed; then it brakes at the constant deceleration a and stops at
   ts = t_r + v/a. Top: the car on the road at the time t, with a dot every half second, all to scale along the
   distance axis. Under the road, the bar of this car grows with the distance: grey while the driver reacts, accent
   while the car brakes, and a dashed outline shows the whole stopping distance d = v t_r + v^2/(2a). Below: the six
   bars of the Highway Code, Rule 126, as in the still figs/S14/s14-03-stopping-bars.py (data from _s14_03b: thinking
   6 to 21 m, braking 6 to 75 m), on the same axis. The axis runs to 110 m, as in the still, and to 160 m or 200 m
   when the stop of the car needs it. */
phbFigure("acc-stopping", (function () {
  var W = 600, H = 296, TOL = 1e-9, MPH = 0.44704, PX0 = 72, PXW = 470, AY = 252, DOT = 0.5;
  var HC_MPH = [20, 30, 40, 50, 60, 70], HC_THINK = [6, 9, 12, 15, 18, 21], HC_BRAKE = [6, 14, 24, 38, 55, 75];
  var WORDS = {
    think: ["thinking distance", "quãng đường phản xạ"],
    brake: ["braking distance", "quãng đường phanh"],
    note: ["The six lower bars: the typical distances of the Highway Code, Rule 126.",
      "Sáu thanh phía dưới: quãng đường điển hình theo Quy tắc 126 của Bộ luật Giao thông Đường bộ Anh."]
  };
  var THINK = ' style="fill:var(--ink-3, #6b6b6b);fill-opacity:.45;stroke:var(--ink, #1a1a1a);stroke-width:.8"';
  var BRAKE = ' style="fill:var(--accent, #a1381b);fill-opacity:.6;stroke:var(--ink, #1a1a1a);stroke-width:.8"';
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    if (w < 0.01) return "";
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  function car(x, y) {                      // a car that faces right, its front at x, its wheels on the level y
    return poly("fill-a", [[x - 30, y - 15], [x - 4, y - 15], [x, y - 10], [x, y - 5], [x - 30, y - 5]]) +
      poly("soft", [[x - 24, y - 15], [x - 22, y - 22], [x - 12, y - 22], [x - 7, y - 15]]) +
      circ("body", x - 23, y - 4, 3.6) + circ("body", x - 7, y - 4, 3.6);
  }
  // the distance covered at the time t
  function at(m, tr, a, t) {
    if (t < tr) return m.v * t;
    if (t < m.ts - TOL) { var u = t - tr; return m.think + m.v * u - 0.5 * a * u * u; }
    return m.d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sp = v.mph * MPH, think = sp * v.tr, brake = sp * sp / (2 * v.a), d = think + brake, ts = v.tr + sp / v.a;
      var m = { v: sp, think: think, brake: brake, d: d, ts: ts };
      m.s = at(m, v.tr, v.a, v.t);
      m.say = v.t < v.tr ? "think" : v.t < ts - TOL ? "brake" : "stop";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, DMAX = m.d + 14 <= 110 ? 110 : m.d + 14 <= 160 ? 160 : 200, NUM = DMAX > 110 ? 40 : 20;
      function X(d) { return PX0 + d * PXW / DMAX; }
      function num(x) { return t.num(x, 0); }
      // the key
      out.push(rect("", 300, 7, 12, 9, THINK), tx("lab", 316, 15, WORDS.think[vi]));
      out.push(rect("", 452, 7, 12, 9, BRAKE), tx("lab", 468, 15, WORDS.brake[vi]));
      // the road, the dots of the half seconds and the car
      var yr = 54;
      out.push(rect("ground", 20, yr, 570, 6));
      for (k = 0; k * DOT <= Math.min(v.t, m.ts) + TOL; k++) out.push(circ("dot", X(at(m, v.tr, v.a, k * DOT)), yr + 3, 2.1));
      out.push(car(X(m.s), yr));
      // the bar of this car: what it has covered so far, and the whole stopping distance dashed
      var yb = 68, hb = 16;
      out.push(rect("ref", X(0), yb, X(m.d) - X(0), hb));
      out.push(rect("", X(0), yb, X(Math.min(m.s, m.think)) - X(0), hb, THINK));
      if (m.s > m.think) out.push(rect("", X(m.think), yb, X(m.s) - X(m.think), hb, BRAKE));
      out.push(tx("lab a", PX0 - 6, yb + 12, num(v.mph) + " mph", "end"));
      out.push(tx("lab a", X(Math.max(m.s, m.d)) + 5, yb + 12, t.num(m.s, 1) + " m"));
      // the six bars of the Highway Code
      for (k = 0; k < 6; k++) {
        var y = 102 + 22 * k, th = HC_THINK[k], br = HC_BRAKE[k];
        out.push(rect("", X(0), y, X(th) - X(0), 14, THINK), rect("", X(th), y, X(th + br) - X(th), 14, BRAKE));
        out.push(tx("lab", PX0 - 6, y + 11, num(HC_MPH[k]) + " mph", "end"));
        out.push(tx("lab", X(th + br) + 5, y + 11, num(th + br) + " m"));
      }
      // the distance axis
      out.push(ln("axis", PX0, 30, PX0, AY), ln("axis", PX0, AY, PX0 + PXW + 6, AY));
      for (k = 0; k <= DMAX; k += 20) {
        out.push(ln("tick", X(k), AY, X(k), AY + 4));
        if (k % NUM === 0) out.push(tx("num", X(k), AY + 15, num(k), "middle"));
      }
      out.push(tx("lab", PX0 + PXW + 10, AY + 4, '<tspan class="it">d</tspan> (m)'));
      out.push(tx("num", PX0, 284, WORDS.note[vi]));
      return out.join("");
    }
  };
})());
