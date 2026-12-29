/* F6 Chapter 5, fig:mcm-chain. A Metropolis chain on a normal target in two dimensions. The sliders set the
   correlation r of the target, whose coordinates have the means 0 and the standard deviations 1, and the width s of
   the Gaussian step. The chain starts at the origin and takes 1000 steps. Each step proposes y = x + s (z_1, z_2)
   and accepts it if ln u < ln p(y) - ln p(x); a refused step repeats the point. The numbers z_1, z_2 and u come from
   a fixed seed (20260501: mulberry32 and the Box-Muller method), so the same sliders give the same chain each time.
   (a) The chain on the ellipses of one and two standard deviations, the first 100 steps joined by a line. (b) The
   trace of x over the 1000 steps. The readout gives the acceptance rate, the standard deviation of x along the chain
   (the target has 1) and the mean squared jump in x. */
phbFigure("mcm-chain", (function () {
  var W = 400, H = 250, N = 1000, LINK = 100;
  var CX = 112, CY = 133, S = 92 / 3.5;            // panel (a): the centre and px per unit, -3.5..3.5
  var TX0 = 236, TX1 = 386, TY = 133, TS = 92 / 3.5; // panel (b): the trace
  var Z1 = [], Z2 = [], U = [];
  (function () {                                    // the fixed numbers of the chain
    var a = 20260501 >>> 0;
    function rnd() {                                // mulberry32
      a = (a + 0x6D2B79F5) >>> 0;
      var q = a;
      q = Math.imul(q ^ (q >>> 15), q | 1);
      q ^= q + Math.imul(q ^ (q >>> 7), q | 61);
      return ((q ^ (q >>> 14)) >>> 0) / 4294967296;
    }
    for (var i = 0; i < N; i++) {
      var u1 = 1 - rnd(), u2 = rnd(), rr = Math.sqrt(-2 * Math.log(u1));
      Z1.push(rr * Math.cos(2 * Math.PI * u2));
      Z2.push(rr * Math.sin(2 * Math.PI * u2));
      U.push(1 - rnd());
    }
  })();
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clip(x) { return Math.max(-3.5, Math.min(3.5, x)); }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = clamp(v.r, 0, 0.99), s = clamp(v.s, 0.05, 5);
      var k = 1 / (2 * (1 - r * r));
      function lp(x, y) { return -k * (x * x - 2 * r * x * y + y * y); }
      var x = 0, y = 0, l = 0, acc = 0, xs = [], ys = [], i;
      for (i = 0; i < N; i++) {
        var px = x + s * Z1[i], py = y + s * Z2[i], lq = lp(px, py);
        if (Math.log(U[i]) < lq - l) { x = px; y = py; l = lq; acc++; }
        xs.push(x); ys.push(y);
      }
      var m = 0, q = 0, jump = 0;
      for (i = 0; i < N; i++) m += xs[i];
      m /= N;
      for (i = 0; i < N; i++) q += (xs[i] - m) * (xs[i] - m);
      for (i = 1; i < N; i++) jump += (xs[i] - xs[i - 1]) * (xs[i] - xs[i - 1]);
      var rate = 100 * acc / N;
      return {
        r: r, s: s, xs: xs, ys: ys, acc: rate, mean: m, sd: Math.sqrt(q / (N - 1)), jump: jump / (N - 1),
        say: rate > 70 ? "timid" : rate < 10 ? "bold" : "fair",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, x0 = CX - 3.5 * S, x1 = CX + 3.5 * S, y0 = CY + 3.5 * S, y1 = CY - 3.5 * S, c = Math.sqrt(1 - m.r * m.r);
      out.push(tx("lab", 8, 14, "(a) " + (vi ? "chuỗi trên phân bố đích" : "the chain on the target"), "start"));
      out.push(tx("lab", TX0 - 18, 14, "(b) " + (vi ? "vết của " : "the trace of ") + it("x"), "start"));
      out.push(ln("axis", x0, y0, x1, y0), ln("axis", x0, y0, x0, y1));
      [-3, 0, 3].forEach(function (k) {
        out.push(ln("tick", CX + k * S, y0, CX + k * S, y0 + 4), tx("num", CX + k * S, y0 + 14, t.num(k, 0)));
        out.push(ln("tick", x0 - 4, CY - k * S, x0, CY - k * S), tx("num", x0 - 6, CY - k * S + 3, t.num(k, 0), "end"));
      });
      out.push(tx("lab", x1 + 4, y0 + 4, it("x"), "start"), tx("lab", x0 + 6, y1 + 4, it("y"), "start"));
      [1, 2].forEach(function (k) {                // the ellipses (k cos a, k (r cos a + c sin a))
        var p = [];
        for (i = 0; i <= 120; i++) {
          var a = 2 * Math.PI * i / 120;
          p.push((i ? "L" : "M") + f(CX + S * clip(k * Math.cos(a))) + "," +
            f(CY - S * clip(k * (m.r * Math.cos(a) + c * Math.sin(a)))));
        }
        out.push('<path class="ref" d="' + p.join("") + '"/>');
      });
      for (i = 0; i < N; i++) {                   // points outside the axes are left out
        if (Math.abs(m.xs[i]) > 3.5 || Math.abs(m.ys[i]) > 3.5) continue;
        out.push('<circle class="dot" cx="' + f(CX + S * m.xs[i]) + '" cy="' + f(CY - S * m.ys[i]) + '" r="1.1"/>');
      }
      var p = ["M" + f(CX) + "," + f(CY)];
      for (i = 0; i < LINK; i++) p.push("L" + f(CX + S * clip(m.xs[i])) + "," + f(CY - S * clip(m.ys[i])));
      out.push('<path class="path" style="stroke-width:1" d="' + p.join("") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(CX) + '" cy="' + f(CY) + '" r="2.6"/>');
      // (b) the trace
      out.push(ln("axis", TX0, y0, TX1, y0), ln("axis", TX0, y0, TX0, y1), ln("grid", TX0, TY, TX1, TY));
      [-3, 0, 3].forEach(function (k) {
        out.push(ln("tick", TX0 - 4, TY - k * TS, TX0, TY - k * TS), tx("num", TX0 - 6, TY - k * TS + 3, t.num(k, 0), "end"));
      });
      [0, 500, 1000].forEach(function (k) {
        var X = TX0 + (TX1 - TX0) * k / N;
        out.push(ln("tick", X, y0, X, y0 + 4), tx("num", X, y0 + 14, t.num(k, 0)));
      });
      out.push(tx("num", (TX0 + 3 * TX1) / 4, y0 + 14, vi ? "bước" : "step"), tx("lab", TX0 + 6, y1 + 4, it("x"), "start"));
      p = [];
      for (i = 0; i < N; i++) p.push((i ? "L" : "M") + f(TX0 + (TX1 - TX0) * (i + 1) / N) + "," + f(TY - TS * clip(m.xs[i])));
      out.push('<path class="line" style="stroke-width:0.7" d="' + p.join("") + '"/>');
      return out.join("");
    },
  };
})());
