/* F2, chapter 2, fig:ins-shapes. Four densities with the same half-width a, drawn in units of a: rectangular
   (u = a/sqrt(3)), triangular (u = a/sqrt(6)), U-shaped (u = a/sqrt(2)) and normal with 99.7 percent inside +-a
   (u = a/3). The reader picks one with the slider; it is drawn in colour with its band of +-u shaded, and the other
   three stay as thin grey lines. The fraction of the probability inside +-u: rectangle 1/sqrt(3) = 57.7 percent,
   triangle 1 - (1 - 1/sqrt(6))^2 = 65.0 percent, U shape (2/pi) asin(1/sqrt(2)) = 50.0 percent, normal 68.3
   percent. The U-shaped density is cut at the top of the frame. The still picture is figs/F2/f2-02-shapes.py. */
phbFigure("uncertainty-shapes", (function () {
  var W = 360, H = 220, XL = 30, XR = 330, Y0 = 186, YT = 40, PMAX = 1.3, XM = 1.25;
  var KEYS = ["rect", "tri", "u", "normal"];
  var NAME = { en: ["rectangular", "triangular", "U-shaped", "normal"],
               vi: ["chữ nhật", "tam giác", "hình chữ U", "chuẩn"] };
  var DIV = ["√3", "√6", "√2", "3"];
  var U = [1 / Math.sqrt(3), 1 / Math.sqrt(6), 1 / Math.sqrt(2), 1 / 3];
  // the normal distribution function, from the error function of Abramowitz and Stegun 7.1.26 (error < 1.5e-7)
  function erf(x) {
    var s = x < 0 ? -1 : 1, z = Math.abs(x), q = 1 / (1 + 0.3275911 * z);
    var y = 1 - ((((1.061405429 * q - 1.453152027) * q + 1.421413741) * q - 0.284496736) * q + 0.254829592) * q *
      Math.exp(-z * z);
    return s * y;
  }
  var P = [1 / Math.sqrt(3), 1 - Math.pow(1 - 1 / Math.sqrt(6), 2), 2 / Math.PI * Math.asin(1 / Math.sqrt(2)),
    erf(1 / Math.SQRT2)];
  function dens(k, x) {
    var z = Math.abs(x);
    if (k === 0) return z <= 1 ? 0.5 : 0;
    if (k === 1) return z <= 1 ? 1 - z : 0;
    if (k === 2) return z < 1 ? 1 / (Math.PI * Math.sqrt(1 - z * z)) : 0;
    return 3 / Math.sqrt(2 * Math.PI) * Math.exp(-4.5 * x * x);
  }
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return (XL + XR) / 2 + x / XM * (XR - XL) / 2; }
  function Y(p) { return Y0 - Math.min(p, PMAX) / PMAX * (Y0 - YT); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function curve(k, lo, hi) {
    var pts = [], n = 240;
    for (var i = 0; i <= n; i += 1) {
      var x = lo + (hi - lo) * i / n;
      if (k === 2) x = Math.max(-0.9995, Math.min(0.9995, x));
      pts.push(f(X(x)) + "," + f(Y(dens(k, x))));
    }
    return pts;
  }
  function outline(k) {
    if (k === 0) return [X(-XM), Y(0), X(-1), Y(0), X(-1), Y(0.5), X(1), Y(0.5), X(1), Y(0), X(XM), Y(0)].map(f)
      .reduce(function (a, s, i) { return a + (i % 2 ? "," : " ") + s; }, "").trim();
    if (k === 1) return [X(-XM), Y(0), X(-1), Y(0), X(0), Y(1), X(1), Y(0), X(XM), Y(0)].map(f)
      .reduce(function (a, s, i) { return a + (i % 2 ? "," : " ") + s; }, "").trim();
    if (k === 2) return [f(X(-1)) + "," + f(Y(0))].concat(curve(2, -1, 1), [f(X(1)) + "," + f(Y(0))]).join(" ");
    return curve(3, -XM, XM).join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.max(0, Math.min(3, Math.round(v.shape)));
      return { ua: U[k], p: 100 * P[k], say: KEYS[k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k = KEYS.indexOf(m.say), u = m.ua, i;
      // the band of +-u under the chosen density
      var band = [f(X(-u)) + "," + f(Y(0))].concat(curve(k, -u, u), [f(X(u)) + "," + f(Y(0))]);
      out.push('<polygon class="fill-soft" points="' + band.join(" ") + '"/>');
      for (i = 0; i < 4; i += 1) if (i !== k) out.push('<polyline class="muted" points="' + outline(i) + '"/>');
      out.push('<polyline class="path" points="' + outline(k) + '"/>');
      out.push(ln("ref", X(-u), YT, X(-u), Y0), ln("ref", X(u), YT, X(u), Y0));
      out.push(ln("axis", XL, Y0, XR, Y0));
      var marks = [[-1, "−" + it("a")], [0, "0"], [1, "+" + it("a")]];
      for (i = 0; i < 3; i += 1) {
        out.push(ln("tick", X(marks[i][0]), Y0, X(marks[i][0]), Y0 + 4));
        out.push(tx("num", X(marks[i][0]), Y0 + 15, marks[i][1]));
      }
      out.push(tx("lab a", X(u), YT - 4, "+" + it("u")), tx("lab a", X(-u), YT - 4, "−" + it("u")));
      out.push(tx("lab", 8, 16, (vi ? "phân bố " : "") + NAME[vi ? "vi" : "en"][k] + (vi ? "" : " distribution") +
        ": " + it("u") + " = " + it("a") + "/" + DIV[k] + " = " + t.num(u, 3) + it("a"), "start"));
      return out.join("");
    },
  };
})());
