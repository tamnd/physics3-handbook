/* F1, chapter 10, fig:ssm-profiles. The concentration of sugar above a layer at the bottom of still water, as
   figs/F1/f1-10-profiles.py: c/c_s = erfc(eta/2) with eta = x/sqrt(D t) and D = 1e-9 m^2/s.
   On the left against the height x in millimetres, on the right against eta, with the four curves of 1, 4, 16 and
   64 hours of the still in grey with their dashes. The reader sets the time t and a height x. The profile at t is the
   curve in the accent on both sides, and a ring marks the height x on it: at x on the left and at eta = x/sqrt(D t)
   on the right, where all profiles lie on one curve. erfc is the rational form 7.1.26 of Abramowitz and Stegun, to
   1.5e-7. At the start values, 16 h and 10 mm, the graph is the still with the profile of 16 h in the accent. */
phbFigure("ssm-collapse", (function () {
  var W = 400, H = 214, L0 = 40, L1 = 190, R0 = 242, R1 = 392, YT = 20, YB = 168, D = 1e-9, TS = [1, 4, 16, 64];
  var DASH = ["", "stroke-dasharray:4 3", "stroke-dasharray:1.2 2;stroke-linecap:round", "stroke-dasharray:5 2 1.2 2"];
  // the place of the names of the four profiles on the left, in eta, as the still
  var ELAB = [1.2, 0.9, 1.2, 1.5];
  function erfc(z) {
    var s = 1 / (1 + 0.3275911 * Math.abs(z));
    var y = s * (0.254829592 + s * (-0.284496736 + s * (1.421413741 + s * (-1.453152027 + s * 1.061405429))));
    var r = y * Math.exp(-z * z);
    return z >= 0 ? r : 2 - r;
  }
  function c(eta) { return erfc(eta / 2); }
  function scale(th) { return Math.sqrt(D * th * 3600) * 1e3; }            // sqrt(D t) in mm
  function f(x) { return Number(x).toFixed(2); }
  function XL(x) { return L0 + (L1 - L0) * x / 30; }
  function XR(e) { return R0 + (R1 - R0) * e / 5; }
  function Y(y) { return YB - (YB - YT) * y; }
  function ln(k, x1, y1, x2, y2, style) {
    return '<line class="' + k + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(k, x, y, s, anchor, style) {
    return '<text class="' + k + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function poly(k, pts, style) {
    var d = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + k + '" points="' + d + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function left(th) {
    var s = scale(th), pts = [];
    for (var i = 0; i <= 150; i++) pts.push([XL(i / 5), Y(c(i / 5 / s))]);
    return pts;
  }
  function right() {
    var pts = [];
    for (var i = 0; i <= 100; i++) pts.push([XR(i / 20), Y(c(i / 20))]);
    return pts;
  }
  // does the segment from p to q cross the box b = [x0, y0, x1, y1] (Liang and Barsky)
  function seg(p, q, b) {
    var t0 = 0, t1 = 1, dx = q[0] - p[0], dy = q[1] - p[1];
    var pq = [[-dx, p[0] - b[0]], [dx, b[2] - p[0]], [-dy, p[1] - b[1]], [dy, b[3] - p[1]]];
    for (var i = 0; i < 4; i++) {
      var u = pq[i][0], w = pq[i][1];
      if (u === 0) { if (w < 0) return false; continue; }
      var r = w / u;
      if (u < 0) { if (r > t1) return false; if (r > t0) t0 = r; }
      else { if (r < t0) return false; if (r < t1) t1 = r; }
    }
    return true;
  }
  // the names of the four grey profiles on the left: of the boxes on a grid of 2 px (0.56 em a character, 0.75 em
  // above the base line and 0.22 em below) that meet no grey curve, no axis, no name before and not the time at the
  // upper right, and that lie within 6 px of the own curve, the one nearest to the place of the name in the still;
  // found once for each language
  var PLACED = {};
  function place(en) {
    var key = en ? "en" : "vi";
    if (PLACED[key]) return PLACED[key];
    var curves = TS.map(left), boxes = [[L1 - 60, YT - 6, L1, YT + 7]], res = [];
    function free(b) {
      if (boxes.some(function (q) { return q[2] > b[0] && q[0] < b[2] && q[3] > b[1] && q[1] < b[3]; })) return false;
      return !curves.some(function (pts) {
        for (var i = 0; i + 1 < pts.length; i++) if (seg(pts[i], pts[i + 1], b)) return true;
        return false;
      });
    }
    function gap(pts, b) {
      return pts.reduce(function (d, p) {
        var dx = Math.max(b[0] - p[0], 0, p[0] - b[2]), dy = Math.max(b[1] - p[1], 0, p[1] - b[3]);
        return Math.min(d, Math.sqrt(dx * dx + dy * dy));
      }, 1e9);
    }
    TS.forEach(function (th, j) {
      var name = th + (en ? " h" : " giờ"), w = 6.16 * name.length, best = null, score = 1e9;
      var sx = XL(ELAB[j] * scale(th)), sy = Y(c(ELAB[j]));
      for (var x0 = L0 + 2; x0 + w <= L1; x0 += 2) {
        for (var y = YT + 9; y + 2.42 <= YB - 2; y += 2) {
          var b = [x0, y - 8.25, x0 + w, y + 2.42], cx = x0 + w / 2 - sx, cy = y - 3 - sy, d = cx * cx + cy * cy;
          if (d < score && free(b) && gap(curves[j], b) <= 6) { best = { x: x0, y: y, b: b }; score = d; }
        }
      }
      best = best || { x: sx + 4, y: sy - 5, b: [sx + 4, sy - 13.25, sx + 4 + w, sy - 2.58] };
      boxes.push(best.b);
      res.push({ x: best.x, y: best.y, anchor: "start", name: name });
    });
    PLACED[key] = res;
    return res;
  }
  function frame(out, X0, X1, X, xt, xl, t) {
    xt.forEach(function (x) {
      out.push(ln("grid", X(x), YB, X(x), YT), ln("tick", X(x), YB, X(x), YB + 4));
      out.push(tx("num", X(x), YB + 15, t.num(x, 0)));
    });
    [0, 0.5, 1].forEach(function (y) {
      out.push(ln("grid", X0, Y(y), X1, Y(y)), ln("tick", X0 - 4, Y(y), X0, Y(y)));
      out.push(tx("num", X0 - 7, Y(y) + 3.5, t.num(y, y === 0.5 ? 1 : 0), "end"));
    });
    out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
    out.push(tx("lab", X1, YB + 31, xl, "end"), tx("lab", X0 + 4, YT - 8, it("c") + "/" + it("c") + sub("s"), "start"));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = scale(v.t), eta = v.x / s;
      return { t: v.t, s: s, xh: 0.9538725524 * s, eta: eta, c: c(eta), say: eta > 4 ? "far" : "law" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      frame(out, L0, L1, XL, [0, 10, 20, 30], it("x") + " (mm)", t);
      frame(out, R0, R1, XR, [0, 1, 2, 3, 4, 5], it("η"), t);
      TS.forEach(function (th, j) {
        out.push(poly("muted", left(th), "stroke-width:1;" + DASH[j]));
        out.push(poly("muted", right(), "stroke-width:1;" + DASH[j]));
      });
      place(en).forEach(function (b) { out.push(tx("lab", b.x, b.y, b.name, b.anchor, "fill:var(--ink-3,#6b6b6b)")); });
      out.push(tx("lab", XR(1.6) + 5, Y(c(1.6)) - 7, en ? "1, 4, 16 and 64 h" : "1, 4, 16 và 64 giờ", "start",
        "fill:var(--ink-3,#6b6b6b)"));
      // the profile of the reader and the ring at the height x
      out.push(poly("path", left(v.t), "stroke-width:1.6"), poly("path", right(), "stroke-width:1.6"));
      out.push('<circle class="body" cx="' + f(XL(v.x)) + '" cy="' + f(Y(m.c)) + '" r="3.5"/>');
      if (m.eta <= 5) out.push('<circle class="body" cx="' + f(XR(m.eta)) + '" cy="' + f(Y(m.c)) + '" r="3.5"/>');
      out.push(tx("lab a", L1, YT + 4, it("t") + " = " + v.t + (en ? " h" : " giờ"), "end"));
      out.push(tx("lab a", R1, YT + 4, it("η") + " = " + t.num(Math.min(m.eta, 99), 2), "end"));
      return out.join("");
    },
  };
})());
