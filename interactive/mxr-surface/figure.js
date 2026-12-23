/* T1, chapter 11, fig:mxr-surface. The energy U(S, V) of one mole of nitrogen, as an ideal gas with C_V = 5R/2
   (sec:mxr-relations). The entropy is counted from the state A at 300 K and 24.94 L, so that
   T = 300 (24.94/V)^(R/C_V) exp((S - S_A)/C_V), p = R T/V and U = C_V T. The surface is drawn as in the still
   picture figs/T1/t1-11-surface.py, seen from the same side, with a coarse mesh on it. The sliders move a state over it; through the state
   run the line at a fixed volume, whose slope is T, and the line at a fixed entropy, whose slope is -p. At the
   start values the state is A: T = 300 K, p = 100.01 kPa and U = 6.24 kJ. */
phbFigure("mxr-surface", (function () {
  var W = 380, H = 250, K = 160, R = 8.314462618, CV = 2.5 * R, TA = 300, VA = 24.94;
  var az = -112 * Math.PI / 180, el = 22 * Math.PI / 180;
  var eye = [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)];
  var n = Math.hypot(eye[0], eye[1]), rt = [-eye[1] / n, eye[0] / n, 0];
  var up = [eye[1] * rt[2] - eye[2] * rt[1], eye[2] * rt[0] - eye[0] * rt[2], eye[0] * rt[1] - eye[1] * rt[0]];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function temp(s, v) { return TA * Math.pow(VA / v, R / CV) * Math.exp(s / CV); }
  function p3(s, v) { return [1.5 * (v - 10) / 30, (s + 5) / 10, (CV * temp(s, v) / 1e3 - 4) / 8]; }
  function rel(p) { return [p[0] - 0.75, p[1] - 0.5, p[2] - 0.45]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function pr(p) { var q = rel(p); return [40 + K * (dot(q, rt) + 0.92), 220 - K * (dot(q, up) + 0.70)]; }
  function seg(c, p, q) {
    var a = pr(p), b = pr(q);
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(b[0]) + '" y2="' + f(b[1]) + '"/>';
  }
  function line(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { var q = pr(p); return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"/>';
  }
  // the quads of the surface, from the back to the front, once
  var quads = [], i, j, vs = [], ss = [];
  for (i = 0; i <= 24; i++) vs.push(10 + 30 * i / 24);
  for (j = 0; j <= 16; j++) ss.push(-5 + 10 * j / 16);
  for (i = 0; i < 24; i++) {
    for (j = 0; j < 16; j++) {
      var q = [p3(ss[j], vs[i]), p3(ss[j], vs[i + 1]), p3(ss[j + 1], vs[i + 1]), p3(ss[j + 1], vs[i])];
      var c = [0, 1, 2].map(function (k) { return (q[0][k] + q[1][k] + q[2][k] + q[3][k]) / 4; });
      quads.push({ d: dot(rel(c), eye), pts: q.map(pr) });
    }
  }
  quads.sort(function (a, b) { return a.d - b.d; });
  var sheet = quads.map(function (o) { return poly("fill-soft", o.pts); }).join(""), mesh = [], pts, k;
  // a coarse mesh on the sheet: every 3.75 L and every 2.5 J/K
  for (i = 0; i <= 24; i += 3) {
    for (pts = [], k = 0; k <= 32; k++) pts.push(pr(p3(-5 + 10 * k / 32, vs[i])));
    mesh.push(pts);
  }
  for (j = 0; j <= 16; j += 4) {
    for (pts = [], k = 0; k <= 48; k++) pts.push(pr(p3(ss[j], 10 + 30 * k / 48)));
    mesh.push(pts);
  }
  sheet += mesh.map(function (m) {
    return '<polyline class="muted" points="' + m.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }).join("");
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = temp(v.s, v.v);
      return { t: t, p: R * t / v.v, u: CV * t / 1e3, say: "state" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, ls = [], lv = [], a, e;
      out.push(seg("axis", [0, 0, 0], [1.62, 0, 0]));
      out.push(seg("axis", [0, 0, 0], [0, 1.1, 0]));
      out.push(sheet);
      out.push(seg("axis", [1.5, 0, 0], [1.5, 0, 1.05]));
      a = pr([1.62, 0, 0]);
      out.push(tx("lab", a[0] + 4, a[1] + 4, it("V"), "start"));
      a = pr([0, 1.1, 0]);
      out.push(tx("lab", a[0] + 2, a[1] - 6, it("S") + " − " + it("S") + '<tspan class="sub">A</tspan>', "start"));
      a = pr([1.5, 0, 1.05]);
      out.push(tx("lab", a[0], a[1] - 6, it("U")));
      for (k = 0; k <= 40; k++) ls.push(p3(-5 + 10 * k / 40, v.v));
      for (k = 0; k <= 60; k++) lv.push(p3(v.s, 10 + 30 * k / 60));
      out.push(line("path", ls));
      out.push(line("line", lv));
      e = pr(p3(5, v.v));
      out.push(tx("lab", e[0], e[1] - 6, vi ? "độ dốc " + it("T") : "slope " + it("T")));
      e = pr(p3(v.s, 40));
      out.push(tx("lab", e[0] - 4, e[1] + 16, (vi ? "độ dốc −" : "slope −") + it("p"), "end"));
      a = pr(p3(0, VA));
      out.push('<circle class="dot" cx="' + f(a[0]) + '" cy="' + f(a[1]) + '" r="2.5"/>');
      out.push(tx("lab", a[0] - 6, a[1] + 4, "A", "end"));
      a = pr(p3(v.s, v.v));
      out.push('<circle class="dot-a" cx="' + f(a[0]) + '" cy="' + f(a[1]) + '" r="4"/>');
      return out.join("");
    },
  };
})());
