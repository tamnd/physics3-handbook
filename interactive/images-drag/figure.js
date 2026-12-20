/* E1, chapter 5, fig:cap-image-lines. A charge q = +5.0 nC at the height a above a grounded metal plane y = 0, and
   its image -q at y = -a. The field lines are those of the pair, traced as trace() of figs/E1/_e1_05.py does it: RK4
   steps of 0.03 along E/|E|, from 16 equal angles on a circle of radius 0.15 round q, until the line comes within
   0.15 of the image. Above the plane they are the real field, solid; below it, in the metal, they are the field of
   the image pair only, dashed and grey. The minus signs sit at x = a t/sqrt(1 - t^2), t = (i + 1/2)/5, at equal steps
   of the induced charge. As in figs/E1/e1-05-image-lines.py, one unit of the drawing is the height of the still
   picture, here 2.0 cm, so the start value draws the still picture. The force is F = kq^2/(2a)^2 with
   k = 1/(4 pi eps0), eps0 = 8.8541878188e-12 F/m (_e1_05.py), the density at the foot is -q/(2 pi a^2), half of the
   induced charge lies within sqrt(3) a, and the part within r is 1 - a/sqrt(a^2 + r^2). */
phbFigure("images-drag", (function () {
  var EPS0 = 8.8541878188e-12, K = 1 / (4 * Math.PI * EPS0), Q = 5.0e-9, UNIT = 2.0;   // cm in one unit
  var BOX = [-3.2, 3.2, -1.9, 2.8];
  var S = 50, W = 340, H = 254, X0 = 170, Y0 = 152;    // 50 px per unit; the box spans 20 to 320 and 12 to 247
  function X(x) { return X0 + S * x; }
  function Y(y) { return Y0 - S * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); })
      .join(" ") + '"/>';
  }
  // a filled head at the point p of the drawing, along the direction d (in px, y down)
  function head(c, px, py, dx, dy) {
    var n = Math.sqrt(dx * dx + dy * dy), ux = dx / n, uy = dy / n, h = 6, w = 3, bx = px - ux * h / 2,
      by = py - uy * h / 2, tx2 = px + ux * h / 2, ty2 = py + uy * h / 2;
    return '<polygon class="' + c + '" points="' + f(tx2) + "," + f(ty2) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  function field(A, x, y) {
    var d1 = Math.pow(x * x + (y - A) * (y - A), 1.5), d2 = Math.pow(x * x + (y + A) * (y + A), 1.5);
    return [x / d1 - x / d2, (y - A) / d1 - (y + A) / d2];
  }
  function dir(A, p) {
    var e = field(A, p[0], p[1]), n = Math.sqrt(e[0] * e[0] + e[1] * e[1]);
    return n > 0 ? [e[0] / n, e[1] / n] : [0, 0];
  }
  var cache = {};
  function lines(A) {
    var key = A.toFixed(4);
    if (cache[key]) return cache[key];
    var out = [], k, i, h = 0.03;
    for (k = 0; k < 16; k++) {
      var t = 2 * Math.PI * (k + 0.5) / 16, p = [0.15 * Math.cos(t), A + 0.15 * Math.sin(t)], pts = [p];
      for (i = 0; i < 4000; i++) {
        var k1 = dir(A, p), k2 = dir(A, [p[0] + h / 2 * k1[0], p[1] + h / 2 * k1[1]]);
        var k3 = dir(A, [p[0] + h / 2 * k2[0], p[1] + h / 2 * k2[1]]), k4 = dir(A, [p[0] + h * k3[0], p[1] + h * k3[1]]);
        p = [p[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), p[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])];
        pts.push(p);
        if (Math.abs(p[0]) > 12 || Math.abs(p[1]) > 12 || Math.sqrt(p[0] * p[0] + (p[1] + A) * (p[1] + A)) < 0.15) break;
      }
      out.push(pts);
    }
    cache[key] = out;
    return out;
  }
  function inbox(p) { return p[0] >= BOX[0] && p[0] <= BOX[1] && p[1] >= BOX[2] && p[1] <= BOX[3]; }
  // the runs of one line inside the box, split where it crosses the plane: [points, above]
  function runs(pts) {
    var out = [], cur = null, i;
    for (i = 0; i < pts.length; i++) {
      var p = pts[i], up = p[1] >= 0;
      if (cur && i > 0 && up !== cur[1]) {
        var q = pts[i - 1], s = q[1] / (q[1] - p[1]), c = [q[0] + s * (p[0] - q[0]), 0];
        cur[0].push(c);
        out.push(cur);
        cur = [[c], up];
      }
      if (!inbox(p)) {
        if (cur) out.push(cur);
        cur = null;
        continue;
      }
      if (!cur) cur = [[], up];
      cur[0].push(p);
    }
    if (cur) out.push(cur);
    return out.filter(function (r) { return r[0].length > 2; });
  }
  // the point at half the length of a run, and the direction there
  function middle(pts) {
    var L = 0, i, s = 0;
    for (i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    for (i = 1; i < pts.length; i++) {
      s += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      if (s >= L / 2) return [pts[i], [pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]], L];
    }
    return null;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a / 100;
      return { a: v.a, F: K * Q * Q / (4 * a * a) * 1e3, sigma: -Q / (2 * Math.PI * a * a) * 1e6, rh: Math.sqrt(3) * v.a,
        part: 1 - v.a / Math.sqrt(v.a * v.a + 4), say: "pull" };
    },
    draw: function (v, m, t) {
      var A = v.a / UNIT, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, s;
      out.push('<rect class="fill-grid" x="' + f(X(BOX[0])) + '" y="' + f(Y(0)) + '" width="' + f(S * (BOX[1] - BOX[0])) +
        '" height="' + f(-S * BOX[2]) + '"/>');
      lines(A).forEach(function (pts) {
        runs(pts).forEach(function (r) {
          if (!r[1]) { out.push(poly("alt", r[0])); return; }
          out.push(poly("line", r[0]));
          var mid = middle(r[0]);
          if (mid && mid[2] > 0.5) out.push(head("fill-ink", X(mid[0][0]), Y(mid[0][1]), mid[1][0], -mid[1][1]));
        });
      });
      out.push(ln("line", X(BOX[0]), Y(0), X(BOX[1]), Y(0)));
      for (i = 0; i < 5; i++) {
        var tt = (i + 0.5) / 5, x = A * tt / Math.sqrt(1 - tt * tt);
        for (s = -1; s <= 1; s += 2) out.push(tx("num", X(s * x), Y(0) + 10, "−"));
      }
      // half of the induced charge lies between the two accent marks, at +-sqrt(3) a
      var xr = Math.sqrt(3) * A;
      for (s = -1; s <= 1; s += 2) out.push(ln("force", X(s * xr), Y(0) - 5, X(s * xr), Y(0) + 5));
      out.push(tx("lab a", X(xr), Y(0) + 25, "√3 <tspan class=\"it\">a</tspan>"));
      out.push(circ("soft", X(0), Y(A), 6.5), tx("lab a", X(0), Y(A) + 3.5, "+"));
      out.push(circ("muted", X(0), Y(-A), 6.5), tx("num", X(0), Y(-A) + 3.5, "−"));
      out.push(tx("lab a", X(0) + 10, Y(A) - 9, '<tspan class="it">q</tspan>', "start"));
      out.push(tx("lab", X(0) + 11, Y(-A) + 4, '−<tspan class="it">q</tspan>', "start"));
      // the height a, twice, on the left of the axis
      var xd = X(-0.46);
      out.push(ln("tick", xd - 3, Y(A), xd + 3, Y(A)), ln("tick", xd - 3, Y(-A), xd + 3, Y(-A)),
        ln("tick", xd, Y(A), xd, Y(-A)));
      out.push(tx("lab", xd - 5, Y(A / 2) + 4, '<tspan class="it">a</tspan>', "end"),
        tx("lab", xd - 5, Y(-A / 2) + 4, '<tspan class="it">a</tspan>', "end"));
      out.push(tx("lab", X(BOX[1]) - 5, Y(-1.6) + 4, t.lang === "vi" ? "kim loại" : "metal", "end"));
      out.push(tx("lab", X(BOX[0]) + 5, Y(-1.6) + 4, '<tspan class="it">a</tspan> = ' + t.num(v.a, 1) + " cm", "start"));
      return out.join("");
    },
  };
})());
