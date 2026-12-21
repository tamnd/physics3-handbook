/* E1, chapter 5, fig:cap-fringe-ratio. The capacitance of two long parallel strips of width w at the distance d, for
   each unit of length, divided by eps0 w/d: strip_ratio() of figs/E1/_e1_05.py. The method of moments puts 400
   segments on each strip, closer together near the edges (x = -w/2 cos(pi k/400)), sets the top strip at +1/2 and
   the bottom one at -1/2 (eps0 = 1), and solves for the charge of each segment; here by Gaussian elimination with
   partial pivoting. The grey dots and line are the seven values of the still picture, figs/E1/e1-05-fringe-ratio.py,
   for w/d = 1, 2, 5, 10, 20, 50 and 100; the accent dot is the w/d that the reader sets. */
phbFigure("plates-fringing", (function () {
  var N = 400, WD = [1, 2, 5, 10, 20, 50, 100];
  var W = 340, H = 214, GX0 = 54, GX1 = 314, GY0 = 176, GY1 = 26;   // log10(w/d) from 0 to 2, the ratio from 1.0 to 2.2
  function GX(u) { return GX0 + (GX1 - GX0) * u / 2; }
  function GY(r) { return GY0 - (GY0 - GY1) * (r - 1) / 1.2; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  // the integral of ln sqrt((x - x')^2 + y^2) dx' for x' from x1 to x2 (_seg_log)
  function seg(x, y, x1, x2) {
    function g(u) { return u * Math.log(u * u + y * y) / 2 - u + y * Math.atan2(u, y); }
    return g(x - x1) - g(x - x2);
  }
  var cache = {};
  function ratio(wd) {
    var key = String(wd);
    if (key in cache) return cache[key];
    var w = Number(wd), d = 1, xe = [], xc = [], a = [], b = [], i, j, k;
    for (i = 0; i <= N; i++) xe.push(-w / 2 * Math.cos(Math.PI * i / N));
    for (i = 0; i < N; i++) xc.push((xe[i] + xe[i + 1]) / 2);
    for (i = 0; i < N; i++) {
      var row = new Float64Array(N);
      for (j = 0; j < N; j++) row[j] = -(seg(xc[i], 0, xe[j], xe[j + 1]) - seg(xc[i], d, xe[j], xe[j + 1])) / (2 * Math.PI);
      a.push(row);
      b.push(0.5);
    }
    for (k = 0; k < N; k++) {
      var p = k;
      for (i = k + 1; i < N; i++) if (Math.abs(a[i][k]) > Math.abs(a[p][k])) p = i;
      var t = a[k]; a[k] = a[p]; a[p] = t;
      t = b[k]; b[k] = b[p]; b[p] = t;
      var ak = a[k];
      for (i = k + 1; i < N; i++) {
        var ai = a[i], q = ai[k] / ak[k];
        if (q === 0) continue;
        for (j = k; j < N; j++) ai[j] -= q * ak[j];
        b[i] -= q * b[k];
      }
    }
    var s = new Float64Array(N), sum = 0;
    for (i = N - 1; i >= 0; i--) {
      var r = b[i];
      for (j = i + 1; j < N; j++) r -= a[i][j] * s[j];
      s[i] = r / a[i][i];
    }
    for (i = 0; i < N; i++) sum += s[i] * (xe[i + 1] - xe[i]);
    cache[key] = sum / (w / d);
    return cache[key];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = ratio(v.wd);
      return { wd: v.wd, ratio: r, pct: 100 * (r - 1), say: "edge" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, u, pts = [];
      [1.5, 2].forEach(function (r) { out.push(ln("grid", GX(0), GY(r), GX(2), GY(r))); });
      [1, 10, 100].forEach(function (x) { out.push(ln("grid", GX(Math.log10(x)), GY(1), GX(Math.log10(x)), GY(2.2))); });
      [2, 3, 4, 5, 6, 7, 8, 9, 20, 30, 40, 50, 60, 70, 80, 90].forEach(function (x) {
        out.push(ln("tick", GX(Math.log10(x)), GY0, GX(Math.log10(x)), GY0 + 3));
      });
      out.push(ln("axis", GX(0), GY0, GX(2), GY0), ln("axis", GX(0), GY0, GX(0), GY(2.2)));
      [1, 10, 100].forEach(function (x) {
        out.push(ln("tick", GX(Math.log10(x)), GY0, GX(Math.log10(x)), GY0 + 5),
          tx("num", GX(Math.log10(x)), GY0 + 16, String(x)));
      });
      [1, 1.5, 2].forEach(function (r) { out.push(tx("num", GX(0) - 5, GY(r) + 3.5, t.num(r, 1), "end")); });
      out.push(tx("lab", GX(2), GY0 + 32, it("w") + "/" + it("d"), "end"));
      out.push(tx("lab", GX(0) - 30, 14, it("C") + " " + it("d") + "/(" + it("ε") + '<tspan class="sub" dy="3">0</tspan>' +
        '<tspan dy="-3"> </tspan>' + it("A") + ")", "start"));
      // the seven dots of the still picture, grey, and the live one in the accent colour
      WD.forEach(function (x) { pts.push([GX(Math.log10(x)), GY(ratio(x))]); });
      out.push('<polyline class="muted" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      pts.forEach(function (p) { out.push(circ("fill-ink", p[0], p[1], 2.4)); });
      u = Math.log10(v.wd);
      // the printed values of the text, 1.17 at w = 10d and 1.02 at w = 100d, unless the live dot is near them
      if (Math.abs(u - 1) > 0.2) out.push(tx("num", pts[3][0] + 6, pts[3][1] - 6, t.num(ratio(10), 2), "start"));
      if (Math.abs(u - 2) > 0.2) out.push(tx("num", pts[6][0] - 6, pts[6][1] - 6, t.num(ratio(100), 2), "end"));
      var x = GX(u), y = GY(m.ratio);
      out.push(ln("ref", x, y, x, GY0));
      out.push(circ("dot-a", x, y, 3.6));
      k = u > 1.75 ? "end" : "start";
      out.push(tx("lab a", x + (k === "end" ? -7 : 7), y - 7, t.num(m.ratio, 2), k));
      return out.join("");
    },
  };
})());
