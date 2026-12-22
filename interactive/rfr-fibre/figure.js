/* E3, chapter 2, fig:rfr-fibre. A step-index fibre cut along its axis: the core of index n1 = 1.48 and half-width
   0.6 between two bands of cladding of index n2, out to the half-width 1.05, with the flat end at x = 0 in air. A ray
   from below on the left meets the end at the axis at theta from the axis and goes on in the core at theta', with
   sin(theta) = n1 sin(theta'). It meets the boundary at 90 - theta' from the normal. If n1 cos(theta') >= n2 it is
   totally reflected and zig-zags along the core. Otherwise a part of it leaves into the cladding at each meeting, at
   phi from the normal, n1 cos(theta') = n2 sin(phi) (drawn dashed in the accent at the first meeting), and the part
   that is reflected goes on grey and dashed, fading along the fibre. The thin dashed lines in the air show the acceptance cone of half-angle theta_a, sin(theta_a) =
   sqrt(n1^2 - n2^2). The coordinates are those of the still picture, figs/E3/e3-02-fibre.py; the names of the core
   and the cladding sit where no ray can go, so that a moving ray never crosses them. */
phbFigure("rfr-fibre", (function () {
  var N1 = 1.48, A = 0.6, B = 1.05, XL = 6.4, S = 40, W = 348, H = 108, R = Math.PI / 180;
  var WORDS = {
    en: { clad: "cladding", core: "core", air: "air" },
    vi: { clad: "lớp vỏ", core: "lõi", air: "không khí" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return (x + 2.15) * S; }
  function Y(y) { return (1.4 - y) * S; }
  function ln(c, p, q, extra) {
    return '<line class="' + c + '" x1="' + f(X(p[0])) + '" y1="' + f(Y(p[1])) + '" x2="' + f(X(q[0])) + '" y2="' +
      f(Y(q[1])) + '"' + (extra || "") + "/>";
  }
  function box(c, x0, y0, x1, y1, extra) {
    return '<rect class="' + c + '" x="' + f(X(x0)) + '" y="' + f(Y(y1)) + '" width="' + f((x1 - x0) * S) +
      '" height="' + f((y1 - y0) * S) + '"' + (extra || "") + "/>";
  }
  function tx(c, p, s, anchor) {
    return '<text class="' + c + '" x="' + f(X(p[0])) + '" y="' + f(Y(p[1])) + '" text-anchor="' + (anchor || "start") +
      '">' + s + "</text>";
  }
  // an arrowhead in the middle of the segment pq, pointing from p to q
  function head(p, q) {
    var dx = X(q[0]) - X(p[0]), dy = Y(q[1]) - Y(p[1]), l = Math.sqrt(dx * dx + dy * dy);
    if (l < 12) return "";
    var ux = dx / l, uy = dy / l, cx = X(p[0]) + dx / 2 + 3.5 * ux, cy = Y(p[1]) + dy / 2 + 3.5 * uy;
    var pts = [[cx, cy], [cx - 7 * ux - 3 * uy, cy - 7 * uy + 3 * ux], [cx - 7 * ux + 3 * uy, cy - 7 * uy - 3 * ux]];
    return '<polygon class="fill-a" points="' + pts.map(function (z) { return f(z[0]) + "," + f(z[1]); }).join(" ") +
      '"/>';
  }
  // the path in the core from the end, at tc degrees up from the axis, reflected at y = +-A, to x = XL
  function zigzag(tc) {
    var pts = [[0, 0]], p = [0, 0], s = 1, k = Math.tan(tc * R);
    if (k <= 0) return [[0, 0], [XL, 0]];
    for (;;) {
      var x = p[0] + (s * A - p[1]) / (s * k);
      if (x >= XL) { pts.push([XL, p[1] + s * k * (XL - p[0])]); return pts; }
      p = [x, s * A];
      pts.push(p);
      s = -s;
    }
  }
  function sub(v, s) { return '<tspan class="it">' + v + '</tspan><tspan class="sub" dy="3">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tcore = Math.asin(Math.sin(v.th * R) / N1) / R;
      var bnd = 90 - tcore, tc = Math.asin(v.n2 / N1) / R, na = Math.sqrt(N1 * N1 - v.n2 * v.n2);
      return { tcore: tcore, bnd: bnd, tc: tc, ta: Math.asin(na) / R, na: na, say: bnd >= tc ? "kept" : "lost" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, pts;
      // the fibre: the cladding light, the core darker, the boundaries thin, the outside and the end thick
      out.push(box("fill-grid", 0, -B, XL, B, ' fill-opacity="0.45"'));
      out.push(box("fill-grid", 0, -A, XL, A));
      out.push(ln("muted", [0, A], [XL, A]), ln("muted", [0, -A], [XL, -A]));
      out.push(ln("line", [0, B], [XL, B]), ln("line", [0, -B], [XL, -B]), ln("line", [0, -B], [0, B]));
      out.push(ln("ref", [-1.9, 0], [3.0, 0]));
      // the acceptance cone in the air
      for (i = -1; i <= 1; i += 2) {
        var a = (180 - i * m.ta) * R;
        out.push(ln("ref", [0, 0], [1.35 * Math.cos(a), 1.35 * Math.sin(a)]));
      }
      var ac = (180 - m.ta) * R;
      // the name of the cone to the left of the end of its upper line, centred on it
      out.push(tx("lab", [1.35 * Math.cos(ac) - 0.12, 1.35 * Math.sin(ac) - 0.1], sub("θ", "a"), "end"));
      // the ray in the air, kept inside the picture
      var L = Math.min(2.0, 1.25 / Math.max(Math.sin(v.th * R), 1e-9));
      var q0 = [-L * Math.cos(v.th * R), -L * Math.sin(v.th * R)];
      out.push(ln("path", q0, [0, 0]), head(q0, [0, 0]));
      if (m.say === "kept") {
        pts = zigzag(m.tcore);
        for (i = 0; i + 1 < pts.length; i++) out.push(ln("path", pts[i], pts[i + 1]), head(pts[i], pts[i + 1]));
      } else {
        pts = zigzag(m.tcore);
        var h1 = pts[1], phi = Math.asin(Math.min(1, N1 * Math.cos(m.tcore * R) / v.n2));
        var o1 = [h1[0] + (B - A) * Math.tan(phi), B];
        if (o1[0] > XL) o1 = [XL, A + (XL - h1[0]) / Math.tan(phi)];
        out.push(ln("path", [0, 0], h1), head([0, 0], h1));
        if (pts.length > 2) out.push(ln("path", h1, o1, ' stroke-dasharray="5 3"'));
        for (i = 1; i + 1 < pts.length; i++) out.push(ln("alt", pts[i], pts[i + 1]));
      }
      // the names where no ray can go: the core below the axis before the first reflection at the lower boundary,
      // and the lower band of the cladding (a ray that leaves the core first meets the upper boundary)
      out.push(tx("lab", [0.12, -0.42], w.core + ' ' + sub("n", "1")));
      out.push(tx("lab", [0.12, -0.9], w.clad + ' ' + sub("n", "2")));
      out.push(tx("lab", [-2.08, 0.52], w.air));
      return out.join("");
    },
  };
})());
