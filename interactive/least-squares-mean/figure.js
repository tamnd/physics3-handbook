/* F2, chapter 3, fig:rep-squares. The sum of squared deviations S(c) for five simulated timings of one swing, the
   first five of the text: 1.76, 1.74, 1.75, 1.81 and 1.59 s, with the mean 1.73 s and S(mean) = 0.0274 s^2. The
   reader moves the trial value c. (a) The five timings on a line, c as a vertical line, and the squared deviation of
   each timing drawn as a square on its distance from c (cut at the top of the panel). (b) The parabola S(c), with
   the point of the present c; it is lowest at the mean, and S(c) = S(mean) + n (c - mean)^2 (eq:rep-squares). The
   still picture is figs/F2/f2-03-squares.py. */
phbFigure("least-squares-mean", (function () {
  var W = 360, H = 306, Q = [1.76, 1.74, 1.75, 1.81, 1.59], NQ = Q.length;
  var XL = 44, XR = 340, LO = 1.5, HI = 2.0;          // both panels share the axis of c
  var YA = 140, TA = 26;                              // panel (a): the line of the timings and the top
  var YB = 270, TB = 178, SMAX = 0.3;                 // panel (b): the axis of S from 0 to 0.3 s^2
  var MEAN = 0, i;
  for (i = 0; i < NQ; i += 1) MEAN += Q[i] / NQ;
  function S(c) {
    var s = 0;
    for (var k = 0; k < NQ; k += 1) s += (Q[k] - c) * (Q[k] - c);
    return s;
  }
  var SMIN = S(MEAN);
  function f(x) { return Number(x).toFixed(2); }
  function X(c) { return XL + (c - LO) / (HI - LO) * (XR - XL); }
  function Y(s) { return YB - Math.min(s, SMAX) / SMAX * (YB - TB); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.max(1.55, Math.min(1.95, v.c));
      return { c: c, S: S(c), Smin: SMIN, extra: NQ * (c - MEAN) * (c - MEAN), mean: MEAN, say: "sum" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, c = m.c, px = (XR - XL) / (HI - LO);
      // panel (a): the squares on the distances from c, cut at the top of the panel
      out.push('<defs><clipPath id="least-squares-mean-clip"><rect x="0" y="' + TA + '" width="' + W + '" height="' +
        (YA - TA) + '"/></clipPath></defs>');
      out.push('<g clip-path="url(#least-squares-mean-clip)">');
      for (k = 0; k < NQ; k += 1) {
        var side = Math.abs(Q[k] - c) * px;
        if (side > 0.01) {
          out.push('<rect class="soft" fill-opacity="0.45" x="' + f(Math.min(X(Q[k]), X(c))) + '" y="' +
            f(YA - side) + '" width="' + f(side) + '" height="' + f(side) + '"/>');
        }
      }
      out.push("</g>");
      out.push(ln("axis", XL - 4, YA, XR + 4, YA));
      for (k = 0; k <= 5; k += 1) {
        out.push(ln("tick", X(LO + k * 0.1), YA, X(LO + k * 0.1), YA + 4));
        out.push(tx("num", X(LO + k * 0.1), YA + 15, t.num(LO + k * 0.1, 1)));
      }
      for (k = 0; k < NQ; k += 1) out.push('<circle class="dot" cx="' + f(X(Q[k])) + '" cy="' + YA + '" r="3"/>');
      out.push(ln("ref", X(MEAN), TA, X(MEAN), YA));
      out.push('<line class="path" x1="' + f(X(c)) + '" y1="' + TA + '" x2="' + f(X(c)) + '" y2="' + YA + '"/>');
      out.push(tx("lab a", X(c) + 4, TA + 12, it("c"), "start"));
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "năm lần bấm giờ (s) và các bình phương" :
        "five timings (s) and the squares"), "start"));
      // panel (b): the parabola S(c)
      var pts = [];
      for (k = 0; k <= 80; k += 1) {
        var cc = 1.55 + k * 0.005;
        pts.push(f(X(cc)) + "," + f(Y(S(cc))));
      }
      out.push(ln("ref", X(MEAN), TB - 4, X(MEAN), YB));
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("axis", XL - 4, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 6));
      for (k = 0; k <= 3; k += 1) {
        out.push(ln("tick", XL - 4, Y(k * 0.1), XL, Y(k * 0.1)));
        out.push(tx("num", XL - 6, Y(k * 0.1) + 3.5, t.num(k * 0.1, 1), "end"));
      }
      for (k = 0; k <= 5; k += 1) {
        out.push(ln("tick", X(LO + k * 0.1), YB, X(LO + k * 0.1), YB + 4));
        out.push(tx("num", X(LO + k * 0.1), YB + 15, t.num(LO + k * 0.1, 1)));
      }
      out.push('<circle class="dot-a" cx="' + f(X(c)) + '" cy="' + f(Y(m.S)) + '" r="3.5"/>');
      out.push(tx("lab", X(MEAN), YB + 28, it("q̄"), "middle"));
      out.push(tx("num", XR + 4, YB + 28, it("c") + " (s)", "end"));
      out.push(tx("lab", 8, TB - 16, "(b) " + it("S") + "(" + it("c") + ") (s" + '<tspan class="sup" dy="-4">2' +
        '</tspan><tspan dy="4">)</tspan>', "start"));
      out.push(tx("num", W - 8, TB - 16, it("S") + "(" + it("c") + ") = " + t.num(m.S, 4), "end"));
      return out.join("");
    },
  };
})());
