/* B1, chapter 9, fig:mus-beats. Two pure tones over one second, A cos(2 pi f_1 t) with f_1 = 440 Hz and
   a A cos(2 pi f_2 t), and their sum. Each wave has too many cycles to draw, so each is drawn as its envelope, a band
   between its highest and lowest pressure. The sum has the envelope
   A sqrt(1 + a^2 + 2 a cos(2 pi f_b t)), with f_b = |f_2 - f_1| (eq:mus-beats): from A (1 + a) down to A |1 - a|.
   The reader sets f_2 and the ratio a of the amplitudes; the still picture is f_2 = 443 Hz and a = 1. */
phbFigure("mus-beats", (function () {
  var F1 = 440, W = 480, H = 290, X0 = 40, X1 = 450, AP = 16, YA = 40, YB = 92, YS = 170;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function PX(t) { return X0 + (X1 - X0) * t; }
  function band(y, half) {   // a band about the line y, with the half height half(t) in px
    var up = [], low = [], k, t;
    for (k = 0; k <= 400; k++) { t = k / 400; up.push(f(PX(t)) + "," + f(y - half(t))); low.push(f(PX(t)) + "," + f(y + half(t))); }
    return '<polygon class="fill-a" points="' + up.concat(low.reverse()).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fb = Math.abs(v.f2 - F1);
      if (fb < 1e-9) fb = 0;
      return { fb: fb, tb: fb > 0 ? 1 / fb : null, top: 1 + v.a, low: Math.abs(1 - v.a), say: fb > 0 ? "beat" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(band(YA, function () { return AP; }));
      out.push(band(YB, function () { return AP * v.a; }));
      out.push(band(YS, function (s) { return AP * Math.sqrt(1 + v.a * v.a + 2 * v.a * Math.cos(2 * Math.PI * m.fb * s)); }));
      out.push(tx("lab", X1, YA - AP - 6, it("f") + sub("1", " = 440 Hz"), "end"));
      out.push(tx("lab", X1, YB - AP - 6, it("f") + sub("2", " = " + t.num(v.f2, 1) + " Hz"), "end"));
      out.push(tx("lab", X0 + 4, YS - 2 * AP - 8, vi ? "tổng" : "sum", "start"));
      out.push(ln("axis", X0, H - 38, X1 + 6, H - 38));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", PX(k / 5), H - 38, PX(k / 5), H - 34));
        out.push(tx("num", PX(k / 5), H - 22, k ? t.num(k / 5, 1) : "0"));
      }
      out.push(tx("num", X1 + 6, H - 6, it("t") + " (s)", "end"));
      if (m.fb >= 1 && m.fb <= 5) {   // the time of one beat, from one loudest moment to the next
        var xa = PX(0), xb = PX(1 / m.fb), yb = YS + 2 * AP + 8;
        out.push(ln("ref", xa, yb, xb, yb), ln("ref", xa, yb - 4, xa, yb + 4), ln("ref", xb, yb - 4, xb, yb + 4));
        out.push(tx("num", (xa + xb) / 2, yb + 14, it("T") + sub("b", " = " + t.num(m.tb, 2) + " s")));
      }
      return out.join("");
    },
  };
})());
