/* E3, chapter 2, fig:rfr-time-curve. The lifeguard L stands a = 20 m from the waterline, the
   swimmer S is b = 10 m out and D = 30 m farther along the shore; she runs at v1 = 6.0 m/s and swims at v2 = 1.5 m/s.
   She enters the water at x along the shore, and her time is T(x) = sqrt(a^2 + x^2)/v1 + sqrt(b^2 + (D - x)^2)/v2
   (eq:rfr-lifeguard). Left, the beach of fig:rfr-lifeguard (figs/E3/e3-02-lifeguard.py) with the path for the x of
   the reader, the straight line LS dashed and the angles theta_1 and theta_2 from the normal to the waterline. Right,
   the graph of the still picture, figs/E3/e3-02-time-curve.py: T against x, the straight line at x = 20 m (14.14 s),
   the least time 12.53 s at x = 27.9 m with the dashed level, and a ring at the x of the reader. dT/dx =
   sin(theta_1)/v1 - sin(theta_2)/v2 (eq:rfr-stationary), so the two sides are equal at the least time; the model
   finds that x by bisection on dT/dx. At the start, x = 20 m, the ring sits on the dot of the straight line. */
phbFigure("rfr-least-time", (function () {
  var LA = 20, LB = 10, LD = 30, V1 = 6.0, V2 = 1.5, W = 400, H = 210, R = Math.PI / 180;
  var MK = 4.3, MX = 6, MY = 12;                                       // the beach: px per m, and its corner
  var GX0 = 240, GX1 = 386, GY0 = 178, GY1 = 26;                       // the graph: x from 0 to 30 m, T from 12 to 26 s
  var WORDS = {
    en: { sand: "sand", straight: "straight line", least: "least time" },
    vi: { sand: "cát", straight: "đường thẳng", least: "thời gian ít nhất" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function MXf(x) { return MX + (x + 6) * MK; }
  function MYf(y) { return MY + (25 - y) * MK; }
  function GX(x) { return GX0 + (GX1 - GX0) * x / 30; }
  function GY(q) { return GY0 - (GY0 - GY1) * (q - 12) / 14; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function time(x) { return Math.sqrt(LA * LA + x * x) / V1 + Math.sqrt(LB * LB + (LD - x) * (LD - x)) / V2; }
  function slope(x) { return x / (V1 * Math.sqrt(LA * LA + x * x)) - (LD - x) / (V2 * Math.sqrt(LB * LB + (LD - x) * (LD - x))); }
  var XB = (function () {
    var lo = 0, hi = LD, k, mid;
    for (k = 0; k < 100; k++) {
      mid = (lo + hi) / 2;
      if (slope(mid) < 0) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  })();
  var TB = time(XB);
  // an arc of radius r (px) at (cx, cy) from the angle a to b (degrees, counterclockwise on the page), with a label
  function arc(cx, cy, r, a, b, label, lr) {
    var x0 = cx + r * Math.cos(a * R), y0 = cy - r * Math.sin(a * R), x1 = cx + r * Math.cos(b * R), y1 = cy - r * Math.sin(b * R);
    var c = (a + b) / 2, out = "";
    if (Math.abs(b - a) >= 2) out = '<path class="muted" d="M' + f(x0) + " " + f(y0) + " A" + r + " " + r + " 0 0 " +
      (b > a ? 0 : 1) + " " + f(x1) + " " + f(y1) + '"/>';
    return out + tx("lab", cx + lr * Math.cos(c * R), cy - lr * Math.sin(c * R) + 4, label);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x, t1 = Math.atan2(x, LA), t2 = Math.atan2(LD - x, LB);
      var r1 = Math.sin(t1) / V1, r2 = Math.sin(t2) / V2;
      return { x: x, T: time(x), dT: time(x) - TB, th1: t1 / R, th2: t2 / R, r1: r1, r2: r2, dTdx: r1 - r2, xbest: XB, tbest: TB,
        tstraight: time(LD * LA / (LA + LB)), say: Math.abs(x - XB) <= 0.05 ? "best" : x < XB ? "before" : "after" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, xL = MXf(0), yL = MYf(LA), xS = MXf(LD), yS = MYf(-LB), xX = MXf(v.x), y0 = MYf(0);
      // the beach: the sea below the waterline, the straight line, the path, the normal at the point of entry
      out.push('<rect class="fill-soft" x="' + f(MXf(-5)) + '" y="' + f(y0) + '" width="' + f(40 * MK) + '" height="' +
        f(13 * MK) + '"/>');
      out.push(ln("line", MXf(-5), y0, MXf(35), y0, ' style="stroke-width:1px"'));
      out.push(ln("alt", xL, yL, xS, yS));
      out.push(ln("ref", xX, MYf(9), xX, MYf(-9)));
      out.push('<polyline class="path" points="' + f(xL) + "," + f(yL) + " " + f(xX) + "," + f(y0) + " " + f(xS) + "," +
        f(yS) + '"/>');
      out.push(arc(xX, y0, 22, 90, 90 + m.th1, t.num(m.th1, 1) + "°", 34));
      out.push(arc(xX, y0, 20, 270, 270 + m.th2, "", 0));
      out.push(tx("lab", xX + (m.th2 > 20 ? 8 : -4), MYf(-3.4) + 16, t.num(m.th2, 1) + "°", m.th2 > 20 ? "start" : "end"));
      out.push(ln("muted", xL, y0, xL, yL, ' stroke-dasharray="1.5 2"'), ln("muted", xS, y0, xS, yS, ' stroke-dasharray="1.5 2"'));
      out.push(tx("num", xL - 4, MYf(LA / 2), "20 m", "end"), tx("num", xS + 4, MYf(-LB / 2) + 3, "10 m", "start"));
      out.push('<circle class="dot" cx="' + f(xL) + '" cy="' + f(yL) + '" r="2.6"/>', tx("lab", xL, yL - 7, "L"));
      out.push('<circle class="dot" cx="' + f(xS) + '" cy="' + f(yS) + '" r="2.6"/>', tx("lab", xS - 6, yS + 12, "S", "end"));
      out.push(tx("lab", MXf(-5) + 2, y0 - 5, w.sand, "start"));
      out.push(tx("lab", (MXf(0) + xX) / 2, y0 + 14, '<tspan class="it">x</tspan> = ' + t.num(v.x, 1) + " m"));
      // the graph of T against x
      for (k = 16; k <= 24; k += 4) out.push(ln("grid", GX0, GY(k), GX1, GY(k)));
      out.push(ln("axis", GX0, GY0, GX1 + 6, GY0), ln("axis", GX0, GY0, GX0, GY1 - 8));
      for (k = 0; k <= 30; k += 10) out.push(ln("tick", GX(k), GY0, GX(k), GY0 + 3), tx("num", GX(k), GY0 + 13, String(k)));
      for (k = 12; k <= 24; k += 4) out.push(ln("tick", GX0 - 3, GY(k), GX0, GY(k)), tx("num", GX0 - 5, GY(k) + 3.5, String(k), "end"));
      out.push(tx("lab", GX1 + 6, GY0 + 26, '<tspan class="it">x</tspan> (m)', "end"));
      out.push(tx("lab", GX0 + 5, GY1 - 10, '<tspan class="it">T</tspan> (s)', "start"));
      var pts = [];
      for (k = 0; k <= 300; k++) pts.push(f(GX(30 * k / 300)) + "," + f(GY(time(30 * k / 300))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("line", GX(XB - 6), GY(TB), GX(30), GY(TB), ' stroke-dasharray="4 3" style="stroke-width:.8px"'));
      out.push('<circle class="dot" cx="' + f(GX(20)) + '" cy="' + f(GY(m.tstraight)) + '" r="2.6"/>');
      out.push(tx("lab", GX(20) - 5, GY(m.tstraight) + 14, w.straight, "end"));
      out.push('<circle class="dot" cx="' + f(GX(XB)) + '" cy="' + f(GY(TB)) + '" r="2.6"/>');
      out.push(ln("muted", GX(XB), GY(17.5) + 4, GX(XB), GY(TB) - 4), tx("lab", GX1 + 4, GY(17.5), w.least, "end"));
      out.push('<circle class="line" cx="' + f(GX(v.x)) + '" cy="' + f(GY(m.T)) + '" r="5"/>');
      return out.join("");
    },
  };
})());
