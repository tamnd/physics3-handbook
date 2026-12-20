/* M1, chapter 1, fig:offset-drift. A phone lies at rest, so its true acceleration, velocity and position are zero. Its
   sensor records a = da + sigma n_k at 100 samples a second for 10 s, with a constant offset da and a noise of
   standard deviation sigma (n_k is a fixed sequence of normal random numbers, so the figure is the same each time).
   The trapezoid rule integrates the record twice from rest, as in section 1.6, and the figure draws the position
   error dx(t). With no noise dx = da t^2 / 2 (eq:drift), the curves of figs/M1/m1-01-offset-drift.py, which the
   figure draws grey for da = 0.01, 0.05 and 0.10 m/s^2. The noise partly cancels in the sums and adds little. */
phbFigure("offset-drift", (function () {
  var RATE = 100, TEND = 10, N = RATE * TEND, DT = 1 / RATE, REFS = [0.01, 0.05, 0.1];
  var W = 320, H = 210, L = 40, R = 296, B = 176, TOP = 14, TM = 10.5, YLO = -1, YHI = 5.6;

  // a fixed sequence of normal random numbers: mulberry32 with the seed 2026, and the Box-Muller transform
  var NOISE = (function () {
    var s = 2026, out = [];
    function u() {
      s = (s + 0x6d2b79f5) | 0;
      var r = Math.imul(s ^ (s >>> 15), 1 | s);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    }
    while (out.length <= N) {
      var r = Math.sqrt(-2 * Math.log(1 - u())), th = 2 * Math.PI * u();
      out.push(r * Math.cos(th), r * Math.sin(th));
    }
    return out.slice(0, N + 1);
  })();

  // the position error at each sample: the record integrated twice by the trapezoid rule from rest
  function errors(da, sigma) {
    var x = [0], v = 0, prev = da + sigma * NOISE[0];
    for (var k = 1; k <= N; k++) {
      var a = da + sigma * NOISE[k], v1 = v + (prev + a) / 2 * DT;
      x.push(x[k - 1] + (v + v1) / 2 * DT);
      v = v1;
      prev = a;
    }
    return x;
  }

  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return L + t / TM * (R - L); }
  function Y(y) { return B - (Math.max(YLO, Math.min(YHI, y)) - YLO) / (YHI - YLO) * (B - TOP); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, xs, every) {
    var pts = [];
    for (var k = 0; k <= N; k += every) pts.push(f(X(k * DT)) + "," + f(Y(xs[k])));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  function frame(t) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    [2, 4, 6, 8, 10].forEach(function (s) {
      out.push(ln("grid", X(s), B, X(s), TOP), tx("num", X(s), Y(0) + 13, String(s), "middle"));
    });
    [-1, 1, 2, 3, 4, 5].forEach(function (y) {
      out.push(ln("grid", L, Y(y), R, Y(y)), tx("num", L - 5, Y(y) + 3.5, String(y).replace("-", "−"), "end"));
    });
    out.push(ln("axis", L, Y(0), R + 4, Y(0)), ln("axis", L, B, L, TOP - 4));
    out.push(tx("num", W - 2, Y(0) + 13, '<tspan class="it">t</tspan> (s)', "end"));
    out.push(tx("num", L + 6, TOP + 4, '<tspan class="it">δx</tspan> (m)'));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var xs = errors(v.da, v.sigma), drift = v.da * TEND * TEND / 2;
      return { da: v.da, sigma: v.sigma, dx: xs[N], drift: drift, noise: xs[N] - drift,
        say: v.da === 0 && v.sigma === 0 ? "none" : v.sigma === 0 ? "drift" : "noise" };
    },
    draw: function (v, m, t) {
      var out = [frame(t)];
      REFS.forEach(function (d) {
        out.push(poly("alt", errors(d, 0), 50));
        out.push(tx("num", X(TEND) + 7, Y(d * TEND * TEND / 2) + 3.5, t.num(d, 2)));   // clear of the live dot, r = 3, at X(TEND)
      });
      out.push(poly("path", errors(m.da, m.sigma), 5));
      out.push('<circle class="dot-a" cx="' + f(X(TEND)) + '" cy="' + f(Y(m.dx)) + '" r="3"/>');
      return out.join("");
    },
  };
})());
