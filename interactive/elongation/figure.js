/* A1, chapter 3, fig:kep-elongation-geometry. The greatest elongation of an inner planet, as
   figs/A1/a1-03-elongation-geometry.py, to scale: the Sun, the Earth 1 au below it, the orbit of the planet, a circle
   of radius a about the Sun, and an arc of the orbit of the Earth (dashed). At the greatest eastern elongation the
   line of sight from the Earth (accent) touches the orbit on the left, and the triangle of the Sun, the planet and the
   Earth has a right angle at the planet. Its hypotenuse is 1 au and the side opposite the angle eps_max at the Earth
   is a, so a = sin eps_max in au (eq:kep-inner-radius). The dashed line touches the orbit on the right, at the
   greatest western elongation. The reader sets eps_max, and the orbit, the triangle and the two lines of sight follow.
   The reader also turns the planet on its orbit from its greatest eastern elongation, anticlockwise as it moves, with
   the Earth held still, as seen from a frame that turns with the Earth: a dot and a ring mark the planet, a thin accent line
   joins it to the Earth, and an arc at the Earth marks its elongation. The model gives a, the elongation E of the
   planet at that place (east or west of the Sun), the angle at the planet between the Sun and the Earth, and the
   distance from the Earth to the planet. The elongation is largest, eps_max, where the line of sight touches the
   orbit, and there the angle at the planet is 90 degrees. The planet is named Venus for a between 0.695 and
   0.755 au, Mercury for a between 0.29 and 0.48 au (its distance runs from 0.307 to 0.467 au), and "planet"
   otherwise. At the start values, eps_max = 46.3 degrees and the turn 0, the picture is the still, with Venus at its
   greatest eastern elongation. */
