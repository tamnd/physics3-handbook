/* F2, chapter 2, fig:ins-triangle. The difference of two readings that each round with the half-width a = 0.5 mm.
   A seeded generator (mulberry32, seed 20250602) gives 10 000 pairs of errors e1, e2, each spread evenly over
   [-a, a], the same pairs on every page. The reader sets how many pairs have come in. (a) The two errors of the last
   pair on a line from -a to +a. (b) The histogram of the differences e2 - e1, as a density in bins of 0.1 mm, and the
   triangle of half-width 2a = 1 mm that it approaches; its standard deviation approaches 2a/sqrt(6) = 0.408 mm. The
   still picture is figs/F2/f2-02-triangular-sum.py. */
phbFigure("reading-difference", (function () {
  var W = 360, H = 260, A = 0.5, N = 10000, BIN = 0.1, NB = 20;
  var XL = 40, XR = 340, Y0 = 228, YT = 92, DMAX = 1.25;     // panel (b): density 0 to 1.25 per mm
  var LA = 52;                                               // panel (a): the line of the two errors
  function f(x) { return Number(x).toFixed(2); }
  function X(d) { return (XL + XR) / 2 + d / (2 * A) * (XR - XL) / 2; }
  function Y(p) { return Y0 - p / DMAX * (Y0 - YT); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the pairs, and the running sums of the differences and of their squares
  var e1 = [], e2 = [], s1 = [0], s2 = [0];
  (function () {
    var s = 20250602 >>> 0;
    function rnd() {
      s = (s + 0x6D2B79F5) >>> 0;
      var q = Math.imul(s ^ (s >>> 15), 1 | s);
      q = (q + Math.imul(q ^ (q >>> 7), 61 | q)) ^ q;
      return ((q ^ (q >>> 14)) >>> 0) / 4294967296;
    }
    for (var i = 0; i < N; i += 1) {
      e1.push(A * (2 * rnd() - 1));
      e2.push(A * (2 * rnd() - 1));
      var d = e2[i] - e1[i];
      s1.push(s1[i] + d);
      s2.push(s2[i] + d * d);
    }
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(1, Math.min(N, Math.round(v.n)));
      var mean = s1[n] / n, sd = Math.sqrt(Math.max(0, s2[n] / n - mean * mean));
      return { n: n, sd: sd, tri: 2 * A / Math.sqrt(6), ratio: sd / (2 * A / Math.sqrt(6)), say: "build" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k, n = m.n;
      // panel (a): the last pair
      var a1 = e1[n - 1], a2 = e2[n - 1];
      out.push(tx("lab", 8, 18, "(a) " + (vi ? "sai số của cặp cuối" : "the errors of the last pair"), "start"));
      out.push(ln("axis", X(-A), LA, X(A), LA));
      out.push(ln("tick", X(-A), LA - 4, X(-A), LA + 4), ln("tick", X(A), LA - 4, X(A), LA + 4));
      out.push(tx("num", X(-A), LA + 15, "−" + it("a")), tx("num", X(A), LA + 15, "+" + it("a")));
      out.push('<circle class="dot" cx="' + f(X(a1)) + '" cy="' + LA + '" r="3.2"/>');
      out.push('<circle class="dot-a" cx="' + f(X(a2)) + '" cy="' + LA + '" r="3.2"/>');
      out.push(tx("lab", X(a1), LA - 7, it("e") + sub("1")), tx("lab a", X(a2), LA - 7, it("e") + sub("2")));
      // panel (b): the histogram of the first n differences, as a density
      var c = [];
      for (k = 0; k < NB; k += 1) c.push(0);
      for (i = 0; i < n; i += 1) {
        k = Math.floor((e2[i] - e1[i] + 2 * A) / BIN);
        c[Math.max(0, Math.min(NB - 1, k))] += 1;
      }
      for (k = 0; k < NB; k += 1) {
        var p = c[k] / (n * BIN), lo = -2 * A + k * BIN;
        if (p > 0) {
          var top = Y(Math.min(p, DMAX));
          out.push('<rect class="soft" x="' + f(X(lo)) + '" y="' + f(top) + '" width="' + f(X(lo + BIN) - X(lo)) +
            '" height="' + f(Y0 - top) + '"/>');
        }
      }
      out.push('<polyline class="line" points="' + f(X(-2 * A)) + "," + f(Y(0)) + " " + f(X(0)) + "," +
        f(Y(1 / (2 * A))) + " " + f(X(2 * A)) + "," + f(Y(0)) + '"/>');
      out.push(ln("axis", XL - 6, Y0, XR + 6, Y0));
      for (k = -2; k <= 2; k += 1) {
        out.push(ln("tick", X(k * A), Y0, X(k * A), Y0 + 4));
        out.push(tx("num", X(k * A), Y0 + 15, t.num(k * A, 1)));
      }
      out.push(ln("ref", X(-m.sd), YT - 4, X(-m.sd), Y0), ln("ref", X(m.sd), YT - 4, X(m.sd), Y0));
      out.push(tx("lab", 8, YT - 14, "(b) " + it("e") + sub("2") + " − " + it("e") + sub("1") + " (mm)", "start"));
      out.push(tx("num", W - 8, YT - 14, (vi ? "độ lệch chuẩn " : "std. dev. ") + t.num(m.sd, 3) + " mm", "end"));
      out.push(tx("num", W - 8, YT - 2, it("n") + " = " + n, "end"));
      return out.join("");
    },
  };
})());
