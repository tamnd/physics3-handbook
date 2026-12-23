/* Q1, chapter 5, fig:xry-bragg-planes. X-rays of molybdenum K-alpha 1, lambda = 71.07 pm, on the planes of rock
   salt, d = a/2 = 0.28194 nm, the numbers of sec:xry-bragg. Left: three of the planes and their rays at the glancing
   angle theta that the reader sets. Right: the intensity of the waves from N planes, each of the same strength,
   over the intensity when all N are in phase: sin^2(N phi/2) / (N^2 sin^2(phi/2)) with the phase step
   phi = 2 pi (2 d sin theta) / lambda between neighbouring planes. The peaks lie at the angles of eq:xry-bragg,
   n = 1 to 4, and they get narrower as N grows. */
phbFigure("bragg-planes", (function () {
  var D = 0.28194, LAM = 0.07107, NMAX = 4;
  var W = 400, HT = 232, TOP = 30, BOT = 192;
  var R = { x0: 214, x1: 388, a: 3, b: 33 };
  function f(x) { return Number(x).toFixed(2); }
  function px(th) { return R.x0 + (R.x1 - R.x0) * (th - R.a) / (R.b - R.a); }
  function py(i) { return BOT - (BOT - TOP) * i; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function path(th) { return 2 * D * Math.sin(th * Math.PI / 180) / LAM; }   // the extra path in wavelengths
  function inten(th, n) {
    var h = Math.PI * path(th), s = Math.sin(h);
    if (Math.abs(s) < 1e-9) return 1;
    var q = Math.sin(n * h) / (n * s);
    return q * q;
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = path(v.th), i = inten(v.th, v.N);
      return { path: p, I: 100 * i, n: Math.round(p), say: i >= 0.5 ? "bright" : "dark" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], k, j;
      var a = v.th * Math.PI / 180, cs = Math.cos(a), sn = Math.sin(a), X = 96, Y0 = 92, DY = 30, LR = 82;
      for (k = 0; k < 3; k++) {
        for (j = 0; j < 7; j++) out.push('<circle class="dot" cx="' + f(18 + 26 * j) + '" cy="' + f(Y0 + DY * k) +
          '" r="2.4"/>');
      }
      for (k = 0; k < 3; k++) {
        var y = Y0 + DY * k;
        out.push(ln("path", X - LR * cs, y - LR * sn, X, y), ln("path", X, y, X + LR * cs, y - LR * sn));
      }
      out.push(tx("lab", 18, Y0 + 2 * DY + 22, it("d") + " = " + t.num(D, 5) + " nm, " + it("λ") + " = " +
        t.num(71.07, 2) + " pm", "start"));
      out.push(tx("lab a", 18, TOP - 10, it("θ") + " = " + t.num(v.th, 2) + "°, " + it("N") + " = " + v.N, "start"));
      out.push(tx("lab a", 18, TOP + 8, "2" + it("d") + " sin " + it("θ") + " = " + t.num(m.path, 3) + " " + it("λ"),
        "start"));
      [5, 10, 15, 20, 25, 30].forEach(function (th) {
        out.push(ln("tick", px(th), BOT, px(th), BOT + 3), tx("num", px(th), BOT + 13, String(th)));
      });
      [0, 0.5, 1].forEach(function (q) {
        out.push(ln("tick", R.x0 - 3, py(q), R.x0, py(q)), tx("num", R.x0 - 5, py(q) + 3.5, t.num(q, q % 1 ? 1 : 0),
          "end"));
      });
      out.push(ln("axis", R.x0, BOT, R.x1, BOT), ln("axis", R.x0, BOT, R.x0, TOP));
      out.push(tx("lab", R.x1, BOT + 27, it("θ") + " (°)", "end"));
      out.push(tx("lab", R.x0 - 6, TOP - 16, it("I") + "/" + it("I") + '<tspan class="sub" dy="3">max</tspan>' +
        '<tspan dy="-3">\u200b</tspan>', "start"));
      for (k = 1; k <= NMAX; k++) {
        var tb = Math.asin(k * LAM / (2 * D)) * 180 / Math.PI;
        out.push(tx("num", px(tb), TOP - 4, it("n") + " = " + k));
      }
      var pts = [];
      for (k = 0; k <= 1500; k++) {
        var th = R.a + (R.b - R.a) * k / 1500;
        pts.push(f(px(th)) + "," + f(py(inten(th, v.N))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(px(v.th)) + '" cy="' + f(py(m.I / 100)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
