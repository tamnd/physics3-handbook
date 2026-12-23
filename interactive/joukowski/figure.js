/* F4, chapter 1, fig:anf-joukowski. The map w = z + a^2/z of eq:anf-joukowski, in units with a = 1. (a) The circles
   |z| = a (accent) and |z| = 1.25a (dashed), and the circle through z = a with the centre c = (cx + i cy)a that the
   reader sets, of radius R0 = |1 - c| a (ink); the dots are z = -a and z = a, where w' = 0. (b) Their images: the
   segment from -2a to 2a (accent), the ellipse with the half-axes 2.05a and 0.45a (dashed), and the image of the
   third circle (ink), on 361 points: a plate for c = 0, a circular arc for cx = 0, a symmetric wing for cy = 0, and
   a cambered wing with a sharp back edge at 2a for cx < 0 and cy > 0. The readouts are R0, and the highest and the
   lowest points of the image and its front edge, from the samples. At the start, c = -0.1 + 0.1i, it is the still
   picture figs/F4/f4-01-joukowski.py: R0 = 1.104536a, the front near -2.03a and the top near 0.39a. */
phbFigure("joukowski", (function () {
  var SC = 50, W = 8.3 * SC + 8, H = 3.2 * SC + 22, NT = 361, ZB = [-1.65, 1.65], WB = [-2.5, 2.5], YB = 1.6;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function poly(c, P, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(P.X(p[0])) + "," + f(P.Y(p[1])); })
      .join(" ") + '"/>';
  }
  function panel(x0, b) {
    return {
      X: function (u) { return x0 + (u - b[0]) * SC; },
      Y: function (v) { return 4 + (YB - v) * SC; },
    };
  }
  var ZP = panel(4, ZB), WP = panel(4 + 3.3 * SC + 4, WB);
  function circle(cx, cy, r) {
    var pts = [], i, th;
    for (i = 0; i < NT; i++) {
      th = 2 * Math.PI * i / (NT - 1);
      pts.push([cx + r * Math.cos(th), cy + r * Math.sin(th)]);
    }
    return pts;
  }
  function jouk(pts) {
    return pts.map(function (p) { var r2 = p[0] * p[0] + p[1] * p[1]; return [p[0] + p[0] / r2, p[1] - p[1] / r2]; });
  }
  function axes(P, b, xt, yt, names, out, t) {
    out.push(ln("axis", P.X(b[0] + 0.12), P.Y(0), P.X(b[1] - 0.12), P.Y(0)));
    out.push(ln("axis", P.X(0), P.Y(-YB + 0.12), P.X(0), P.Y(YB - 0.12)));
    xt.forEach(function (k) { out.push(ln("tick", P.X(k), P.Y(0), P.X(k), P.Y(0) + 3)); });
    yt.forEach(function (k) {
      out.push(ln("tick", P.X(0), P.Y(k), P.X(0) - 3, P.Y(k)), tx("num", P.X(0) - 4, P.Y(k) + 3, t.num(k, 0), "end"));
    });
    out.push(tx("num", P.X(b[1] - 0.12), P.Y(0) - 4, it(names[0]), "end"));
    out.push(tx("num", P.X(0) + 4, P.Y(YB - 0.12) + 8, it(names[1]), "start"));
  }
  function dot(P, x, y, lab, out) {
    out.push('<circle class="dot" cx="' + f(P.X(x)) + '" cy="' + f(P.Y(y)) + '" r="2.2"/>');
    out.push(tx("num", P.X(x) + (x < 0 ? -3 : 3), P.Y(y) + 12, lab, x < 0 ? "end" : "start"));
  }
  var Z1 = circle(0, 0, 1), Z2 = circle(0, 0, 1.25), W1 = jouk(Z1), W2 = jouk(Z2);

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var cx = Math.max(-0.25, Math.min(0, v.cx)), cy = Math.max(-0.25, Math.min(0.25, v.cy));
      var R = Math.hypot(1 - cx, cy), wing = jouk(circle(cx, cy, R)), top = -Infinity, bot = Infinity;
      var front = Infinity;
      wing.forEach(function (p) {
        top = Math.max(top, p[1]); bot = Math.min(bot, p[1]); front = Math.min(front, p[0]);
      });
      var say = cx === 0 && cy === 0 ? "plate" : cx === 0 ? "arc" : cy === 0 ? "sym" : "wing";
      return { cx: cx, cy: cy, R0: R, top: top, bottom: bot, front: front, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      var Z3 = circle(m.cx, m.cy, m.R0);
      // panel (a): the z plane
      axes(ZP, ZB, [-1, 1], [-1, 1], ["x", "y"], out, t);
      out.push(poly("alt", ZP, Z2), poly("path", ZP, Z1), poly("line", ZP, Z3));
      out.push('<circle class="dot-a" cx="' + f(ZP.X(m.cx)) + '" cy="' + f(ZP.Y(m.cy)) + '" r="2.6"/>');
      dot(ZP, -1, 0, "−" + it("a"), out); dot(ZP, 1, 0, it("a"), out);
      out.push(tx("lab a", ZP.X(ZB[0]) + 2, 16, it("c") + " = " + t.num(m.cx, 2) + (m.cy < 0 ? " − " : " + ") +
        t.num(Math.abs(m.cy), 2) + it("i"), "start"));
      // panel (b): the w plane
      axes(WP, WB, [-2, -1, 1, 2], [-1, 1], ["u", "v"], out, t);
      out.push(poly("alt", WP, W2), poly("path", WP, W1), poly("line", WP, jouk(Z3)));
      dot(WP, -2, 0, "−2" + it("a"), out); dot(WP, 2, 0, "2" + it("a"), out);
      out.push(tx("lab a", WP.X(WB[1]) - 2, 16, it("R") + sb("0") + " = " + t.num(m.R0, 3) + it("a"), "end"));
      out.push(tx("num", ZP.X(0), H - 5, vi ? "mặt phẳng " + it("z") : "the " + it("z") + " plane"));
      out.push(tx("num", WP.X(0), H - 5, vi ? "mặt phẳng " + it("w") : "the " + it("w") + " plane"));
      return out.join("");
    },
  };
})());
