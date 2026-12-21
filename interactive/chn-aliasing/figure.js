/* M2, chapter 5, fig:chn-aliasing. The wave y = cos(kx - omega t) on a chain of blocks at x = ja, j = 0 to 8. Its
   smallest twin has k'a = 2 pi - ka when ka is above pi: at each block cos(kja - omega t) = cos(2 pi j - k'ja - omega t)
   = cos(k'ja + omega t), so the twin takes the same values at the blocks and runs the other way. The live wave is
   drawn in the accent, the twin grey and dashed, and the blocks are the dots on both. At ka = 3 pi/2 and the time 0
   the picture is the still picture, figs/M2/m2-05-aliasing.py. The names of the two waves sit in the right margin at
   the height where each curve ends, at least 13 px apart. */
phbFigure("chn-aliasing", (function () {
  var W = 340, H = 140, X0 = 22, XS = 31, YC = 64, AMP = 42, J = 8;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + XS * x; }
  function Y(y) { return YC - AMP * y; }
  function wave(c, k, sgn, ph) {
    var pts = [];
    for (var i = 0; i <= 480; i++) {
      var x = J * i / 480;
      pts.push(f(X(x)) + "," + f(Y(Math.cos(k * x + sgn * ph))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kf = v.k > 1 ? 2 - v.k : v.k;
      return { lam: 2 / v.k, kf: kf, lamf: 2 / kf, say: v.k > 1 ? "above" : "below" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k = v.k * Math.PI, kf = m.kf * Math.PI, ph = v.ph * Math.PI / 180, j, twin = v.k > 1;
      out.push(ln("grid", X(-0.3), YC, X(J + 0.3), YC));
      for (j = 0; j <= J; j++) out.push(ln("grid", X(j), Y(1.08), X(j), Y(-1.08)));
      if (twin) out.push(wave("alt", kf, 1, ph));
      out.push(wave("path", k, -1, ph));
      for (j = 0; j <= J; j++) {
        out.push('<circle class="dot" cx="' + f(X(j)) + '" cy="' + f(Y(Math.cos(k * j - ph))) + '" r="3"/>');
        out.push(tx("num", X(j), Y(-1) + 18, String(j)));
      }
      out.push(tx("lab", X(J) + 14, Y(-1) + 18, '<tspan class="it">x</tspan>/<tspan class="it">a</tspan>', "start"));
      // the names at the right end of their curves, pushed apart to 13 px and kept inside the picture
      var names = [{ y: Y(Math.cos(k * J - ph)), s: m.lam, c: "lab a" }];
      if (twin) names.push({ y: Y(Math.cos(kf * J + ph)), s: m.lamf, c: "lab" });
      names.sort(function (p, q) { return p.y - q.y; });
      if (names.length === 2 && names[1].y - names[0].y < 13) {
        var mid = (names[0].y + names[1].y) / 2;
        names[0].y = mid - 6.5; names[1].y = mid + 6.5;
      }
      var lo = 14, hi = Y(-1) + 2;
      if (names[0].y < lo) { var d = lo - names[0].y; names.forEach(function (p) { p.y += d; }); }
      if (names[names.length - 1].y > hi) {
        var e = names[names.length - 1].y - hi; names.forEach(function (p) { p.y -= e; });
      }
      names.forEach(function (p) {
        out.push(tx(p.c, X(J) + 10, p.y + 4, '<tspan class="it">λ</tspan> = ' + t.num(p.s, 2) +
          '<tspan class="it">a</tspan>', "start"));
      });
      return out.join("");
    },
  };
})());
