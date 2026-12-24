/* T1, chapter 2, fig:gas-wall-force. The force on a small part of a wall against time, in units of its mean. The hits come
   at random times, 6 in each unit of time in the thin gas; each lasts 0.08 and gives a momentum with the mean 1. The
   density n adds n such records: the first is that of panel (a) of the still program figs/T1/t1-02-wall-force.py
   (random.Random(11)), and the others are made by lot with the same law. At n = 100 the picture is like its panel (b). The thick
   line is the reading of a gauge that takes the mean of the force over the time w before each moment. */
phbFigure("gas-wall-hits", (function () {
  var TMAX = 10, D = 0.08, RATE = 6, N = 1000, W = 380, H = 232, GX0 = 40, GX1 = 362, YB = 192, YT = 26, last = null, key = 0;
  var HITS = [
    [0.0204, 1.022], [0.4503, 0.893], [0.5685, 1.062], [0.6025, 0.956], [0.7682, 1.416], [0.7846, 0.678],
    [0.8005, 1.453], [0.9975, 0.233], [1.6689, 2.064], [1.8458, 1.103], [1.8743, 0.139], [1.9996, 0.280],
    [2.0347, 0.594], [2.0398, 0.891], [2.1366, 1.534], [2.2587, 1.141], [2.3741, 1.176], [2.4760, 0.644],
    [3.4853, 2.634], [3.7910, 1.252], [3.8541, 0.576], [3.9109, 0.304], [4.1532, 0.807], [4.4657, 0.789],
    [4.9942, 1.547], [4.9943, 0.547], [5.3961, 0.899], [6.0511, 0.803], [6.0638, 1.124], [6.3150, 0.633],
    [6.3302, 0.718], [6.8846, 1.344], [6.9055, 0.600], [6.9233, 0.280], [7.1890, 0.499], [7.3256, 0.869],
    [7.3609, 1.295], [7.3842, 1.146], [7.4049, 0.834], [7.4448, 0.633], [8.0345, 1.439], [8.0949, 1.659],
    [8.1343, 0.799], [8.4554, 1.143], [8.4731, 2.404], [8.5130, 0.617], [8.7600, 0.713], [8.8185, 0.312],
    [8.8343, 1.055], [8.8807, 1.082], [8.9581, 0.877], [9.4910, 0.917], [9.6335, 1.601], [9.6671, 0.462]];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(a) { return GX0 + (GX1 - GX0) * a / TMAX; }
  function Y(y) { return YB - (YB - YT) * y / 10; }
  // the force at N + 1 moments for the density n, in units of its mean
  function record(n) {
    if (n === key) return last;
    var s = 20260, F = [], k, j;
    function rnd() { s = s * 16807 % 2147483647; return s / 2147483647; }
    for (k = 0; k <= N; k++) F.push(0);
    function hit(a, i) {
      for (var q = Math.max(0, Math.ceil(a * N / TMAX - 1e-9)); q <= N && q * TMAX / N < a + D - 1e-9; q++) F[q] += i / (n * RATE * D);
    }
    HITS.forEach(function (h) { hit(h[0], h[1]); });
    for (j = 1; j < n; j++) {
      for (k = -D - Math.log(1 - rnd()) / RATE; k < TMAX; k -= Math.log(1 - rnd()) / RATE) {
        hit(k, Math.sqrt(-2 * Math.log(1 - rnd())) / Math.sqrt(Math.PI / 2));
      }
    }
    key = n; last = F;
    return F;
  }
  // the mean of the force over the time w before each moment from w on
  function gauge(F, w) {
    var q = Math.round(w * N / TMAX), out = [], sum = 0, k;
    for (k = 0; k <= N; k++) {
      sum += F[k];
      if (k > q) sum -= F[k - q - 1];
      if (k >= q) out.push(sum / (q + 1));
    }
    return out;
  }
  // the standard deviation of a list, in per cent of its mean
  function swing(a) {
    var s = 0, q = 0;
    a.forEach(function (x) { s += x; });
    s /= a.length;
    a.forEach(function (x) { q += (x - s) * (x - s); });
    return 100 * Math.sqrt(q / a.length) / s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = record(v.n), sd = swing(F), none = 0;
      F.forEach(function (x) { if (x === 0) none++; });
      return { sd: sd, gsd: v.w > 0 ? swing(gauge(F, v.w)) : sd, none: 100 * none / F.length, w: v.w,
        say: v.w > 0 ? "gauge" : v.n === 1 ? "thin" : v.n < 20 ? "some" : "dense" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, F = record(v.n);
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 10; k += 2) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, vi ? "lực / lực trung bình" : "force / mean force", "start"));
      out.push(tx("lab", GX1, YB + 29, it("t"), "end"));
      function line(c, a, q) {
        return '<polyline class="' + c + '" points="' + a.map(function (y, i) {
          return f(X((i + q) * TMAX / N)) + "," + f(Y(y));
        }).join(" ") + '"/>';
      }
      out.push(line(v.w > 0 ? "muted" : "path", F, 0));
      if (v.w > 0) out.push(line("path", gauge(F, v.w), Math.round(v.w * N / TMAX)));
      out.push(ln("alt", GX0, Y(1), GX1, Y(1)));
      return out.join("");
    },
  };
})());
