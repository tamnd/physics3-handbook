/* E1, chapter 11, fig:lac-lc-cycle. An ideal LC circuit at the time t that the reader sets, beside a mass on a spring,
   as in the still program figs/E1/e1-11-lc-cycle.py. q = q0 cos(2 pi t/T) is the charge on the top plate, shown by
   its signs, and I = dq/dt = -w0 q0 sin(2 pi t/T); the arrow on the top wire shows the way the current goes (to the
   right when I < 0). The mass sits at x = x0 cos(2 pi t/T), and its velocity has the sign of I. The bars are the
   shares q^2/(2C) and L I^2/2 of the energy, and their sum stays at the dashed line. The graph shows q/q0 and
   I/(w0 q0) over one period, with the quarter points of the still picture. At t = 0 the figure is its first panel. */
phbFigure("lc-oscillator", (function () {
  var W = 470, H = 216;
  var XC = 40, XL = 140, YT = 30, YB = 120, P1 = 68, P2 = 82;         // the circuit: branches, wires and plates
  var XM = 110, YF = 196;                                              // the mass: its middle and the floor
  var BX = 176, BW = 20, BH = 80;                                      // the energy bars
  var GX0 = 272, GX1 = 452, GY = 106, GA = 56, GB = 172;               // the graph

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, hc) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, 0.7 * n), w = 3.6 * h / 7, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + (hc || c + " head") + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function clean(x) { return Math.abs(x) < 1e-9 ? 0 : Math.abs(Math.abs(x) - 1) < 1e-9 ? Math.sign(x) : x; }
  function sub(s, b) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + b + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = clean(Math.cos(2 * Math.PI * v.t)), I = clean(-Math.sin(2 * Math.PI * v.t));
      return { q: q, I: I, UE: q * q, UB: I * I,
        say: Math.abs(q) === 1 ? "full" : q === 0 ? "empty" : q * I < 0 ? "discharging" : "charging" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, n, x, d;
      // the circuit: the capacitor on the left, the coil on the right
      out.push(ln("line", XC, YT, XL, YT), ln("line", XC, YB, XL, YB), ln("line", XC, YT, XC, P1), ln("line", XC, P2, XC, YB));
      out.push(rect("fill-ink", XC - 16, P1 - 1.5, 32, 3), rect("fill-ink", XC - 16, P2 - 1.5, 32, 3));
      d = "M" + XL + "," + YT + " L" + XL + ",48";
      for (k = 0; k < 4; k++) d += " a9,6.75 0 0 1 0,13.5";
      out.push('<path class="line" d="' + d + " L" + XL + "," + YB + '"/>');
      out.push(tx("lab it", XC - 22, (P1 + P2) / 2 + 4, "C", "end"), tx("lab it", XL + 14, (YT + YB) / 2 + 4, "L", "start"));
      n = Math.round(4 * Math.abs(m.q));
      for (k = 0; k < n; k++) {
        x = XC + 9 * (k - (n - 1) / 2);
        out.push(tx("num a", x, P1 - 5, m.q > 0 ? "+" : "−"), tx("num", x, P2 + 11, m.q > 0 ? "−" : "+"));
      }
      out.push(tx("lab it a", XC + 22, P1 - 4, "q", "start"));
      if (Math.abs(m.I) > 0.05) {
        d = -22 * m.I;
        out.push(arrow("force", (XC + XL) / 2 - d, YT, (XC + XL) / 2 + d, YT), tx("lab it a", (XC + XL) / 2, YT - 8, "I"));
      }
      // the mass on a spring
      x = XM + 34 * m.q;
      out.push(rect("ground", 12, 150, 10, YF - 150), ln("line", 12, YF, 172, YF), ln("ref", XM, YF - 26, XM, YF + 4));
      var pts = ["22," + f(YF - 12)], x0 = 26, x1 = x - 21;
      for (k = 0; k <= 12; k++) pts.push(f(x0 + (x1 - x0) * Math.max(0, Math.min(1, (k - 0.5) / 11))) + "," + f(YF - 12 + (k === 0 || k === 12 ? 0 : k % 2 ? -5 : 5)));
      pts.push(f(x - 17) + "," + f(YF - 12));
      out.push(poly("line", pts));
      out.push(rect("body", x - 17, YF - 24, 34, 24));
      if (Math.abs(m.I) > 0.05) {
        d = 28 * m.I;
        out.push(arrow("vel", x, YF - 32, x + d, YF - 32), tx("lab it vel", x + d + (d > 0 ? 5 : -5), YF - 28, "v", d > 0 ? "start" : "end"));
      }
      // the energy bars
      out.push(ln("line", BX - 6, YB, BX + 2 * BW + 16, YB), ln("ref", BX - 6, YB - BH, BX + 2 * BW + 16, YB - BH));
      if (m.UE > 0) out.push(rect("soft", BX, YB - BH * m.UE, BW, BH * m.UE));
      if (m.UB > 0) out.push(rect("soft", BX + BW + 10, YB - BH * m.UB, BW, BH * m.UB));
      out.push(tx("lab", BX + BW / 2, YB + 15, sub("U", "E")), tx("lab", BX + 1.5 * BW + 10, YB + 15, sub("U", "B")));
      // the graph of q and I over one period
      out.push(ln("grid", GX0, GY, GX1, GY), ln("axis", GX0, GB, GX1 + 4, GB), ln("axis", GX0, GB, GX0, GY - GA - 10));
      [[1, "1"], [0, "0"], [-1, "−1"]].forEach(function (p) {
        out.push(ln("tick", GX0 - 4, GY - GA * p[0], GX0, GY - GA * p[0]), tx("num", GX0 - 6, GY - GA * p[0] + 3.5, p[1], "end"));
      });
      ["0", '<tspan class="it">T</tspan>/4', '<tspan class="it">T</tspan>/2', '3<tspan class="it">T</tspan>/4', '<tspan class="it">T</tspan>'].forEach(function (s, j) {
        x = GX0 + (GX1 - GX0) * j / 4;
        out.push(ln("tick", x, GB, x, GB + 4), tx("num", x, GB + 15, s));
      });
      var pq = [], pi = [];
      for (k = 0; k <= 120; k++) {
        x = GX0 + (GX1 - GX0) * k / 120;
        pq.push(f(x) + "," + f(GY - GA * Math.cos(2 * Math.PI * k / 120)));
        pi.push(f(x) + "," + f(GY + GA * Math.sin(2 * Math.PI * k / 120)));
      }
      out.push(poly("line", pi), poly("path", pq));
      for (k = 0; k <= 4; k++) {
        x = GX0 + (GX1 - GX0) * k / 4;
        out.push(circ("muted", x, GY - GA * Math.cos(k * Math.PI / 2), 2.4), circ("muted", x, GY + GA * Math.sin(k * Math.PI / 2), 2.4));
      }
      x = GX0 + (GX1 - GX0) * v.t;
      out.push(ln("ref", x, GB, x, GY - GA - 6), circ("dot", x, GY - GA * m.I, 3), circ("dot-a", x, GY - GA * m.q, 3.4));
      out.push(tx("lab a", GX0 + 8, GY - GA - 12, '<tspan class="it">q</tspan>/' + sub("q", "0"), "start"));
      out.push(tx("lab", GX0 + 0.75 * (GX1 - GX0), GY - GA - 12, '<tspan class="it">I</tspan>/(' + sub("ω", "0") + '<tspan class="it" dx="1.5" dy="-3">q</tspan><tspan class="sub" dy="3">0</tspan><tspan dx="1" dy="-3">)</tspan>'));
      out.push(tx("lab", GX0, H - 6, '<tspan class="it">t</tspan> = ' + t.num(v.t, 2) + ' <tspan class="it">T</tspan>', "start"));
      return out.join("");
    },
  };
})());
