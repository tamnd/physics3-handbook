/* T1, chapter 8, fig:ent-lab-count. Ice at 0 °C melts in the flask of lab:ent-ice-fusion, 0.300 kg of water and 30 J/K,
   with L = 326 kJ/kg as the run with 99 g gave it. When the mass M has melted, 1285.8 (T_1 - T) = M (L + c T).
   Left: the flask and the ice that is left, as one cube. Right: the entropy gained by the ice and its water, lost by the
   warm water and the flask, and the sum. The start values give the end of the still picture, t1-08-lab-count.py. */
phbFigure("ent-ice", (function () {
  var C = 4186, BODY = 0.300 * C + 30, LAT = 326000, ZERO = 273.15;
  var W = 380, H = 226, Y0 = 116, HALF = 84, X0 = 214, BW = 40;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rc(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the smallest of 1, 2 or 5 times a power of ten that is not below x, and at least 50
  function top(x) {
    x = Math.max(x, 50);
    var e = Math.pow(10, Math.floor(Math.log(x) / Math.LN10 + 1e-9)), m = x / e;
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * e;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ice = v.m / 1000, want = ice * v.x / 100, most = BODY * v.t1 / LAT, mm = Math.min(want, most), say;
      var tc = (BODY * v.t1 - mm * LAT) / (BODY + mm * C), k = tc + ZERO;
      var up = mm * LAT / ZERO + mm * C * Math.log(k / ZERO), down = BODY * Math.log(k / (v.t1 + ZERO));
      if (v.x < 0.5) say = "start";
      else if (want > most) say = "stuck";
      else if (v.x > 99.5) say = "done";
      else say = "melting";
      return { t: tc, left: 1000 * (ice - mm), up: up, down: down, sum: up + down, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rc("bg", 0, 0, W, H)], hi = top(Math.max(m.up, -m.down));
      var names = vi ? ["nước đá", "nước ấm", "tổng"] : ["ice", "warm water", "sum"];
      function num(x) { return Math.abs(x) < 0.05 ? "0" : (x > 0 ? "+" : "") + t.num(x, 1); }
      // the flask: 0.300 kg of water stands 84 units high, and the melted ice adds to it
      var x0 = 30, x1 = 118, yb = 186, lev = yb - 84 * (1 + (v.m - m.left) / 300), s = 9 * Math.pow(m.left, 1 / 3);
      out.push(rc("fill-soft", x0, lev, x1 - x0, yb - lev));
      if (m.left > 0.5) {
        var cx = (x0 + x1) / 2 - s / 2, cy = lev - 0.1 * s;
        out.push(rc("bg", cx, cy, s, s), ln("path", cx, cy, cx + s, cy), ln("path", cx, cy + s, cx + s, cy + s),
          ln("path", cx, cy, cx, cy + s), ln("path", cx + s, cy, cx + s, cy + s));
      }
      out.push(ln("axis", x0, 40, x0, yb), ln("axis", x1, 40, x1, yb), ln("axis", x0, yb, x1, yb));
      out.push(tx("lab", (x0 + x1) / 2, yb + 20, t.num(m.t, 1) + " °C"));
      out.push(tx("num", (x0 + x1) / 2, 28, (vi ? "còn " : "") + t.num(m.left, 0) + (vi ? " g nước đá" : " g of ice left")));
      // the bars
      out.push(tx("lab", X0 - 34, 18, "Δ" + it("S") + " (J/K)", "start"));
      out.push(ln("axis", X0, Y0 - HALF, X0, Y0 + HALF));
      [-1, 0, 1].forEach(function (k) {
        out.push(ln("tick", X0 - 4, Y0 - k * HALF, X0, Y0 - k * HALF),
          tx("num", X0 - 6, Y0 - k * HALF + 3.5, t.num(k * hi, 0), "end"));
      });
      [m.up, m.down, m.sum].forEach(function (s2, i) {
        var x = X0 + 8 + i * (BW + 12), h = HALF * Math.abs(s2) / hi, up = i !== 1;
        out.push(rc(i === 2 ? "fill-a" : "fill-soft", x, up ? Y0 - h : Y0, BW, h));
        out.push(tx(i === 2 ? "lab a" : "lab", x + BW / 2, up ? Y0 - h - 5 : Y0 + h + 13, num(s2)));
        out.push(tx("num", x + BW / 2, up ? Y0 + 13 : Y0 - 6, names[i]));
      });
      out.push(ln("axis", X0, Y0, X0 + 3 * (BW + 12) + 4, Y0));
      return out.join("");
    },
  };
})());
