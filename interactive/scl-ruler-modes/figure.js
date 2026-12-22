/* F1, chapter 7, fig:scl-modes. The lowest mode of a string held at its two ends (half a sine) and of a beam held at
   one end (the first mode of a cantilever, beta L = 1.8751040687), each at its two extreme positions, solid and dashed,
   as figs/F1/f1-07-modes.py. The string stays as in the still. The beam is the ruler of ex:scl-ruler-half: the reader
   sets its free length L, drawn to scale from the clamp, and its thickness t, drawn as the width of its line. Its
   frequency is f = K (t/L^2) sqrt(E/rho) (eq:scl-beam), with K = 1.8751040687^2/(2 pi)/sqrt(12) = 0.162, E = 200 GPa
   and rho = 7900 kg/m^3, as BEAM_K and RULER_C of figs/F1/_f1_07.py. The model also gives the frequency of a ruler
   scaled in all its lengths from the ruler of 10 cm, which falls as 1/L. At the start values, 10 cm and 0.80 mm, the
   picture is the still picture. */
phbFigure("scl-ruler-modes", (function () {
  var W = 400, H = 150, U = 66, PXCM = 11.88;
  var BETA = 1.8751040687, SIG = (Math.cosh(BETA) + Math.cos(BETA)) / (Math.sinh(BETA) + Math.sin(BETA));
  var K = BETA * BETA / (2 * Math.PI) / Math.sqrt(12), E = 200e9, RHO = 7900;
  var S0 = 0.35 * U - 0.1, S1 = 2.35 * U - 0.1, B0 = 3.25 * U, AMP = 0.35 * U;

  function f(x) { return Number(x).toFixed(2); }
  function Y(yin) { return 148 - yin * U; }
  var YM = Y(1.2);
  function cantilever(x) {
    var b = BETA * x;
    return (Math.cosh(b) - Math.cos(b) - SIG * (Math.sinh(b) - Math.sin(b))) / 2;
  }
  function pl(c, pts, style) {
    return '<polyline class="' + c + '" style="fill:none;' + style + '" points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, style) {
    return '<polygon class="' + c + '"' + (style ? ' style="' + style + '"' : "") + ' points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  function darrow(x0, x1, y) {
    return ln("line", x0, y, x1, y, "stroke-width:.6") +
      poly("fill-ink", [[x0, y], [x0 + 6, y - 2.5], [x0 + 6, y + 2.5]]) +
      poly("fill-ink", [[x1, y], [x1 - 6, y - 2.5], [x1 - 6, y + 2.5]]);
  }

  // the frequency of the first mode of a ruler of thickness t (m) and free length L (m), eq:scl-beam
  function freq(t, L) { return K * t * Math.sqrt(E / RHO) / (L * L); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = Math.round(v.L * 10) / 10, t = Math.round(v.t * 100) / 100;
      var fr = freq(t / 1000, L / 100);
      return { f: fr, r: 100 / (L * L), fi: freq(t / 1000 * L / 10, L / 100),
        say: L < 10 - 1e-9 ? "shorter" : L > 10 + 1e-9 ? "longer" : "ten" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", L = Math.round(v.L * 10) / 10, th = Math.round(v.t * 100) / 100;
      var B1 = B0 + PXCM * L, n = 60, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [[1, ""], [-1, "stroke-dasharray:4 3;"]].forEach(function (s) {
        var ps = [], pb = [];
        for (var k = 0; k <= n; k++) {
          ps.push([S0 + (S1 - S0) * k / n, YM - s[0] * AMP * Math.sin(Math.PI * k / n)]);
          pb.push([B0 + (B1 - B0) * k / n, YM - s[0] * AMP * cantilever(k / n)]);
        }
        out.push(pl("path", ps, s[1] + "stroke-width:1.6"));
        out.push(pl("path", pb, s[1] + "stroke-width:" + f(2.1 * th / 0.8)));
      });
      [S0, S1].forEach(function (x) {
        out.push(poly("ground", [[x - 4, YM + 8], [x, YM], [x + 4, YM + 8]], "stroke-width:.7"));
      });
      out.push(poly("ground", [[B0 - 20, YM + 20], [B0, YM + 20], [B0, YM - 20], [B0 - 20, YM - 20]], "stroke-width:.7"));
      out.push(tx("lab", (S0 + S1) / 2, YM - AMP - 6, vi ? "dây" : "string"));
      out.push(tx("lab", (B0 + B1) / 2, YM - AMP - 6, vi ? "thanh" : "beam"));
      [[S0, S1], [B0, B1]].forEach(function (b) {
        var y = Y(1.2 - 0.35 - 0.2);
        out.push(darrow(b[0], b[1], y));
        out.push(tx("lab", (b[0] + b[1]) / 2, y + 15, it("L")));
      });
      return out.join("");
    },
  };
})());
