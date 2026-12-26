/* R1, chapter 1, fig:gal-mm-swing. The readings of Michelson and Morley of July 1887 against the mark of the turn,
   with the straight creep of each set taken away, as figs/R1/r1-01-mm-swing.py: the mean of the three noon sets
   (filled dots) and of the three evening sets (open circles), in fringes. The numbers below are the residuals that
   program finds from data/E3/michelson-morley-1887 (the least squares fit a + b k + p cos 2 phi + q sin 2 phi, less
   a + b k), to 4 decimals. The reader sets the speed v through the ether; the curve is the swing of eq:gal-swing,
   A cos 2 phi with A = L (v/c)^2 / lambda, L = 11 m and lambda = 550 nm. The band holds the swings below 0.02 fringe
   that the readings allow. The start value 29.8 km/s is the dashed curve of the still picture, A = 0.198. */
phbFigure("gal-swing", (function () {
  var W = 400, H = 240, X0 = 52, DX = 20, Y0 = 112, SY = 300, L = 11, LAM = 550e-9, C = 299792.458;
  var NOON = [0.0218, 0.0051, 0.0118, -0.0109, -0.0309, -0.0095, 0.0018, 0.0124, -0.0229, -0.0229, -0.0149, 0.0018,
    0.0158, 0.0191, 0.0264, -0.0023, -0.0009];
  var EVE = [-0.0106, -0.0052, -0.0005, 0.0209, 0.0122, 0.0116, 0.0090, -0.0090, -0.0222, -0.0115, -0.0268, -0.0268,
    -0.0167, 0.0127, 0.0147, 0.0181, 0.0281];
  function f(x) { return Number(x).toFixed(2); }
  function px(k) { return X0 + DX * k; }
  function py(s) { return Y0 - SY * s; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function dot(c, x, y) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="2.6"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.v / C, A = L * b * b / LAM;
      return { A: A, r: A / 0.02, say: v.v === 0 ? "none" : (A <= 0.02 ? "hidden" : "seen") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the band of the swings that the readings allow, the zero line and the axes
      out.push('<rect class="fill-soft" x="' + f(px(0)) + '" y="' + f(py(0.02)) + '" width="' + f(16 * DX) +
        '" height="' + f(2 * 0.02 * SY) + '"/>');
      out.push(ln("grid", px(0), Y0, px(16), Y0));
      out.push(ln("axis", px(0), py(0.3), px(0), py(-0.3)), ln("axis", px(0), py(-0.3), px(16), py(-0.3)));
      [-0.2, -0.1, 0, 0.1, 0.2].forEach(function (s) {
        out.push(ln("tick", px(0) - 4, py(s), px(0), py(s)), tx("num", px(0) - 7, py(s) + 3.5, t.num(s, s === 0 ? 0 : 1), "end"));
      });
      for (k = 0; k <= 16; k += 2) {
        out.push(ln("tick", px(k), py(-0.3), px(k), py(-0.3) + 4),
          tx("num", px(k), py(-0.3) + 15, t.num(k === 0 ? 16 : k, 0)));
      }
      out.push(tx("num", px(16), H - 4, vi ? "dấu" : "mark", "end"));
      out.push(tx("num", 8, 12, vi ? "độ dịch (vân)" : "shift (fringe)", "start"));
      // the swing for the speed v
      var pts = [];
      for (k = 0; k <= 160; k++) pts.push(f(px(k / 10)) + "," + f(py(m.A * Math.cos(2 * Math.PI * k / 80))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the readings: noon filled, evening open
      for (k = 0; k <= 16; k++) out.push(dot("dot", px(k), py(NOON[k])), dot("body", px(k), py(EVE[k])));
      // the key, top left, and the speed and amplitude, top right, where cos 2 phi is negative
      out.push(dot("dot", px(2.3), 30), tx("num", px(2.3) + 7, 33.5, vi ? "trưa" : "noon", "start"));
      out.push(dot("body", px(2.3), 45), tx("num", px(2.3) + 7, 48.5, vi ? "chiều" : "evening", "start"));
      out.push(tx("lab a", px(12), 33, it("v") + " = " + t.num(v.v, 1) + " km/s"));
      out.push(tx("lab a", px(12), 49, it("A") + " = " + t.num(m.A, 3)));
      return out.join("");
    },
  };
})());
