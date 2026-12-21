/* F3, chapter 1, fig:vec-turning-arrow. (a) The arrow A e^{i(omega t - phi)} (accent) in the complex plane, the dashed
   arrow x~ = A e^{-i phi} at t = 0, the circle of radius A and the shadow x(t) on the real axis; (b) A cos(omega t - phi)
   against omega t from 0 to 2 pi + 1, with the dashed crest at omega t = phi and the dot at the time of the slider, as
   in the still program figs/F3/f3-01-turning-arrow.py. At omega t = 160 and phi = 40 degrees it is the still picture. */
phbFigure("turning-arrow", (function () {
  var W = 600, H = 232, CX = 104, CY = 112, R = 64, TAU = 2 * Math.PI, TMAX = TAU + 1;
  var GX0 = 262, GX1 = 572, GY = 112, GA = 64;

  function f(x) { return Number(x).toFixed(2); }
  function r9(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2, hc) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = 7, w = 3.2;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + (hc || c) + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arc(c, r, a0, a1) {              // a counterclockwise arc of radius r about the origin of (a), in radians
    var pts = [], i, n = Math.max(2, Math.ceil(Math.abs(a1 - a0) * 20));
    for (i = 0; i <= n; i++) pts.push(f(CX + r * Math.cos(a0 + (a1 - a0) * i / n)) + "," + f(CY - r * Math.sin(a0 + (a1 - a0) * i / n)));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function X(u) { return GX0 + (GX1 - GX0) * u / TMAX; }
  function Y(x) { return GY - GA * x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ang = v.u - v.phi, x = r9(Math.cos(ang * Math.PI / 180));
      return { ang: ang, x: x, say: x > 0 ? "right" : x < 0 ? "left" : "zero" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, pts = [];
      var vi = t.lang === "vi", p = v.phi * Math.PI / 180, u = v.u * Math.PI / 180, g = u - p;
      var tipx = CX + R * Math.cos(g), tipy = CY - R * Math.sin(g), sx = CX + R * m.x;
      // (a) the axes, the circle, the arrow at t = 0 and its angle
      out.push(arrow("line", CX - 86, CY, CX + 92, CY, "fill-ink"), arrow("line", CX, CY + 82, CX, CY - 90, "fill-ink"));
      out.push(tx("lab", CX + 94, CY + 4, "Re", "start"), tx("lab", CX + 6, CY - 84, "Im", "start"));
      out.push('<circle class="alt" cx="' + CX + '" cy="' + CY + '" r="' + R + '"/>');
      if (v.phi > 0) {
        out.push(arrow("alt", CX, CY, CX + R * Math.cos(p), CY + R * Math.sin(p), "fill-ink"));
        out.push(tx("lab it", CX + R * Math.cos(p) + 6, CY + R * Math.sin(p) + 12, "x̃", "start"));
        out.push(arc("muted", 22, -p, 0), tx("lab it", CX + 32 * Math.cos(p / 2), CY + 32 * Math.sin(p / 2) + 6, "φ", "start"));
      }
      // the turning arrow, its angle, the turn and the shadow
      var gw = ((g % TAU) + TAU) % TAU;
      if (gw > 0.05) {
        out.push(arc("muted", 18, 0, gw));
        var lm = gw / 2;
        var rl = gw > Math.PI ? 38 : 30;
        out.push(tx("lab", CX + rl * Math.cos(lm), CY - rl * Math.sin(lm) + 4, it("ωt") + " − " + it("φ"), Math.cos(lm) >= 0 ? "start" : "end"));
      }
      out.push(arc("muted", 75, g + 0.25, g + 0.62));
      out.push(arrow("muted", CX + 75 * Math.cos(g + 0.6), CY - 75 * Math.sin(g + 0.6),
        CX + 75 * Math.cos(g + 0.75), CY - 75 * Math.sin(g + 0.75), "fill-ink"));
      out.push(tx("lab it", CX + 86 * Math.cos(g + 0.5), CY - 86 * Math.sin(g + 0.5) + 4, "ω"));
      out.push(ln("ref", tipx, tipy, sx, CY));
      out.push(arrow("path", CX, CY, tipx, tipy, "fill-a"));
      out.push(tx("lab a it", CX + 0.55 * R * Math.cos(g) - 9 * Math.sin(g), CY - 0.55 * R * Math.sin(g) - 9 * Math.cos(g) + 4, "A"));
      out.push('<circle class="dot-a" cx="' + f(tipx) + '" cy="' + f(tipy) + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(sx) + '" cy="' + CY + '" r="3"/>');
      out.push(tx("lab", sx, CY + (Math.sin(g) > 0 ? 16 : -8), it("x") + "(" + it("t") + ")"));
      out.push(tx("num", CX, H - 8, vi ? "(a) mũi tên quay" : "(a) the turning arrow"));
      // (b) the shadow against the time
      out.push(arrow("axis", GX0, GY, GX1 + 4, GY, "fill-ink"), ln("axis", GX0, GY + GA + 8, GX0, GY - GA - 8));
      [[-1, "−" + it("A")], [1, it("A")]].forEach(function (q) {
        out.push(ln("tick", GX0 - 4, Y(q[0]), GX0, Y(q[0])), tx("lab", GX0 - 6, Y(q[0]) + 4, q[1], "end"));
      });
      [[Math.PI, "π/" + it("ω")], [TAU, "2π/" + it("ω")]].forEach(function (q) {
        out.push(ln("tick", X(q[0]), GY, X(q[0]), GY + 4), tx("num", X(q[0]), GY + 15, q[1]));
      });
      out.push(tx("lab it", GX1 + 8, GY + 4, "t", "start"), tx("lab it", GX0 + 6, GY - GA - 6, "x", "start"));
      for (i = 0; i <= 300; i++) pts.push(f(X(TMAX * i / 300)) + "," + f(Y(Math.cos(TMAX * i / 300 - p))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", X(p), GY, X(p), Y(1)), ln("tick", X(p), GY, X(p), GY + 4));
      if (Math.abs(p - Math.PI) > 0.5 && p > 0.3) out.push(tx("num", X(p), GY + 15, "φ/" + it("ω")));
      out.push(ln("ref", X(u), GY, X(u), Y(m.x)));
      out.push('<circle class="dot-a" cx="' + f(X(u)) + '" cy="' + f(Y(m.x)) + '" r="3"/>');
      out.push(tx("lab a", X(p + 2.4), Y(1) - 6, it("A") + " cos(" + it("ωt") + " − " + it("φ") + ")", "start"));
      out.push(tx("num", (GX0 + GX1) / 2, H - 8, vi ? "(b) bóng theo thời gian" : "(b) the shadow against time"));
      return out.join("");
    },
  };
})());
