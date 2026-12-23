/* Q1, chapter 3, fig:bbr-einstein-solid. Weber's twelve points for diamond (data/Q1/weber1875-diamond) with
   Einstein's curve 3R x^2 e^x/(e^x - 1)^2, x = Theta_E/T, for the Einstein temperature that the reader sets, and
   Einstein's own 1325 K as a dashed curve. Right: the residuals from the reader's curve, on the axes of the still
   picture figs/Q1/q1-03-einstein-solid.py; a residual beyond the axis is drawn as a triangle at its edge. The start
   value 1296 K is the least-squares value of the still picture. */
phbFigure("einstein-solid", (function () {
  var R3 = 3 * 8.314462618;
  var PTS = [[222.4, 3.188], [262.4, 4.795], [283.7, 5.665], [306.4, 6.619], [331.3, 7.690], [358.5, 8.862],
    [413, 11.134], [479.2, 13.724], [520, 15.192], [879.7, 22.133], [1079.7, 22.539], [1258, 23.041]];
  var W = 400, H = 232, TOP = 22, BOT = 192;
  var A = { x0: 44, x1: 188, y0: 0, y1: 27 }, B = { x0: 252, x1: 392, y0: -1, y1: 1.5 };
  function f(x) { return Number(x).toFixed(2); }
  function px(P, t) { return P.x0 + (P.x1 - P.x0) * t / 1400; }
  function py(P, v) { return BOT - (BOT - TOP) * (v - P.y0) / (P.y1 - P.y0); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function einstein(x) { return x < 1e-6 ? 1 : x * x * Math.exp(-x) / Math.pow(-Math.expm1(-x), 2); }
  function curve(th) {
    var p = [], k, t;
    for (k = 0; k <= 140; k++) { t = 20 + 1380 * k / 140; p.push(f(px(A, t)) + "," + f(py(A, R3 * einstein(th / t)))); }
    return p.join(" ");
  }
  function frame(P, yt, dg, xl, yl) {
    var o = [ln("axis", P.x0, BOT, P.x1, BOT), ln("axis", P.x0, BOT, P.x0, TOP)], k;
    for (k = 0; k <= 3; k++) {
      o.push(ln("tick", px(P, 400 * k), BOT, px(P, 400 * k), BOT + 3),
        tx("num", px(P, 400 * k), BOT + 13, String(400 * k)));
    }
    return o.concat(yt.map(function (v) {
      return ln("tick", P.x0 - 3, py(P, v), P.x0, py(P, v)) + tx("num", P.x0 - 5, py(P, v) + 3.5, dg(v), "end");
    }), [tx("lab", P.x1, BOT + 27, xl, "end"), tx("lab", P.x0 - 4, TOP - 9, yl, "start")]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var S = 0, lo = Infinity, hi = -Infinity;
      PTS.forEach(function (p) {
        var r = p[1] - R3 * einstein(v.th / p[0]);
        S += r * r; lo = Math.min(lo, r); hi = Math.max(hi, r);
      });
      return { S: S, rms: Math.sqrt(S / 12), say: hi < 0 ? "above" : (lo > 0 ? "below" : "mixed") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var unit = " (J/(mol K))";
      out = out.concat(frame(A, [0, 5, 10, 15, 20, 25], function (q) { return String(q); },
        it("T") + " (K)", it("C") + unit));
      out.push(ln("ref", A.x0, py(A, R3), A.x1, py(A, R3)), tx("num", A.x0 + 6, py(A, R3) - 4, "3" + it("R"), "start"));
      out.push('<polyline class="alt" stroke-dasharray="5 3" fill="none" points="' + curve(1325) + '"/>');
      out.push('<polyline class="path" points="' + curve(v.th) + '"/>');
      PTS.forEach(function (p) {
        out.push('<circle class="dot" cx="' + f(px(A, p[0])) + '" cy="' + f(py(A, p[1])) + '" r="2.4"/>');
      });
      out.push(ln("path", px(A, 640), py(A, 8), px(A, 800), py(A, 8)),
        tx("num", px(A, 820), py(A, 8) + 3.5, it("Θ") + '<tspan class="sub" dy="3">E</tspan><tspan dy="-3"> = ' +
          t.num(v.th, 0) + " K</tspan>", "start"));
      out.push('<line class="alt" stroke-dasharray="5 3" x1="' + f(px(A, 640)) + '" y1="' + f(py(A, 4.5)) + '" x2="' +
        f(px(A, 800)) + '" y2="' + f(py(A, 4.5)) + '"/>',
        tx("num", px(A, 820), py(A, 4.5) + 3.5, it("Θ") + '<tspan class="sub" dy="3">E</tspan><tspan dy="-3"> = ' +
          "1325 K</tspan>", "start"));
      out = out.concat(frame(B, [-1, -0.5, 0, 0.5, 1, 1.5], function (q) { return t.num(q, q % 1 ? 1 : 0); },
        it("T") + " (K)", it("C") + " − " + it("C") + '<tspan class="sub" dy="3">fit</tspan>'));
      out.push(ln("muted", B.x0, py(B, 0), B.x1, py(B, 0)));
      PTS.forEach(function (p) {
        var r = p[1] - R3 * einstein(v.th / p[0]), x = px(B, p[0]), y;
        if (r > B.y1 || r < B.y0) {
          y = py(B, r > B.y1 ? B.y1 : B.y0);
          var s = r > B.y1 ? 1 : -1;
          out.push('<polygon class="dot-a" points="' + f(x) + "," + f(y) + " " + f(x - 3.5) + "," + f(y + 6 * s) + " " +
            f(x + 3.5) + "," + f(y + 6 * s) + '"/>');
        } else {
          out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(py(B, r)) + '" r="2.4"/>');
        }
      });
      return out.join("");
    },
  };
})());
