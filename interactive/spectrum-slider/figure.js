/* E1, chapter 13, fig:emw-opening. The electromagnetic spectrum on one scale of wavelength, as in
   figs/E1/e1-13-opening.py: x = W (LO - log10 lambda)/(LO - HI) with LO = 3 and HI = -15 (1 km to 1 fm), the bands,
   a tick at each factor of 1000, the sources above and the objects of the size of the wavelength below. The reader
   sets the frequency f; the mark is at lambda = c/f, the band that holds it is drawn in the accent, and the values of
   lambda and f are written under the scale. */
phbFigure("spectrum-slider", (function () {
  var C = 299792458, LO = 3, HI = -15, WS = 10, HB = 0.5;
  var W = 430, H = 218;
  function SX(x) { return 22 + 38.6 * x; }
  function Y(y) { return 24 + 44 * (1.95 - y); }
  function XL(lam) { return SX(WS * (LO - Math.log10(lam)) / (LO - HI)); }
  // (name of the say, en, vi, long end, short end); the visible band has no name on the scale
  var BANDS = [["radio", "radio", "vô tuyến", 1e3, 0.3], ["microwave", "microwave", "vi sóng", 0.3, 1e-3],
    ["infrared", "infrared", "hồng ngoại", 1e-3, 700e-9], ["visible", "", "", 700e-9, 400e-9],
    ["uv", "UV", "UV", 400e-9, 10e-9], ["xray", "X-ray", "tia X", 10e-9, 10e-12], ["gamma", "gamma", "gamma", 10e-12, 1e-15]];
  var SOURCES = [[30, "radio mast", "cột ăng ten", 0], [0.12, "microwave oven", "lò vi sóng", 1],
    [10e-6, "warm body", "cơ thể ấm", 0], [550e-9, "Sun, lamp", "Mặt Trời, đèn", 1], [0.1e-9, "X-ray tube", "ống tia X", 0],
    [1e-12, "nucleus", "hạt nhân", 1]];
  var OBJECTS = [[100, "building", "tòa nhà", 0], [1, "person", "người", 1], [1e-3, "pinhead", "đầu ghim", 0],
    [1e-6, "bacterium", "vi khuẩn", 1], [1e-9, "molecule", "phân tử", 0], [0.1e-9, "atom", "nguyên tử", 1],
    [1e-14, "nucleus", "hạt nhân", 0]];
  var TICKS = [[1e3, "1 km"], [1, "1 m"], [1e-3, "1 mm"], [1e-6, "1 μm"], [1e-9, "1 nm"], [1e-12, "1 pm"], [1e-15, "1 fm"]];
  var SUP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x0, y0, x1, y1, extra) {
    return '<rect class="' + c + '" x="' + f(x0) + '" y="' + f(y0) + '" width="' + f(x1 - x0) + '" height="' +
      f(y1 - y0) + '"' + (extra || "") + "/>";
  }
  // x = m 10^e with 1 <= m < 10, as m rounded to two decimals shows it
  function sci(x) {
    var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
    if (Number(m.toFixed(2)) >= 10) { m /= 10; e += 1; }
    return [m, e];
  }
  function sup(e) { return String(e).split("").map(function (ch) { return SUP[ch]; }).join(""); }
  function band(lam) {
    for (var k = 0; k < BANDS.length - 1; k++) if (lam > BANDS[k][4]) return k;
    return BANDS.length - 1;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fr = Math.pow(10, v.lf), lam = C / fr, a = sci(lam), b = sci(fr);
      return { lam: lam, lm: a[0], le: sup(a[1]), fm: b[0], fe: sup(b[1]), say: BANDS[band(lam)][0] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var live = band(m.lam), xm = XL(m.lam), k;
      BANDS.forEach(function (q, j) {
        var x0 = XL(q[3]), x1 = XL(q[4]);
        if (q[0] === "visible") out.push(rect("fill-a", x0, Y(HB), x1, Y(0), ' opacity="0.75"'), rect("line", x0, Y(HB), x1,
          Y(0), ' fill-opacity="0"'));
        else if (j === live) out.push(rect("soft", x0, Y(HB), x1, Y(0)));
        else out.push(rect("ground", x0, Y(HB), x1, Y(0), j % 2 ? "" : ' fill-opacity="0.45"'));
      });
      // the mark of the wavelength, under the names of the bands
      out.push(ln("path", xm, Y(HB) - 3, xm, Y(0) + 3));
      BANDS.forEach(function (q, j) {
        if (!q[1]) return;
        var x0 = XL(q[3]), x1 = XL(q[4]), name = vi ? q[2] : q[1], w = 5.4 * name.length + 6, xc = (x0 + x1) / 2;
        if (j === live && Math.abs(xm - xc) < w / 2) {   // move the name off the mark when the band has room for it
          if (xm - x0 > x1 - xm && xm - x0 > w) xc = (x0 + xm) / 2;
          else if (x1 - xm > w) xc = (xm + x1) / 2;
        }
        out.push(tx(j === live ? "num a" : "num", xc, Y(HB / 2) + 3.5, name));
      });
      out.push(tx("num a", XL(550e-9), Y(HB) - 8, vi ? "nhìn thấy" : "visible"));
      TICKS.forEach(function (q) {
        out.push(ln("tick", XL(q[0]), Y(0), XL(q[0]), Y(0) + 4), tx("num", XL(q[0]), Y(0) + 14, q[1]));
      });
      SOURCES.forEach(function (q) {
        var x = XL(q[0]), top = HB + 0.55 + 0.4 * q[3];
        out.push(ln("muted", x, Y(HB + 0.35), x, Y(top)), tx("num", x, Y(top) - 4, vi ? q[2] : q[1]));
      });
      OBJECTS.forEach(function (q) {
        var x = XL(q[0]), y = -0.62 - 0.4 * q[3];
        out.push(ln("muted", x, Y(-0.45), x, Y(y)), '<circle class="fill-ink" cx="' + f(x) + '" cy="' + f(Y(y)) +
          '" r="2"/>', tx("num", x, Y(y) + 13, vi ? q[2] : q[1]));
      });
      out.push(tx("num", SX(-0.05), Y(1.95) + 3, vi ? "nguồn" : "sources", "start"));
      out.push(tx("num", SX(-0.05), Y(-1.75) + 3, vi ? "vật có cỡ bằng bước sóng" : "objects of the size of the wavelength",
        "start"));
      // the values of the mark, in the bottom row
      var a = sci(m.lam), b = sci(Math.pow(10, v.lf));
      var s = '<tspan class="it">λ</tspan> = ' + t.num(a[0], 2) + " × 10<tspan class=\"sup\" dy=\"-4\">" + a[1] +
        '</tspan><tspan dy="4">\u00a0m,\u00a0\u00a0\u00a0</tspan><tspan class="it">f</tspan> = ' + t.num(b[0], 2) +
        ' × 10<tspan class="sup" dy="-4">' + b[1] + '</tspan><tspan dy="4">\u00a0Hz</tspan>';
      out.push(tx("lab a", Math.max(112, Math.min(W - 112, xm)), H - 6, s));
      return out.join("");
    },
  };
})());
