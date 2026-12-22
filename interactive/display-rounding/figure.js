/* F2, chapter 2, fig:ins-rounding. A display that rounds to dx = 0.01 mm, for true values from 23.20 mm to 23.30 mm.
   (a) The reading against the true value: a staircase of steps dx, about the line where the two are equal. (b) The
   error, the reading minus the true value: a sawtooth between -a and +a, a = dx/2. A dot on each panel follows the
   true value of the slider. The still picture is figs/F2/f2-02-digital-interval.py. */
phbFigure("display-rounding", (function () {
  var W = 360, H = 290, LO = 23.2, HI = 23.3, DX = 0.01, A = DX / 2;
  var XL = 58, XR = 344;                 // the horizontal axis of both panels
  var TA = 24, BA = 150;                 // panel (a): the top and the bottom of the reading axis
  var TB = 190, BB = 262;                // panel (b): the top and the bottom of the error axis
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return XL + (x - LO) / (HI - LO) * (XR - XL); }
  function YA(r) { return BA - (r - LO) / (HI - LO) * (BA - TA); }
  function YB(e) { return (TB + BB) / 2 - e / (2 * A) * (BB - TB) * 0.8; }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function read(x) { return Math.round(x * 100) / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = read(v.x);
      return { r: r, err: r - v.x, a: A, say: "inside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, x0, x1, r;
      // panel (a): the axes, the line r = x and the staircase
      out.push(ln("axis", XL, BA, XR, BA), ln("axis", XL, BA, XL, TA));
      for (k = 0; k <= 10; k += 1) {
        var xv = LO + k * DX;
        out.push(ln("tick", X(xv), BA, X(xv), BA + 3), ln("tick", XL - 3, YA(xv), XL, YA(xv)));
        if (k % 5 === 0) {
          out.push(tx("num", X(xv), BA + 14, t.num(xv, 2)));
          out.push(tx("num", XL - 5, YA(xv) + 3.5, t.num(xv, 2), "end"));
        }
      }
      out.push(ln("ref", X(LO), YA(LO), X(HI), YA(HI)));
      for (k = 0; k <= 10; k += 1) {
        r = LO + k * DX;
        x0 = Math.max(LO, r - A); x1 = Math.min(HI, r + A);
        out.push(ln("line", X(x0), YA(r), X(x1), YA(r)));
      }
      out.push(ln("muted", X(v.x), YA(m.r), X(v.x), BA));
      out.push('<circle class="dot-a" cx="' + f(X(v.x)) + '" cy="' + f(YA(m.r)) + '" r="3.4"/>');
      out.push(tx("lab", XL + 4, TA - 8, "(a) " + (vi ? "số đọc " : "reading ") + it("r") + " (mm)", "start"));
      // panel (b): the error, a sawtooth between -a and +a
      out.push(ln("axis", XL, (TB + BB) / 2, XR, (TB + BB) / 2), ln("axis", XL, BB, XL, TB));
      out.push(ln("ref", XL, YB(A), XR, YB(A)), ln("ref", XL, YB(-A), XR, YB(-A)));
      out.push(tx("num", XL - 5, YB(A) + 3.5, "+" + it("a"), "end"), tx("num", XL - 5, YB(-A) + 3.5, "−" + it("a"), "end"));
      out.push(tx("num", XL - 5, YB(0) + 3.5, t.num(0, 0), "end"));
      for (k = 0; k <= 10; k += 1) {
        r = LO + k * DX;
        x0 = Math.max(LO, r - A); x1 = Math.min(HI, r + A);
        out.push(ln("path", X(x0), YB(r - x0), X(x1), YB(r - x1)));
      }
      out.push('<circle class="dot-a" cx="' + f(X(v.x)) + '" cy="' + f(YB(m.err)) + '" r="3.4"/>');
      out.push(tx("lab", XL + 4, TB - 8, "(b) " + (vi ? "sai số " : "error ") + it("r") + " − " + it("x"), "start"));
      out.push(tx("num", XR, H - 6, (vi ? "giá trị thực " : "true value ") + it("x") + " (mm)", "end"));
      out.push(tx("num", W - 8, TA - 8, it("δx") + " = " + t.num(DX, 2) + " mm", "end"));
      return out.join("");
    },
  };
})());
