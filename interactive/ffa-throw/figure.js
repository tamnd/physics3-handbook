/* S14, chapter 4, fig:ffa-throw (sec:ffa-throw-up). A ball thrown straight up from the hand at v0, with no air and
   g = 9.81 m/s^2; the axis y points up, with its origin at the hand. Left: the axis from 0 to 12 m, to scale, the
   ball at its height y = v0 t - (1/2) g t^2 with its open velocity arrow (3.5 px per m/s) on the left and its thin
   acceleration arrow g, of a fixed length, on the right. A dashed line marks the path up to the top h = v0^2/(2 g).
   Right: the velocity-time graph, -16 to 16 m/s against 0 to 3.2 s: the straight line v_y = v0 - g t with the slope
   -g, dashed for the whole flight and solid up to the time t, with a dot at t. From the time in the air 2 v0/g on,
   the hand holds the ball at rest, so the graph goes on at 0. At the start values, 12 m/s and t = 0, the ball
   leaves the hand as in the still figs/S14/s14-04-throw.py. */
phbFigure("ffa-throw", (function () {
  var W = 600, H = 330, G = 9.81, TOL = 1e-9, Y0 = 262, KY = 232 / 12, BX = 150, U = 3.5, LA = 34;
  var GX = 320, GW = 250, TM = 3.2, GT = 30, GB = 290, VM = 16;
  var OPEN = ' style="fill:var(--paper, #fff);stroke:var(--accent, #a1381b);stroke-width:1.4;stroke-linejoin:round"';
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
  function poly(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function vy() { return it("v") + '<tspan class="sub" dy="3">y</tspan><tspan dy="-3">\u200b</tspan>'; }
  // a thin vertical arrow with a full head, from y1 to y2
  function arrow(c, x, y1, y2, hd) {
    var n = Math.abs(y2 - y1);
    if (n < 0.5) return "";
    var s = y2 > y1 ? 1 : -1, h = Math.min(hd, n), by = y2 - s * h;
    return ln(c, x, y1, x, by) + poly(c + " head", [[x, y2], [x - hd * 0.5, by], [x + hd * 0.5, by]]);
  }
  // the open arrow of a velocity, vertical: an outline with a white inside
  function openArrow(x, y1, y2) {
    var n = Math.abs(y2 - y1);
    if (n < 0.5) return "";
    var s = y2 > y1 ? 1 : -1, h = Math.min(10, n), w = 2.6, hw = 6.5, by = y2 - s * h;
    return poly("", [[x - w, y1], [x - w, by], [x - hw, by], [x, y2], [x + hw, by], [x + w, by], [x + w, y1]], OPEN);
  }
  function state(v0, t) {
    var ta = 2 * v0 / G;
    if (t >= ta - TOL) return { y: 0, v: 0, held: 1 };
    return { y: v0 * t - 0.5 * G * t * t, v: v0 - G * t, held: 0 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var v0 = v.v0, t = v.t, tt = v0 / G, s = state(v0, t), say;
      if (s.held) say = "caught";
      else if (t < TOL) say = "start";
      else if (Math.abs(t - tt) <= 0.005 + TOL) say = "top";
      else say = s.v > 0 ? "up" : "down";
      return { vy: s.v, y: s.y, ttop: tt, h: v0 * v0 / (2 * G), tair: 2 * tt, speed: v0, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var v0 = v.v0, T = v.t, k, q;
      function Yh(y) { return Y0 - y * KY; }
      // the axis y, from the hand up
      out.push(ln("axis", 32, Y0, 32, Yh(12.4)));
      for (k = 0; k <= 12; k += 2) {
        out.push(ln("tick", 28, Yh(k), 36, Yh(k)));
        out.push(tx("num", 24, Yh(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", 32, Yh(12.4) - 8, it("y") + " (m)", "middle"));
      // the hand, the path and the top
      out.push(rect("ground", BX - 16, Y0 + 7, 32, 6));
      out.push(tx("lab", BX, Y0 + 26, vi ? "tay" : "hand", "middle"));
      var yt = Yh(m.h);
      out.push(ln("ref", BX, Y0, BX, yt), ln("ref", 32, yt, 46, yt), ln("ref", BX + 42, yt, BX + 70, yt));
      out.push(tx("lab", BX + 74, yt + 4, it("h") + " = " + t.num(m.h, 2) + " m"));
      // the ball, its velocity and its acceleration
      var yb = Yh(m.y);
      out.push(circ("soft", BX, yb, 7));
      if (!(m.say === "caught")) {
        if (Math.abs(m.vy) * U >= 0.5) {
          out.push(openArrow(BX - 24, yb, yb - m.vy * U));
          out.push(tx("lab a", BX - 34, yb - m.vy * U / 2 + 4, vy() + " = " + t.num(m.vy, 1) + " m/s", "end"));
        } else out.push(tx("lab a", BX - 14, yb + 4, vy() + " = 0 m/s", "end"));
        out.push(arrow("vel", BX + 20, yb - LA / 2, yb + LA / 2, 7));
        out.push(tx("lab", BX + 27, yb + 4, it("g")));
      }
      // the velocity-time graph
      function X(s) { return GX + s * GW / TM; }
      function Y(u) { return (GT + GB) / 2 - u * (GB - GT) / (2 * VM); }
      for (k = 0; k <= 6; k++) {
        q = k * 0.5;
        out.push(ln("grid", X(q), GT, X(q), GB));
        if (k % 2 === 0) out.push(tx("num", X(q), GB + 14, t.num(q, 0), "middle"));
      }
      for (q = -15; q <= 15; q += 5) {
        out.push(ln("grid", GX, Y(q), X(TM), Y(q)));
        out.push(tx("num", GX - 5, Y(q) + 3.5, t.num(q, 0), "end"));
      }
      out.push(ln("axis", GX, GT - 6, GX, GB), ln("axis", GX, Y(0), X(TM) + 6, Y(0)));
      out.push(tx("lab", X(TM) + 8, Y(0) + 4, it("t") + " (s)"));
      out.push(tx("lab", GX, GT - 12, vy() + " (m/s)", "middle"));
      out.push(tx("lab a", X(TM) - 4, GT + 16, (vi ? "độ dốc = −" : "slope = −") + it("g"), "end"));
      var ta = m.tair, te = Math.min(T, ta);
      out.push(ln("alt", X(0), Y(v0), X(ta), Y(-v0)));
      if (T > TOL) out.push(ln("path", X(0), Y(v0), X(te), Y(v0 - G * te)));
      if (T > ta + TOL) out.push(ln("line", X(ta), Y(0), X(T), Y(0)), ln("ref", X(ta), Y(-v0), X(ta), Y(0)));
      out.push(circ("dot", X(ta), Y(-v0), 2.4));
      out.push(circ("dot-a", X(T), Y(m.vy), 3));
      return out.join("");
    }
  };
})());
