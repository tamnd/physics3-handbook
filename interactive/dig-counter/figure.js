/* E2, chapter 8, fig:dig-ripple. A ripple counter of k stages, each a D flip-flop that divides by two, counting n
   pulses, as figs/E2/e2-08-ripple.py and figs/E2/_e2_08.ripple with no delays. Pulse j (j = 1 .. n) rises at the time
   j - 1/2 and lasts 1/2; Q0 toggles at each rising edge of the pulses, and each later output toggles when the one
   before it falls (its inverse rises). The time runs from 0 to 40, the largest n. Below: the state as k lamps, Q(k-1)
   on the left, a lit lamp for 1, and as a number. The count is n mod 2^k. */
phbFigure("dig-counter", (function () {
  var W = 400, H = 262, X0 = 62, X1 = 380, T = 40, TOP = 18, ROWS = 166, HI = 13;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dx="1" dy="3">' + s + '</tspan><tspan dy="-3"> </tspan>'; }
  function xt(t) { return X0 + (X1 - X0) * t / T; }
  // the times at which each output toggles: a list for the pulses, then one for each stage
  function edges(n, k) {
    var rise = [], fall = [], j, s, out = [], q, next;
    for (j = 1; j <= n; j++) { rise.push(j - 0.5); fall.push(j); }
    out.push({ rise: rise, fall: fall });
    var clk = rise;                              // the rising edges that clock the next stage
    for (s = 0; s < k; s++) {
      q = 0; next = []; var r = [], fl = [];
      clk.forEach(function (tt) {
        q = 1 - q;
        if (q) r.push(tt); else { fl.push(tt); next.push(tt); }
      });
      out.push({ rise: r, fall: fl });
      clk = next;                                // the inverse rises when Q falls
    }
    return out;
  }
  function trace(cls, e, y) {
    var ch = e.rise.map(function (tt) { return [tt, 1]; }).concat(e.fall.map(function (tt) { return [tt, 0]; }));
    ch.sort(function (p, q) { return p[0] - q[0]; });
    var pts = [f(xt(0)) + "," + f(y)], lv = 0;
    ch.forEach(function (c) {
      pts.push(f(xt(c[0])) + "," + f(y - HI * lv), f(xt(c[0])) + "," + f(y - HI * c[1]));
      lv = c[1];
    });
    pts.push(f(xt(T)) + "," + f(y - HI * lv));
    return '<polyline class="' + cls + '" fill="none" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var states = Math.pow(2, v.k), count = v.n % states, laps = Math.floor(v.n / states);
      var say = v.n === 0 ? "zero" : (laps > 0 ? "wrap" : "count");
      return { count: count, states: states, laps: laps, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var e = edges(v.n, v.k), step = ROWS / (v.k + 1), s, y;
      for (s = 0; s <= v.k; s++) {
        y = TOP + step * (s + 1) - (step - HI) / 2;
        out.push(trace(s === 0 ? "line" : "path", e[s], y));
        out.push(tx(s === 0 ? "lab" : "lab a", X0 - 6, y - 2,
          s === 0 ? (vi ? "xung" : "pulses") : it("Q") + sub(String(s - 1)), "end"));
      }
      var ya = TOP + ROWS + 8;
      out.push('<line class="axis" x1="' + f(X0) + '" y1="' + f(ya) + '" x2="' + f(X1) + '" y2="' + f(ya) + '"/>');
      for (s = 0; s <= T; s += 8) {
        out.push('<line class="tick" x1="' + f(xt(s)) + '" y1="' + f(ya) + '" x2="' + f(xt(s)) + '" y2="' +
          f(ya + 4) + '"/>', tx("num", xt(s), ya + 14, String(s)));
      }
      out.push(tx("lab", X0 - 6, ya + 14, it("t"), "end"));
      if (v.n > 0) {
        out.push('<line class="ref" x1="' + f(xt(v.n)) + '" y1="' + f(TOP) + '" x2="' + f(xt(v.n)) + '" y2="' +
          f(ya) + '"/>');
      }
      // the lamps, Q(k-1) on the left
      var yl = H - 32, x;
      out.push(tx("lab", X0 - 6, yl + 4, vi ? "trạng thái" : "state", "end"));
      for (s = v.k - 1; s >= 0; s--) {
        x = X0 + 10 + 26 * (v.k - 1 - s);
        out.push('<circle class="' + ((m.count >> s) & 1 ? "dot-a" : "muted") + '" cx="' + f(x) + '" cy="' + f(yl) +
          '" r="7"/>');
        out.push(tx("num", x, yl + 19, it("Q") + sub(String(s))));
      }
      out.push(tx("lab a", X0 + 26 * v.k + 4, yl + 4, "= " + m.count, "start"));
      return out.join("");
    },
  };
})());
