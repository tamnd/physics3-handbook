/* T1, chapter 14, fig:stt-hits. The speeds of 2000 molecules in units of the root-mean-square speed. Pairs picked by
   lot collide: each hit keeps their energy and momentum and gives them a new direction by lot. The still figure shows
   the start with one speed after 1 and after 8 hits for each molecule, and this one uses the same numbers by lot
   (collide() of figs/T1/_t1_14.py), so the bars are the same. The curve is eq:stt-maxwell-boltzmann with v_rms = 1. */
phbFigure("stt-speeds", (function () {
  var W = 380, H = 250, X0 = 46, X1 = 350, Y0 = 208, Y1 = 30, N = 2000, BW = 0.2, last = null, key = "";

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bar(c, x, y, w) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(Y0 - y) + '"/>';
  }
  // the speeds after h hits for each molecule; start 1: all with speed 1, start 2: every second one at rest
  function collide(h, start) {
    var s = 20240, V = [], i, j, k, n;
    function rnd() { s = s * 16807 % 2147483647; return s / 2147483647; }
    function way() {
      var z = 2 * rnd() - 1, a = 2 * Math.PI * rnd(), r = Math.sqrt(1 - z * z);
      return [r * Math.cos(a), r * Math.sin(a), z];
    }
    for (i = 0; i < N; i++) {
      n = way(); k = start === 1 ? 1 : i % 2 ? Math.SQRT2 : 0;
      V.push([k * n[0], k * n[1], k * n[2]]);
    }
    for (k = Math.round(h * N / 2); k > 0; k--) {
      i = Math.floor(rnd() * N); j = Math.floor(rnd() * (N - 1)); if (j >= i) j++;
      var a = V[i], b = V[j];
      var g = Math.sqrt((a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1]) + (a[2] - b[2]) * (a[2] - b[2])) / 2;
      n = way();
      V[i] = [(a[0] + b[0]) / 2 + g * n[0], (a[1] + b[1]) / 2 + g * n[1], (a[2] + b[2]) / 2 + g * n[2]];
      V[j] = [(a[0] + b[0]) / 2 - g * n[0], (a[1] + b[1]) / 2 - g * n[1], (a[2] + b[2]) / 2 - g * n[2]];
    }
    return V.map(function (p) { return Math.sqrt(p[0] * p[0] + p[1] * p[1] + p[2] * p[2]); });
  }
  function count(v) {
    var id = v.h + " " + v.w;
    if (id === key) return last;
    var n = [], sum = 0, k;
    for (k = 0; k < 14; k++) n.push(0);
    collide(v.h, v.w).forEach(function (x) { sum += x; n[Math.min(13, Math.floor(x / BW + 1e-9))]++; });
    key = id; last = { n: n, mean: sum / N };
    return last;
  }
  // the number that the law gives for the bar k
  function law(x) { var a = Math.sqrt(1.5) * x; return N * BW * Math.sqrt(1.5) * 4 / Math.sqrt(Math.PI) * a * a * Math.exp(-a * a); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = count(v), off = 0;
      c.n.forEach(function (x, k) { off += Math.abs(x - law(BW * (k + 0.5))) / 2; });
      return { top: Math.max.apply(null, c.n), mean: c.mean, miss: 100 * off / N,
        say: v.h === 0 ? "start" : v.h < 4 ? "way" : "law" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = count(v), k, pts = [];
      var max = m.top > 1000 ? 2000 : m.top > 500 ? 1000 : 500;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(x) { return X0 + (X1 - X0) * x / 2.8; }
      function sy(y) { return Y0 - (Y0 - Y1) * y / max; }
      [0, 0.5, 1, 1.5, 2, 2.5].forEach(function (x) {
        out.push(ln("grid", sx(x), Y0, sx(x), Y1), tx("num", sx(x), Y0 + 15, t.num(x, 1)));
      });
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("grid", X0, sy(y * max), X1, sy(y * max)), tx("num", X0 - 5, sy(y * max) + 3.5, t.num(y * max, 0), "end"));
      });
      c.n.forEach(function (n, i) { if (n) out.push(bar("soft", sx(BW * i), sy(n), sx(BW) - sx(0))); });
      for (k = 0; k <= 140; k++) pts.push((k ? "L" : "M") + f(sx(k / 50)) + " " + f(sy(law(k / 50))));
      out.push('<path class="line" d="' + pts.join("") + '"/>');
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      out.push(tx("lab", X0 - 20, 13, vi ? "số phân tử" : "molecules", "start"),
        tx("lab", X1 + 8, Y0 + 30, vi ? "tốc độ, theo đơn vị tốc độ căn quân phương" : "speed, in units of the rms speed", "end"));
      return out.join("");
    },
  };
})());
