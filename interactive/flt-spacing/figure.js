/* Chapter 2, fig:flt-number-line. The floats next to a number x = m 10^p, with m from 1 to 9.99 and p from -300 to
   300, all in the normal range of float64. The power of 2 below x is 2^k, so the gap from x to the next float above
   is 2^(k - 52) (sec:flt-floats). The upper panel draws x and the four floats on each side, found by stepping one
   gap at a time; below a power of 2 the gap halves. The lower panel draws gap/(eps_m |y|) = 2^k/|y| across the decade
   for y from 10^p to 10^(p + 1), a sawtooth between 1/2 and 1 (eq:flt-gap), with a dot at x. Its vertical axis runs from
   0.4 to 1.1, so the sawtooth never sits on the edge of the panel. Powers of 2 are built by exact products, not by
   Math.pow. */
phbFigure("flt-spacing", (function () {
  var W = 400, H = 306, XL = 44, XR = 372, YA = 80, UA = 4.6, YT = 146, YB = 230, RLO = 0.4, RHI = 1.1;
  var LOG2 = Math.log10(2);
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sub" dy="-5">' + s + '</tspan><tspan dy="5">\u200a</tspan>'; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  // 2^k, exact for the normal range, by products of exact powers of 2
  function pow2(k) {
    var r = 1;
    while (k >= 30) { r *= 1073741824; k -= 30; }
    while (k <= -30) { r /= 1073741824; k += 30; }
    return k >= 0 ? r * (1 << k) : r / (1 << -k);
  }
  // the k with 2^k <= y < 2^(k + 1), for y > 0 in the normal range
  function expo(y) {
    var k = Math.floor(Math.log2(y));
    while (pow2(k) > y) k--;
    while (pow2(k + 1) <= y) k++;
    return k;
  }
  function up(y) { return y + pow2(expo(y) - 52); }
  function down(y) { var k = expo(y); return y - (y === pow2(k) ? pow2(k - 53) : pow2(k - 52)); }
  function minus(n) { return n < 0 ? "\u2212" : ""; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = clamp(Number(v.m), 1, 9.99), p = clamp(Math.round(v.p), -300, 300);
      var x = m * Math.pow(10, p), k = expo(x), r = pow2(k) / x;
      return { m: m, p: p, x: x, k: k, gexp: k - 52, ratio: r, digits: Math.log10(x) - (k - 52) * LOG2,
        say: r > 0.9 ? "above" : r < 0.6 ? "below" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, y, u, xs = [], g = pow2(m.k - 52), q, a, b, L, pts, j, kk;
      function n0(n) { return minus(n) + t.num(Math.abs(n), 0); }
      function p2(n) { return "2" + sup(n0(n)); }
      function sci(z) {
        var e = Math.floor(Math.log10(z)), c = Math.pow(10, Math.log10(z) - e);
        if (c >= 9.9995) { c /= 10; e += 1; }
        return t.num(c, 3) + " \u00d7 10" + sup(n0(e));
      }
      function XA(s) { return XL + (s + UA) / (2 * UA) * (XR - XL); }
      function XB(l) { return XL + (l - m.p) * (XR - XL); }
      function YR(r) { return YB - (r - RLO) / (RHI - RLO) * (YB - YT); }
      var gapw = vi ? "khoảng cách" : "gap";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Các số float64 cạnh " + it("x") + " = " + it("m") + " \u00d7 10" + sup(it("p")) :
        "The float64 numbers next to " + it("x") + " = " + it("m") + " \u00d7 10" + sup(it("p")), "start"));
      // upper panel: x and four floats on each side
      y = m.x; xs.push(0);
      for (i = 0; i < 4; i++) { y = up(y); xs.push((y - m.x) / g); }
      y = m.x;
      for (i = 0; i < 4; i++) { y = down(y); xs.push((y - m.x) / g); if (y === pow2(m.k)) q = (y - m.x) / g; }
      if (m.x === pow2(m.k)) q = 0;
      out.push(ln("axis", XL - 8, YA, XR + 8, YA));
      for (i = 0; i < xs.length; i++) {
        u = xs[i];
        out.push(ln(u === 0 ? "path" : "tick", XA(u), u === 0 ? YA - 16 : YA - 8, XA(u), u === 0 ? YA + 16 : YA + 8));
      }
      out.push('<circle class="dot" cx="' + f(XA(0)) + '" cy="' + f(YA) + '" r="3.4"/>');
      out.push(tx("num", XA(0), YA + 30, q === 0 ? it("x") + " = " + p2(m.k) : it("x")));
      if (q !== undefined && q !== 0) {
        out.push(ln("alt", XA(q), YA - 20, XA(q), YA + 20), tx("num", XA(q), YA + 30, p2(m.k)));
      }
      out.push(ln("line", XA(0), YA - 26, XA(1), YA - 26), ln("line", XA(0), YA - 30, XA(0), YA - 22),
        ln("line", XA(1), YA - 30, XA(1), YA - 22), tx("num", XA(0.5), YA - 33, gapw));
      // lower panel: gap/(eps_m |y|) across the decade of x
      out.push(tx("lab", 8, 134, gapw + "/(" + it("\u03b5") + sub("m") + "|" + it("y") + "|) " +
        (vi ? "với " : "for ") + it("y") + (vi ? " từ 10" : " from 10") + sup(it("p")) + (vi ? " đến 10" : " to 10") +
        sup(it("p") + " + 1"), "start"));
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT - 6));
      [0.5, 0.75, 1].forEach(function (r) {
        out.push(ln("tick", XL - 4, YR(r), XL, YR(r)), tx("num", XL - 6, YR(r) + 4, t.num(r, 2), "end"));
      });
      [1, 2, 5, 10].forEach(function (c) {
        out.push(ln("tick", XB(m.p + Math.log10(c)), YB, XB(m.p + Math.log10(c)), YB + 4));
      });
      out.push(tx("num", XB(m.p), YB + 16, t.num(10, 0) + sup(n0(m.p))),
        tx("num", XB(m.p + 1), YB + 16, t.num(10, 0) + sup(n0(m.p + 1))));
      out.push(tx("num", XB(m.p + Math.log10(2)), YB + 16, t.num(2, 0)),
        tx("num", XB(m.p + Math.log10(5)), YB + 16, t.num(5, 0)));
      // the pieces between the powers of 2 in the decade, in log10 y
      a = m.p; kk = Math.floor(m.p / LOG2);
      while (a < m.p + 1) {
        b = Math.min(m.p + 1, (kk + 1) * LOG2);
        if (b > a) {
          pts = [];
          for (j = 0; j <= 24; j++) {
            L = a + (b - a) * j / 24;
            pts.push(f(XB(L)) + "," + f(YR(Math.pow(2, kk - L / LOG2))));
          }
          out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
          if (b < m.p + 1) out.push(ln("alt", XB(b), YR(0.5), XB(b), YR(1)));
        }
        a = b; kk += 1;
      }
      out.push('<circle class="dot" cx="' + f(XB(Math.log10(m.x))) + '" cy="' + f(YR(m.ratio)) + '" r="3.4"/>');
      // the numbers
      out.push(tx("num", 8, 264, it("x") + " = " + sci(m.x) + (vi ? ", giữa " : ", between ") + p2(m.k) +
        (vi ? " và " : " and ") + p2(m.k + 1), "start"));
      out.push(tx("num", 8, 281, gapw + " = " + p2(m.gexp) + " \u2248 " + sci(g), "start"));
      out.push(tx("num", 8, 298, gapw + "/(" + it("\u03b5") + sub("m") + "|" + it("x") + "|) = " + t.num(m.ratio, 3) +
        (vi ? "; khoảng " : "; about ") + t.num(m.digits, 2) + (vi ? " chữ số thập phân" : " decimal digits"),
        "start"));
      return out.join("");
    },
  };
})());
