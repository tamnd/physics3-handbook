/* T1, chapter 3, fig:hwk-cups. Two cups of 0.25 kg of tea at 20 °C. The first takes in the heat Q, and a stirrer does the
   work W on the second. By the first law (eq:hwk-first-law) each warms by its energy divided by m c, with c = 4186
   J/(kg K). At the start values, 1.05 kJ each, both reach 21 °C, as in the still program figs/T1/t1-03-cups.py. */
phbFigure("hwk-stirred-cup", (function () {
  var MC = 0.25 * 4186, W = 380, H = 214, YB = 150;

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
  // an arrow of the class c from (x1, y1) to (x2, y2), with a head of the size h
  function arrow(c, x1, y1, x2, y2, h) {
    var dx = x2 - x1, dy = y2 - y1, r = Math.sqrt(dx * dx + dy * dy) || 1;
    dx *= h / r; dy *= h / r;
    return ln(c, x1, y1, x2 - dx, y2 - dy) + '<path class="' + c + ' head" d="M' + f(x2) + " " + f(y2) + "L" +
      f(x2 - dx - dy * 0.42) + " " + f(y2 - dy + dx * 0.42) + "L" + f(x2 - dx + dy * 0.42) + " " +
      f(y2 - dy - dx * 0.42) + 'Z"/>';
  }
  function T(e) { return 20 + 1000 * e / MC; }
  // a cup with its foot at (x, YB) and a thermometer from 20 to 25 °C beside it
  function cup(x, th, t) {
    var out = [], k, y = function (a) { return YB - 8 - 17 * (a - 20); };
    out.push('<path class="line" d="M' + (x + 32) + " " + (YB - 50) + "a15 15 0 1 1 -5 28" + '"/>');
    out.push('<path class="body" d="M' + (x - 26) + " " + YB + "h52l9 -76h-70z" + '"/>');
    out.push('<path class="soft" d="M' + (x - 24) + " " + (YB - 3) + "h48l6 -52h-60z" + '"/>');
    out.push(rect("body", x + 74, YB - 100, 8, 100), rect("fill-a", x + 76, y(th), 4, YB - 2 - y(th)));
    for (k = 20; k <= 25; k++) out.push(ln("tick", x + 82, y(k), x + 86, y(k)), tx("num", x + 89, y(k) + 3.5, t.num(k, 0), "start"));
    out.push(tx("lab a", x + 78, YB - 108, t.num(th, 2) + " °C"));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = Math.round(100 * (v.Q - v.W));
      return { ta: T(v.Q), tb: T(v.W), gap: Math.abs(T(v.Q) - T(v.W)), Q: v.Q, W: v.W,
        say: d > 0 ? "heated" : d < 0 ? "stirred" : v.Q > 0 ? "same" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], a = 62, b = 250;
      out.push(rect("ground", a - 42, YB, 84, 12), cup(a, m.ta, t));
      if (v.Q > 0) out.push(arrow("vel", a, YB + 14, a, YB - 14 - 5 * v.Q, 9));
      out.push(ln("line", b - 44, YB, b + 44, YB), cup(b, m.tb, t));
      out.push(rect("ground", b - 14, 18, 28, 26), ln("line", b, 44, b, YB - 22), rect("ground", b - 14, YB - 24, 28, 9));
      if (v.W > 0) {
        out.push('<path class="line" d="M' + (b - 20) + " 58a20 6 0 0 0 38 3" + '"/>',
          '<path class="vel head" d="M' + (b + 21) + ' 53l-7 5l7 6z"/>');
      }
      out.push(tx("lab", a, YB + 34, it("Q") + " = " + t.num(v.Q, 2) + " kJ"), tx("lab", b, YB + 34, it("W") + " = " + t.num(v.W, 2) + " kJ"));
      out.push(tx("lab", a, YB + 54, vi ? "đun" : "heated"), tx("lab", b, YB + 54, vi ? "khuấy" : "stirred"));
      return out.join("");
    },
  };
})());
