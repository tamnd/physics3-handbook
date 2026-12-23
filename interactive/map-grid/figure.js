/* F4, chapter 1, fig:anf-square-map. (a) The lines x = 0.25 to 1.5 and y = 0.25 to 1.5, in steps of 0.25, of the
   z plane, with x = 1 in the accent, the small square of side 0.1 centred on z0 = x0 + i y0 (shaded) and the ray at
   30 degrees (dashed). (b) Their images under the map the reader picks: w = z^2, w = 1/z or w = e^z. The readouts
   are the stretch |f'(z0)| and the turn arg f'(z0), which the image of the small square shows. At the start, the map
   z^2 with z0 = 1 + 0.5i, the picture is the still figs/F4/f4-01-square-map.py: the square goes to a near-square at
   0.75 + i, stretched by |2 z0| = 2.236 and turned by 26.57 degrees, and the ray goes to the ray at 60 degrees. */
phbFigure("map-grid", (function () {
  var W = 420, H = 244, S = 0.1, TOP = 1.5, NS = 61, PX = 200, PY = 6;
  var ZB = [-0.3, 1.85, -0.3, 1.85];
  var WB = [null, [-2.45, 2.6, -0.3, 4.75], [-0.3, 4.75, -4.75, 0.3], [-0.3, 4.75, -0.3, 4.75]];
  var VALS = [0.25, 0.5, 0.75, 1, 1.25, 1.5];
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
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  // the map, as [u, v] from [x, y], and its derivative f'(z0)
  function map(k, x, y) {
    if (k === 1) return [x * x - y * y, 2 * x * y];
    if (k === 2) { var r2 = x * x + y * y; return [x / r2, -y / r2]; }
    var e = Math.exp(x);
    return [e * Math.cos(y), e * Math.sin(y)];
  }
  function deriv(k, x, y) {
    if (k === 1) return [2 * x, 2 * y];
    if (k === 2) { var r4 = Math.pow(x * x + y * y, 2); return [-(x * x - y * y) / r4, 2 * x * y / r4]; }
    var e = Math.exp(x);
    return [e * Math.cos(y), e * Math.sin(y)];
  }
  // a panel: data box b drawn in the square of side PX at the left edge x0
  function panel(b, x0) {
    var s = PX / (b[1] - b[0]);
    return {
      b: b,
      X: function (u) { return x0 + (u - b[0]) * s; },
      Y: function (v) { return PY + (b[3] - v) * s; },
      inside: function (p) { return p[0] >= b[0] && p[0] <= b[1] && p[1] >= b[2] && p[1] <= b[3]; },
    };
  }
  // the parts of a curve that lie in the panel, as polylines
  function clip(c, P, pts) {
    var out = [], run = [];
    pts.forEach(function (p) {
      if (P.inside(p)) run.push([P.X(p[0]), P.Y(p[1])]);
      else { if (run.length > 1) out.push(poly(c, run)); run = []; }
    });
    if (run.length > 1) out.push(poly(c, run));
    return out.join("");
  }
  function seg(a, b, n) {
    var pts = [], i;
    for (i = 0; i < n; i++) pts.push([a[0] + (b[0] - a[0]) * i / (n - 1), a[1] + (b[1] - a[1]) * i / (n - 1)]);
    return pts;
  }
  function square(x0, y0) {
    var h = S / 2, c = [[x0 - h, y0 - h], [x0 + h, y0 - h], [x0 + h, y0 + h], [x0 - h, y0 + h]], pts = [], i;
    for (i = 0; i < 4; i++) pts = pts.concat(seg(c[i], c[(i + 1) % 4], 15).slice(0, 14));
    return pts;
  }
  // the axes of a panel, with the ticks xt on the real axis and yt on the imaginary axis
  function axes(P, out, t, xt, yt) {
    var b = P.b;
    function dg(k) { return k === Math.round(k) ? 0 : 1; }
    out.push(ln("axis", P.X(b[0]), P.Y(0), P.X(b[1]), P.Y(0)), ln("axis", P.X(0), P.Y(b[2]), P.X(0), P.Y(b[3])));
    xt.forEach(function (k) {
      out.push(ln("tick", P.X(k), P.Y(0), P.X(k), P.Y(0) + 3), tx("num", P.X(k), P.Y(0) + 12, t.num(k, dg(k))));
    });
    yt.forEach(function (k) {
      out.push(ln("tick", P.X(0), P.Y(k), P.X(0) - 3, P.Y(k)));
      out.push(tx("num", P.X(0) - 4, P.Y(k) + 3, t.num(k, dg(k)), "end"));
    });
  }
  var TK = [null, [[-2, -1, 1, 2], [1, 2, 3, 4]], [[1, 2, 3, 4], [-1, -2, -3, -4]], [[1, 2, 3, 4], [1, 2, 3, 4]]];
  var ZP = panel(ZB, 8);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(Math.max(1, Math.min(3, v.map)));
      var x0 = Math.max(0.2, Math.min(1.5, v.x0)), y0 = Math.max(0.2, Math.min(1.5, v.y0)), d = deriv(k, x0, y0);
      return {
        map: k, x0: x0, y0: y0, stretch: Math.hypot(d[0], d[1]), turn: Math.atan2(d[1], d[0]) * 180 / Math.PI,
        say: ["sq", "inv", "exp"][k - 1],
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k = m.map, WP = panel(WB[k], 8 + PX + 12), ray = [], sq = square(m.x0, m.y0), i, r;
      function img(pts) { return pts.map(function (p) { return map(k, p[0], p[1]); }); }
      for (i = 0; i < NS; i++) {
        r = 0.02 + 1.58 * i / (NS - 1);
        ray.push([r * Math.cos(Math.PI / 6), r * Math.sin(Math.PI / 6)]);
      }
      // panel (a): the z plane
      axes(ZP, out, t, [0.5, 1, 1.5], [0.5, 1, 1.5]);
      VALS.forEach(function (c) {
        out.push(clip("muted", ZP, [[0, c], [TOP, c]]), clip(c === 1 ? "path" : "muted", ZP, [[c, 0], [c, TOP]]));
      });
      out.push(clip("alt", ZP, ray), '<polygon class="soft" points="' + sq.map(function (p) {
        return f(ZP.X(p[0])) + "," + f(ZP.Y(p[1]));
      }).join(" ") + '"/>');
      out.push(tx("lab", ZP.X(1.85) - 2, ZP.Y(1.85) + 12, it("z"), "end"));
      // panel (b): the images in the w plane
      axes(WP, out, t, TK[k][0], TK[k][1]);
      VALS.forEach(function (c) {
        out.push(clip("muted", WP, img(seg([0, c], [TOP, c], NS))));
        out.push(clip(c === 1 ? "path" : "muted", WP, img(seg([c, 0], [c, TOP], NS))));
      });
      out.push(clip("alt", WP, img(ray)));
      var isq = img(sq);
      if (isq.every(WP.inside)) {
        out.push('<polygon class="soft" points="' + isq.map(function (p) {
          return f(WP.X(p[0])) + "," + f(WP.Y(p[1]));
        }).join(" ") + '"/>');
      } else out.push(clip("line", WP, isq.concat([isq[0]])));
      var name = k === 3 ? "e" + '<tspan class="sup it" dy="-4">z</tspan>' : k === 1 ? it("z") + "²" :
        "1/" + it("z");
      var cx = 20 + 1.5 * PX, y1 = PY + PX + 16;
      out.push(tx("num", 8 + PX / 2, y1, vi ? "mặt phẳng " + it("z") : "the " + it("z") + " plane"));
      out.push(tx("num", cx, y1, (vi ? "ảnh trong mặt phẳng " : "the image in the ") + it("w") +
        (vi ? "" : " plane") + ", " + it("w") + " = " + name));
      out.push(tx("lab a", cx, y1 + 15, "|" + it("f") + "′(" + it("z") + sb("0") + ")| = " + t.num(m.stretch, 3) +
        (vi ? ", góc quay " : ", turn ") + t.num(m.turn, 1) + "°"));
      return out.join("");
    },
  };
})());
