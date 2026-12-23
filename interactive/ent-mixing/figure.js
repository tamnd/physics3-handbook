/* T1, chapter 8, fig:ent-mixing. Hot water of mass m_1 and 1.0 kg of cold water, mixed with no heat lost, c = 4186
   J/(kg K). T_f = (m_1 T_1 + m_2 T_2)/(m_1 + m_2), Q = m_2 c (T_f - T_2), and each part changes its entropy by
   m c ln(T_f/T_start). Left: the heats, equal and opposite. Right: the changes of the entropy and their sum. At the
   start values, 80 °C, 20 °C and 1.0 kg, the picture is the still one, figs/T1/t1-08-mixing.py: 125.6 kJ, -371.6 and
   +407.9 J/K, sum 36.2 J/K. Each scale grows with its bars, and its numbers are at the left of the panel. */
phbFigure("ent-mixing", (function () {
  var C = 4186, M2 = 1.0, ZERO = 273.15;
  var W = 380, H = 232, Y0 = 118, HALF = 72, BW = 34;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the smallest of 1, 2 or 5 times a power of ten that is not below x, and at least lo
  function top(x, lo) {
    x = Math.max(x, lo);
    var e = Math.pow(10, Math.floor(Math.log(x) / Math.LN10 + 1e-9)), m = x / e;
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * e;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.t1 + ZERO, b = v.t2 + ZERO, tf = (v.m1 * a + M2 * b) / (v.m1 + M2), d = v.t1 - v.t2;
      var sh = v.m1 * C * Math.log(tf / a), sc = M2 * C * Math.log(tf / b), say;
      if (d < 0.5) say = "none";
      else if (d <= 25) say = "small";
      else say = "large";
      return { tf: tf - ZERO, q: M2 * C * (tf - b) / 1000, sh: sh, sc: sc, sum: sh + sc, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var names = vi ? ["nóng", "lạnh", "tổng"] : ["hot", "cold", "sum"];
      function num(x, d) { return Math.abs(x) < 0.05 ? "0" : (x > 0 ? "+" : "") + t.num(x, d); }
      function panel(x0, title, vals, hi, d) {
        out.push(tx("lab", x0 - 30, 16, title, "start"));
        out.push(ln("axis", x0, Y0 - HALF, x0, Y0 + HALF));
        [-1, 0, 1].forEach(function (k) {
          out.push(ln("tick", x0 - 4, Y0 - k * HALF, x0, Y0 - k * HALF),
            tx("num", x0 - 6, Y0 - k * HALF + 3.5, t.num(k * hi, 0), "end"));
        });
        vals.forEach(function (s, i) {
          var x = x0 + 8 + i * (BW + 10), h = HALF * Math.abs(s) / hi, up = s >= 0;
          out.push('<rect class="' + (i === 2 ? "fill-a" : "fill-soft") + '" x="' + f(x) + '" y="' + f(up ? Y0 - h : Y0) +
            '" width="' + BW + '" height="' + f(h) + '"/>');
          out.push(tx(i === 2 ? "lab a" : "lab", x + BW / 2, up ? Y0 - h - 5 : Y0 + h + 13, num(s, d)));
          out.push(tx("num", x + BW / 2, up ? Y0 + 13 : Y0 - 6, names[i]));
        });
        out.push(ln("axis", x0, Y0, x0 + 3 * (BW + 10) + 6, Y0));
      }
      panel(42, it("Q") + " (kJ)", [-m.q, m.q, 0], top(m.q, 10), 1);
      panel(236, "Δ" + it("S") + " (J/K)", [m.sh, m.sc, m.sum], top(Math.max(-m.sh, m.sc), 20), 1);
      out.push(tx("lab", W / 2, H - 10, (vi ? "Cuối cùng cả hai phần ở " : "Both parts end at ") + t.num(m.tf, 1) + " °C"));
      return out.join("");
    },
  };
})());
