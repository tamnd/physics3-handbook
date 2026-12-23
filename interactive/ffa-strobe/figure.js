/* S14, chapter 4, fig:ffa-strobe-ruler (sec:ffa-g). A ball dropped from rest beside a ruler of 130 cm, with no air
   and g = 9.81 m/s^2, pictured at the flashes of a strobe light every dt. Left: the ruler, drawn to scale, reads
   the distance fallen from 0 at the release; the balls lie at (1/2) g (k dt)^2 for every flash k that fits on the
   ruler, with their times on the left (where there is room) and braces with the gaps on the right. Right: a bar for
   each gap, on a fixed axis from 0 to 70 cm, marked with the gap divided by the first gap, 1, 3, 5 and so on. A
   dashed line through the tops of the bars shows that each gap is g dt^2 longer than the one before. At the start
   value, 0.10 s, the left part is the still figs/S14/s14-04-strobe-ruler.py and the bars are fig:ffa-odd-gaps (a). */
phbFigure("ffa-strobe", (function () {
  var W = 560, H = 410, G = 9.81, LEN = 130, Y0 = 44, S = 2.6, BX = 150, RX = 166, RW = 18, BR = 222;
  var PX = 340, PW = 200, PT = 60, PB = 360, GMAX = 70;
  var BAR = ' style="fill:var(--accent, #a1381b);fill-opacity:.55;stroke:var(--ink, #1a1a1a);stroke-width:.8"';
  var THIN = ' style="stroke-width:1"';
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function path(c, p, extra) { return '<polyline class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the number of flashes after the release that fit on the ruler
  function count(dt) { return Math.floor(Math.sqrt(2 * LEN / 100 / G) / dt + 1e-9); }
  function fall(k, dt) { return 100 * 0.5 * G * (k * dt) * (k * dt); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dt = v.dt, n = count(dt), say;
      if (Math.abs(dt - 0.1) < 1e-6) say = "base";
      else say = dt < 0.1 ? "fine" : "coarse";
      return { n: n, first: fall(1, dt), step: 100 * G * dt * dt, fallen: fall(n, dt), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var dt = v.dt, n = m.n, k, d;
      function Yr(cm) { return Y0 + cm * S; }
      // the ruler, with a tick every 10 cm and a number every 20 cm
      out.push(rect("body", RX, Y0 - 6, RW, LEN * S + 12));
      for (d = 0; d <= LEN; d += 5) {
        var w = d % 10 ? 4 : (d % 20 ? 7 : 10);
        out.push(ln("tick", RX, Yr(d), RX + w, Yr(d)));
        if (d % 20 === 0) out.push(tx("num", RX + RW + 4, Yr(d) + 3.5, t.num(d, 0)));
      }
      out.push(tx("lab", RX + RW / 2, Y0 - 12, "cm", "middle"));
      // the balls, with their times where there is room
      var last = -99;
      for (k = n; k >= 0; k--) out.push(circ("soft", BX, Yr(fall(k, dt)), 5));
      for (k = 0; k <= n; k++) {
        var y = Yr(fall(k, dt)) + (k ? 4 : -2);
        if (y - last < 12) continue;
        out.push(tx("lab", BX - 10, y, it("t") + " = " + (k ? t.num(k * dt, 2) + " s" : "0"), "end"));
        last = y;
      }
      // the braces with the gaps
      for (k = 1; k <= n; k++) {
        var y1 = Yr(fall(k - 1, dt)), y2 = Yr(fall(k, dt)), gap = fall(k, dt) - fall(k - 1, dt);
        if (y2 - y1 > 3) out.push(path("line", [[BR - 4, y1 + 0.8], [BR, y1 + 0.8], [BR, y2 - 0.8], [BR - 4, y2 - 0.8]],
          ' style="fill:none;stroke-width:1"'));
        if (y2 - y1 >= 12) out.push(tx("lab", BR + 5, (y1 + y2) / 2 + 4, t.num(gap, 1) + " cm"));
      }
      // the bars of the gaps, on a fixed axis
      function Yb(cm) { return PB - cm * (PB - PT) / GMAX; }
      for (d = 0; d <= GMAX; d += 10) {
        out.push(ln("grid", PX, Yb(d), PX + PW, Yb(d)));
        out.push(tx("num", PX - 5, Yb(d) + 3.5, t.num(d, 0), "end"));
      }
      out.push(ln("axis", PX, PT - 6, PX, PB), ln("axis", PX, PB, PX + PW, PB));
      out.push(tx("lab", PX, PT - 12, vi ? "khoảng cách (cm)" : "gap (cm)", "middle"));
      var slot = PW / n, tops = [];
      for (k = 1; k <= n; k++) {
        var gk = fall(k, dt) - fall(k - 1, dt), xc = PX + slot * (k - 0.5);
        out.push(rect("fill-a", xc - 0.3 * slot, Yb(gk), 0.6 * slot, PB - Yb(gk), BAR));
        out.push(tx("num", xc, PB - Yb(gk) >= 18 ? PB - 5 : Yb(gk) - 4, String(2 * k - 1), "middle"));
        out.push(tx("num", xc, PB + 13, String(k), "middle"));
        tops.push([xc, Yb(gk)]);
      }
      out.push(path("ref", [[tops[0][0] - slot / 2, Yb(0)]].concat(tops), ' style="fill:none"'));
      out.push(tx("lab", PX + PW / 2, PB + 30, (vi ? "khoảng thời gian thứ " : "interval ") + it("n") + (vi ?
        ", mỗi khoảng " : ", each ") + t.num(dt, 2) + " s", "middle"));
      out.push(tx("lab", PX + PW / 2, PB + 46, (vi ? "số trên cột = khoảng cách ÷ khoảng đầu" :
        "number on a bar = gap ÷ first gap"), "middle"));
      return out.join("");
    }
  };
})());
