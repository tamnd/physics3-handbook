/* F2, chapter 4, fig:dis-gaussian-bands. The probability between two limits of a normal distribution, computed from
   a formula, not simulated. The reader sets the limits a and b in units of sigma, from -4 to 4. The drawing is the
   standard normal density phi(z) = exp(-z^2/2)/sqrt(2 pi) of z = (x - mu)/sigma, with the area between the limits
   shaded and the two limits as vertical lines. The probability is P(a < z < b) = Phi(b) - Phi(a), with
   Phi(z) = (1 + erf(z/sqrt 2))/2, whatever the order of a and b. erf is summed from the series
   erf(x) = (2/sqrt pi) exp(-x^2) sum_k 2^k x^(2k+1)/(1 3 5 ... (2k+1)), whose terms are all positive, so there is no
   cancellation; for |x| <= 2.9 (|z| <= 4.1) it agrees with the exact values to about 1e-15 (the checks hold it to
   0.682689492137086 at +-1, 0.954499736103642 at +-2 and 0.997300203936740 at +-3). The readout also gives the
   probability outside and the expected number of 20 readings that fall outside, 20 (1 - P). The still picture is
   figs/F2/f2-04-gaussian-bands.py, which shades the bands of +-1, +-2 and +-3 sigma. */
phbFigure("gaussian-bands", (function () {
  var W = 360, H = 236, ZM = 4.3;
  var XL = 34, XR = 344, YB = 196, TB = 40, YMAX = 0.42;
  function f(x) { return Number(x).toFixed(2); }
  function X(z) { return XL + (z + ZM) / (2 * ZM) * (XR - XL); }
  function Y(p) { return YB - p / YMAX * (YB - TB); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // erf by its series of positive terms: no cancellation, about 1e-15 for |x| up to 3
  function erf(x) {
    var ax = Math.abs(x), x2 = ax * ax, term = ax, sum = ax, k;
    for (k = 1; k < 200 && term > 1e-17 * sum; k += 1) {
      term *= 2 * x2 / (2 * k + 1);
      sum += term;
    }
    var e = 2 / Math.sqrt(Math.PI) * Math.exp(-x2) * sum;
    return x < 0 ? -e : e;
  }
  function Phi(z) { return 0.5 * (1 + erf(z / Math.SQRT2)); }
  function phi(z) { return Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI); }
  function clamp(z) { return Math.max(-4, Math.min(4, z)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = clamp(v.a), b = clamp(v.b), lo = Math.min(a, b), hi = Math.max(a, b), P = Phi(hi) - Phi(lo);
      return { a: a, b: b, lo: lo, hi: hi, P: P, outside: 1 - P, out20: 20 * (1 - P), say: "area" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, z, pts = [];
      // the shaded area between the limits
      if (m.hi > m.lo) {
        var area = [f(X(m.lo)) + "," + f(Y(0))];
        for (k = 0; k <= 200; k += 1) {
          z = m.lo + k * (m.hi - m.lo) / 200;
          area.push(f(X(z)) + "," + f(Y(phi(z))));
        }
        area.push(f(X(m.hi)) + "," + f(Y(0)));
        out.push('<polygon class="fill-soft" points="' + area.join(" ") + '"/>');
      }
      // the density
      for (k = 0; k <= 344; k += 1) {
        z = -ZM + k * 2 * ZM / 344;
        pts.push(f(X(z)) + "," + f(Y(phi(z))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      // the axes
      out.push(ln("axis", XL - 4, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 8));
      for (k = -4; k <= 4; k += 1) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = 0; k <= 4; k += 1) {
        out.push(ln("tick", XL - 4, Y(k / 10), XL, Y(k / 10)));
        out.push(tx("num", XL - 6, Y(k / 10) + 3.5, t.num(k / 10, 1), "end"));
      }
      out.push(tx("num", XR + 4, YB + 30, it("z") + " = (" + it("x") + " − " + it("μ") + ")/" + it("σ"), "end"));
      // the limits a and b, with their names on the side away from each other
      var left = m.a <= m.b;
      out.push('<line class="path" x1="' + f(X(m.a)) + '" y1="' + f(Y(0)) + '" x2="' + f(X(m.a)) + '" y2="' +
        f(TB - 4) + '"/>');
      out.push('<line class="path" x1="' + f(X(m.b)) + '" y1="' + f(Y(0)) + '" x2="' + f(X(m.b)) + '" y2="' +
        f(TB - 4) + '"/>');
      out.push(tx("lab a", X(m.a) + (left ? -4 : 4), TB + 6, it("a"), left ? "end" : "start"));
      out.push(tx("lab a", X(m.b) + (left ? 4 : -4), TB + 6, it("b"), left ? "start" : "end"));
      out.push(tx("lab", 8, 16, vi ? "Mật độ xác suất của phân bố chuẩn, tính từ công thức" :
        "Probability density of the normal distribution, from a formula", "start"));
      out.push(tx("lab a", XR, 32, it("P") + " = " + t.num(m.P, 4), "end"));
      return out.join("");
    },
  };
})());
