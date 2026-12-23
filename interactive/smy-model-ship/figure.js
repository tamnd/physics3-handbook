/* F1, chapter 6, fig:smy-model-speeds. The speed of a model over the speed of its body against the scale factor
   lambda, on log-log axes as figs/F1/f1-06-model-speeds.py: lambda from 1 to 100 and v_m/v from 0.05 to 200, the
   line of the same Re in the same fluid, v_m/v = lambda (accent), and the line of the same Fr, v_m/v = lambda^(-1/2)
   (ink), with the dots at the scale factor 50 of the model of the ship. The reader sets lambda. On the left the ship,
   300 m long, and its model, 300/lambda m long, are drawn to one scale, 1 px for 3 m, each with an arrow of its
   speed for the same Fr, 3 px for 1 m/s. On the graph a ring moves along each line. The model is that of the text
   (sec Two conditions that cannot both hold, figs/F1/_f1_06.py): the ship at 12 m/s in sea water, nu = 1.19e-6
   m^2/s, and the model in fresh water, nu_m = 1.004e-6 m^2/s. It gives the speed of the model for the same Fr,
   12/sqrt(lambda), and for the same Re, 12 lambda nu_m/nu, their ratio, which is also the ratio of the Re of the
   ship to the Re of the model at the same Fr, and the factor lambda^(3/2) by which nu must be smaller for both. At
   the start value, 50, the graph is the still picture with the rings on the dots. */
phbFigure("smy-model-ship", (function () {
  var W = 340, H = 236, PX0 = 176, PX1 = 330, PYT = 26, PYB = 198;
  var SHIP_L = 300, SHIP_V = 12, NU_SEA = 1.19e-6, NU_W = 1.004e-6, LAM = 50;
  var XA = 0, XB = 2, YA = Math.log(0.05) / Math.LN10, YB = Math.log(200) / Math.LN10;
  var HX = 14, SCALE = 1 / 3, VPX = 3;

  function lg(x) { return Math.log(x) / Math.LN10; }
  function f(x) { return Number(x).toFixed(2); }
  function X(l) { return PX0 + (PX1 - PX0) * (lg(l) - XA) / (XB - XA); }
  function Y(r) { return PYB - (PYB - PYT) * (lg(r) - YA) / (YB - YA); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function circle(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.abs(x2 - x1), u = x2 > x1 ? 1 : -1, h = Math.min(5, n), w = 2.6, bx = x2 - u * h;
    return ln(c, x1, y1, bx, y2) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx) +
      "," + f(y2 - w) + " " + f(bx) + "," + f(y2 + w) + '"/>';
  }
  // a hull seen from the side, of length a px, with its bow on the right and its waterline at y
  function hull(x, y, a) {
    var d = 0.1 * a;
    return '<polygon class="body" points="' + [[x, y - 0.6 * d], [x + a, y - 0.9 * d], [x + 0.9 * a, y + d],
      [x + 0.06 * a, y + d]].map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = v.lam, vF = SHIP_V / Math.sqrt(l), vR = SHIP_V * l * NU_W / NU_SEA;
      return { vF: vF, vR: vR, gap: vR / vF, nuX: Math.pow(l, 1.5), Lm: SHIP_L / l,
        say: l === 1 ? "one" : "apart" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the ship and its model, to one scale, with the speeds of the same Fr
      var a = SHIP_L * SCALE, ys = 74, ym = 160;
      out.push(ln("muted", HX - 4, ys, HX + a + 8, ys), ln("muted", HX - 4, ym, HX + a + 8, ym));
      out.push(hull(HX, ys, a), hull(HX, ym, Math.max(a / v.lam, 1.2)));
      out.push(arrow("vel", HX + a + 4, ys - 18, HX + a + 4 + SHIP_V * VPX, ys - 18));
      out.push(arrow("force", HX + a / v.lam + 4, ym - 14, HX + a / v.lam + 4 + m.vF * VPX, ym - 14));
      out.push(tx("lab", HX, ys - 26, en ? "ship, 300 m, 12 m/s" : "tàu, 300 m, 12 m/s", "start"));
      out.push(tx("lab", HX, ym - 30, (en ? "model, " : "mô hình, ") + t.num(m.Lm, m.Lm < 10 ? 1 : 0) + " m, " +
        t.num(m.vF, 2) + " m/s", "start"));
      out.push(tx("num", HX, ym + 26, en ? "arrows: the same Fr" : "mũi tên: cùng Fr", "start"));
      // the graph, as the still
      [1, 10, 100].forEach(function (l) {
        out.push(ln("grid", X(l), PYT, X(l), PYB), tx("num", X(l), PYB + 14, t.num(l, 0)));
      });
      [0.1, 1, 10, 100].forEach(function (r) {
        out.push(ln("grid", PX0, Y(r), PX1, Y(r)), tx("num", PX0 - 4, Y(r) + 3.5, t.num(r, r < 1 ? 1 : 0), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 9, it("v") + sub("m", "/" + it("v")), "start"));
      out.push(tx("lab", PX1, PYB + 30, '<tspan class="it">λ</tspan>', "end"));
      out.push(ln("path", X(1), Y(1), X(100), Y(100), ' style="stroke-width:1.2"'));
      out.push(ln("line", X(1), Y(1), X(100), Y(0.1), ' style="stroke-width:1.2"'));
      out.push(tx("lab a", X(10) - 4, Y(10) - 6, en ? "same Re" : "cùng Re", "end"));
      out.push(tx("lab", X(10) - 4, Y(Math.pow(10, -0.5)) + 14, en ? "same Fr" : "cùng Fr", "end"));
      out.push(circle("dot", X(LAM), Y(LAM), 2.6), circle("dot", X(LAM), Y(Math.pow(LAM, -0.5)), 2.6));
      // the scale factor of the reader on the two lines
      var dots = ' stroke-dasharray="1.2 2.4" stroke-linecap="round"';
      out.push(ln("muted", X(v.lam), Y(Math.pow(v.lam, -0.5)), X(v.lam), Y(v.lam), dots));
      out.push('<circle class="path" cx="' + f(X(v.lam)) + '" cy="' + f(Y(v.lam)) + '" r="4.5"/>');
      out.push('<circle class="path" cx="' + f(X(v.lam)) + '" cy="' + f(Y(Math.pow(v.lam, -0.5))) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