phbFigure("elongation", (function () {
  var S = 1.375;                                      // px of this drawing in a point of the still
  var ML = 14, MT = 7;                                 // room (pt) added at the left and the top of the still, for the labels
  var W = (224.59 + ML) * S, H = (176.84 + MT) * S, D = Math.PI / 180;
  var K = 85.01, X0 = 106.75 + ML, Y0 = 76.09 + MT;   // the still: pt per au, and the Sun on the page (pt)
  var TAIL = 0.3 * Math.cos(46.3 * D);                // the line of sight runs this far (au) past the tangent point
  function X(x) { return S * (X0 + K * x); }
  function Y(y) { return S * (Y0 - K * y); }
  function near(x, y) { return Math.abs(x - y) < 1e-6; }
  function fix1(x, vi) { var s = x.toFixed(1); return vi ? s.replace(".", ",") : s; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function sw(w, dash) { return ' style="stroke-width:' + f(w * S) + (dash ? ";stroke-dasharray:" + dash : "") + '"'; }
  var MUTED = ' style="fill:var(--ink-3, #6b6b6b)"';
  // an arc about (cx, cy) in page px, of radius r, from the angle a0 to a1 (degrees, anticlockwise on the page)
  function arc(c, cx, cy, r, a0, a1, extra) {
    var p = [], n = 40, k;
    for (k = 0; k <= n; k++) {
      var a = (a0 + (a1 - a0) * k / n) * D;
      p.push(f(cx + r * Math.cos(a)) + "," + f(cy - r * Math.sin(a)));
    }
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"' + (extra || "") + "/>";
  }

  // the geometry, in au, with the Sun at the origin and the Earth at (0, -1)
  function geom(eps, th) {
    var a = Math.sin(eps * D), al = (180 + eps) * D;
    var V = [a * Math.cos(al), a * Math.sin(al)];                 // the tangent point on the eastern side
    var b = (180 + eps + th) * D, P = [a * Math.cos(b), a * Math.sin(b)];
    var d = [P[0], P[1] + 1], dist = Math.hypot(d[0], d[1]);
    var e = Math.atan2(-d[0], d[1]) / D;                          // the elongation, east (to the left) positive
    var ps = [-P[0], -P[1]], pe = [-P[0], -1 - P[1]];             // from the planet to the Sun and to the Earth
    var ang = Math.acos(Math.max(-1, Math.min(1, (ps[0] * pe[0] + ps[1] * pe[1]) / (a * dist)))) / D;
    return { a: a, V: V, P: P, e: e, dist: dist, ang: ang };
  }
  function names(a) {
    if (a >= 0.695 && a <= 0.755) return { en: "Venus", vi: "Sao Kim", oen: "orbit of Venus", ovi: "quỹ đạo Sao Kim" };
    if (a >= 0.29 && a <= 0.48) return { en: "Mercury", vi: "Sao Thủy", oen: "orbit of Mercury", ovi: "quỹ đạo Sao Thủy" };
    return { en: "planet", vi: "hành tinh", oen: "orbit of the planet", ovi: "quỹ đạo hành tinh" };
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var g = geom(v.eps, v.th), say;
      if (near(v.th, 0)) say = "gre";
      else if (near(v.th, 180 - 2 * v.eps)) say = "grw";
      else if (near(v.th, 90 - v.eps)) say = "inf";
      else if (near(v.th, -90 - v.eps)) say = "sup";
      else say = g.e > 0 ? "east" : "west";
      return {
        a: g.a, e: Math.abs(g.e), side: g.e > 0 ? "east" : "west", ang: g.ang, d: g.dist,
        eps_en: fix1(v.eps, false), eps_vi: fix1(v.eps, true), say: say,
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = geom(v.eps, v.th), nm = names(g.a), out = [];
      var V = g.V, P = g.P, E = [0, -1], a = g.a, c = Math.cos(v.eps * D), s = Math.sin(v.eps * D);
      var L = c + TAIL;
      out.push('<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>');
      // the orbit of the planet and an arc of the orbit of the Earth
      out.push(circ("line", X(0), Y(0), K * S * a, sw(0.5)));
      out.push(arc("muted", X(0), Y(0), K * S, 232, 308, sw(0.5, f(2.39 * S) + " " + f(1.79 * S))));
      // the two lines of sight that touch the orbit; the western one is dashed
      out.push(ln("path", X(0), Y(-1), X(-L * s), Y(-1 + L * c), sw(0.8)));
      out.push(ln("muted", X(0), Y(-1), X(L * s), Y(-1 + L * c), sw(0.5, f(2.39 * S) + " " + f(1.79 * S))));
      // the right triangle: the Earth to the Sun, the Sun to the planet, the right angle at the planet
      out.push(ln("line", X(0), Y(-1), X(0), Y(0), sw(0.8)), ln("line", X(0), Y(0), X(V[0]), Y(V[1]), sw(0.8)));
      var ux = -s, uy = c, wx = -V[0] / a, wy = -V[1] / a, q = 6 / K;   // along the line of sight, toward the Sun
      var p1 = [V[0] - q * ux, V[1] - q * uy], p2 = [p1[0] + q * wx, p1[1] + q * wy], p3 = [V[0] + q * wx, V[1] + q * wy];
      out.push('<polyline class="line" points="' + [p1, p2, p3].map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); })
        .join(" ") + '"' + sw(0.5) + "/>");
      // the angle eps_max at the Earth, between the Sun (up) and the line of sight
      out.push(arc("line", X(0), Y(-1), 15.9 * S, 90, 90 + v.eps, sw(0.5)));
      // the reader's place of the planet: the line of sight to it and its elongation, when it is not at the tangent
      if (!near(v.th, 0)) {
        out.push(ln("muted", X(0), Y(0), X(P[0]), Y(P[1]), sw(0.4)));
        out.push(ln("path", X(0), Y(-1), X(P[0]), Y(P[1]), sw(0.5)));
        if (Math.abs(g.e) > 0.5) out.push(arc("path", X(0), Y(-1), 24 * S, 90, 90 + g.e, sw(0.6)));
      }
      // the labels of the still
      var pe = [-0.2 * s, -1 + 0.2 * c];
      out.push(tx("lab it", X(pe[0]) - 4.5 * S, Y(pe[1]) + 1.0 * S, 'ε<tspan class="sub" dy="' + f(1.9 * S) +
        '" style="font-style:normal">max</tspan>', "end"));
      out.push(tx("lab it", X(0.5 * V[0]) - 2.9 * S, Y(0.5 * V[1]) - 3.2 * S, "a", "end"));
      out.push(tx("lab", X(0) + 4.7 * S, Y(-0.5) + 2.7 * S, "1 au", "start"));
      // the bodies
      out.push(circ("dot-a", X(0), Y(0), 4.24 * S), circ("dot", X(0), Y(-1), 2.97 * S), circ("dot-a", X(V[0]), Y(V[1]), 2.55 * S));
      if (!near(v.th, 0)) {
        out.push(circ("dot-a", X(P[0]), Y(P[1]), 2.55 * S), circ("path", X(P[0]), Y(P[1]), 5 * S, sw(0.6)));
      }
      // the name of the Sun, above right as the still, or below right when the planet is there
      var sunUp = !(P[0] > -0.05 && P[0] < 0.6 && P[1] > -0.03 && P[1] < 0.25);
      out.push(tx("lab", (111.3 + ML) * S, (sunUp ? 71.5 + MT : Y0 + 15) * S, vi ? "Mặt Trời" : "Sun", "start"));
      out.push(tx("lab", X(0), (173.03 + MT) * S, vi ? "Trái Đất" : "Earth"));
      out.push(tx("lab", X(V[0]) - 4.3 * S, Y(V[1]) + 2.84 * S, vi ? nm.vi : nm.en, "end"));
      out.push(tx("lab a", X(-L * s) - 3 * S, Y(-1 + L * c) + 2.1 * S, vi ? "đường ngắm" : "line of sight", "end"));
      // the name of the orbit, above it, unless the planet is there
      if (!(P[1] > 0.5 * a && Math.abs(P[0]) < 0.42)) out.push(tx("lab", X(0), Y(a) - 4.8 * S, vi ? nm.ovi : nm.oen));
      out.push(tx("lab", X(0.5299) + 5.7 * S, Y(-0.848) + 3.1 * S, vi ? "quỹ đạo Trái Đất" : "orbit of the Earth", "start",
        MUTED));
      return out.join("");
    },
  };
})());
