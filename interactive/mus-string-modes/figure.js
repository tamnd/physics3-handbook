/* B1, chapter 9, fig:mus-pluck. A string of length L between the nut (left) and the bridge (right), plucked to a
   height h at the point beta L from the nut and let go at t = 0. By eq:mus-pluck its modes have the amplitudes
   b_n = 2 h sin(n pi beta)/(n^2 pi^2 beta (1 - beta)), and the string at the time t is
   y(x, t) = sum b_n sin(n pi x/L) cos(2 pi n t/T_1), drawn here with the first 60 modes, the sideways shift
   enlarged. The bars give the levels 20 log10 |b_n/b_1| of the first twelve harmonics, from -50 dB up; a harmonic
   with a node at the pluck point, sin(n pi beta) = 0, has no bar. The still picture is beta = 1/2 and 9/10. */
phbFigure("mus-string-modes", (function () {
  var W = 480, H = 310, X0 = 70, X1 = 410, YS = 80, HS = 46, NM = 60;
  var BX0 = 62, BX1 = 440, BY0 = 275, BY1 = 160, FLOOR = -50;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function amp(n, beta) {
    var s = Math.sin(n * Math.PI * beta);
    if (Math.abs(s) < 1e-9) s = 0;
    return 2 * s / (n * n * Math.PI * Math.PI * beta * (1 - beta));
  }
  function BXn(n) { return BX0 + (BX1 - BX0) * (n - 0.3) / 12.4; }
  function BY(db) { return BY0 + (BY1 - BY0) * (db - FLOOR) / (0 - FLOOR); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b1 = amp(1, v.beta), miss = [], n;
      for (n = 2; n <= 12; n++) if (amp(n, v.beta) === 0) miss.push(n);
      return {
        r2: Math.abs(amp(2, v.beta)) / b1, r3: Math.abs(amp(3, v.beta)) / b1, miss: miss.join(", "),
        say: miss.length ? "some" : "none"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], k, n, b = [];
      for (n = 1; n <= NM; n++) b.push(amp(n, v.beta));
      // the string at the time t
      var pts = [];
      for (k = 0; k <= 200; k++) {
        var s = k / 200, y = 0;
        for (n = 1; n <= NM; n++) y += b[n - 1] * Math.sin(n * Math.PI * s) * Math.cos(2 * Math.PI * n * v.t);
        pts.push(f(X0 + (X1 - X0) * s) + "," + f(YS - HS * y));
      }
      out.push(ln("ref", X0, YS, X1, YS));
      var xp = X0 + (X1 - X0) * v.beta;
      out.push(ln("ref", xp, YS - HS - 6, xp, YS + 8));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(rect("body", X0 - 3, YS - 12, 6, 24), rect("body", X1 - 3, YS - 12, 6, 24));
      out.push(tx("lab", X0 - 9, YS + 4, vi ? "lược đàn" : "nut", "end"), tx("lab", X1 + 9, YS + 4, vi ? "ngựa đàn" : "bridge", "start"));
      out.push(tx("lab", xp, YS - HS - 10, it("β") + "L"));
      // the levels of the harmonics
      for (k = 0; k >= -50; k -= 25) {
        out.push(ln("grid", BX0, BY(k), BX1, BY(k)));
        out.push(tx("num", BX0 - 5, BY(k) + 4, k ? t.num(k, 0) : "0", "end"));
      }
      out.push(ln("axis", BX0, BY0, BX1, BY0), ln("axis", BX0, BY0, BX0, BY1 - 8));
      out.push(tx("num", BX0 + 4, BY1 - 12, vi ? "mức (dB)" : "level (dB)", "start"));
      for (n = 1; n <= 12; n++) {
        var x = BXn(n), r = Math.abs(b[n - 1]) / b[0];
        if (r > 0) {
          var db = Math.max(FLOOR, 20 * Math.log10(r));
          out.push(rect("fill-a", x - 9, BY(db), 18, BY0 - BY(db)));
        }
        out.push(tx("num", x, BY0 + 15, String(n)));
      }
      out.push(tx("num", BX1, BY0 + 28, it("n"), "end"));
      return out.join("");
    },
  };
})());
