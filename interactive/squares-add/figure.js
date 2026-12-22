/* F2, chapter 5, fig:bdg-rss-triangle. The root sum of squares as a length, computed from a formula, not simulated.
   The reader sets two independent contributions a and b, from 0 to 1 in any one unit. They are the legs of a right
   triangle, drawn to one scale, with a square on each leg and on the hypotenuse: the areas a^2 and b^2 add to the
   area u_c^2 of the third square, so the combined value u_c = sqrt(a^2 + b^2) of eq:bdg-rss-sum is the hypotenuse.
   The plain sum a + b is the path along the two legs, which is never shorter. The share of each contribution is its
   part of the variance, a^2/(a^2 + b^2) and b^2/(a^2 + b^2), shown as a bar split in two. At a = 0.3 and b = 0.4 the
   figure is panel (a) of the still picture figs/F2/f2-05-rss-triangle.py: u_c = 0.5 and a + b = 0.7. */
phbFigure("squares-add", (function () {
  var W = 360, H = 272, S = 80, OX = 88, OY = 186;
  function f(x) { return Number(x).toFixed(2); }
  function P(x, y) { return f(OX + S * x) + "," + f(OY - S * y); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) { return '<polygon class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x) { return Math.max(0, Math.min(1, x)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = clamp(v.a), b = clamp(v.b), q = a * a + b * b, uc = Math.sqrt(q);
      return {
        a: a, b: b, uc: uc, plain: a + b,
        shareA: q > 0 ? 100 * a * a / q : 0, shareB: q > 0 ? 100 * b * b / q : 0,
        say: q > 0 ? "sum" : "zero",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = m.a, b = m.b;
      // the squares on the legs, a^2 below the leg a and b^2 to the left of the leg b
      if (a > 0) out.push(poly("fill-soft", [P(0, 0), P(a, 0), P(a, -a), P(0, -a)]));
      if (b > 0) out.push(poly("fill-grid", [P(0, 0), P(0, b), P(-b, b), P(-b, 0)]));
      // the square on the hypotenuse, outward: the corners A, B, B + (b, a), A + (b, a)
      if (m.uc > 0) out.push(poly("muted", [P(a, 0), P(0, b), P(b, a + b), P(a + b, a)]));
      // the triangle: the two legs (the plain sum is the path along them) and the hypotenuse u_c
      out.push(ln("line", OX, OY, OX + S * a, OY), ln("line", OX, OY, OX, OY - S * b));
      if (m.uc > 0) out.push(ln("path", OX + S * a, OY, OX, OY - S * b));
      out.push('<path class="muted" d="M' + P(0.07, 0) + " L" + P(0.07, 0.07) + " L" + P(0, 0.07) + '"/>');
      // the labels: a and b outside their squares, the areas inside them
      if (a > 0) out.push(tx("lab", OX + S * a + 5, OY + S * a / 2 + 4, it("a"), "start"));
      if (b > 0) out.push(tx("lab", OX - S * b / 2, OY - S * b - 5, it("b")));
      if (a > 0.12) out.push(tx("num", OX + S * a / 2, OY + S * a / 2 + 4, it("a") + "²"));
      if (b > 0.12) out.push(tx("num", OX - S * b / 2, OY - S * b / 2 + 4, it("b") + "²"));
      if (m.uc > 0.12) {
        out.push(tx("lab a", OX + S * (a + b) / 2, OY - S * (a + b) / 2 + 4,
          it("u") + '<tspan class="sub" dy="2">c</tspan><tspan dy="-2">²</tspan>'));
      }
      // the numbers, on the right
      var X0 = 252;
      out.push(tx("lab", 8, 16, vi ? "Các bình phương cộng lại: " + it("a") + "² + " + it("b") + "² = " + it("u") +
        '<tspan class="sub" dy="2">c</tspan><tspan dy="-2">²</tspan>' :
        "Squares add: " + it("a") + "² + " + it("b") + "² = " + it("u") +
        '<tspan class="sub" dy="2">c</tspan><tspan dy="-2">²</tspan>', "start"));
      out.push(tx("lab a", X0, 52, it("u") + '<tspan class="sub" dy="2">c</tspan><tspan dy="-2"> = ' +
        t.num(m.uc, 3) + "</tspan>", "start"));
      out.push(tx("lab", X0, 70, it("a") + " + " + it("b") + " = " + t.num(m.plain, 3), "start"));
      // the shares of the variance as one bar split in two
      var BW = 100, BY = 92;
      out.push(tx("num", X0, BY - 4, vi ? "phần của phương sai" : "share of the variance", "start"));
      if (m.uc > 0) {
        var wa = BW * m.shareA / 100;
        out.push('<rect class="fill-soft" x="' + f(X0) + '" y="' + f(BY) + '" width="' + f(wa) + '" height="12"/>');
        out.push('<rect class="fill-grid" x="' + f(X0 + wa) + '" y="' + f(BY) + '" width="' + f(BW - wa) +
          '" height="12"/>');
      }
      out.push('<rect class="muted" x="' + f(X0) + '" y="' + f(BY) + '" width="' + f(BW) + '" height="12"/>');
      out.push(tx("num", X0, BY + 26, it("a") + ": " + t.num(m.shareA, 1) + " %", "start"));
      out.push(tx("num", X0 + 54, BY + 26, it("b") + ": " + t.num(m.shareB, 1) + " %", "start"));
      return out.join("");
    },
  };
})());
