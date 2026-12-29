/* R1, chapter 10, fig:dop-ives. The experiment of Ives and Stilwell, eq:dop-mean-shift. A source of H-beta,
   lambda_0 = 486.13 nm in its own frame, moves at beta c. The light seen along the motion arrives at
   lambda_f = G (1 - beta) lambda_0 and the light seen against it at lambda_b = G (1 + beta) lambda_0, where
   G = (1 - beta^2)^(-n) is the factor of the slow clock written as Mandelberg and Witten wrote it: n = 1/2 is
   relativity, G = gamma, and n = 0 is a clock that keeps its rate, as in the wave picture with an ether at rest.
   The mean of the two lines is G lambda_0, and its shift from lambda_0 is (G - 1) lambda_0. Above, the three lines
   on a scale of nm; below, the shift of the mean on a scale of pm, a thousand times finer, with the shift of
   relativity as a small dot. The reader sets beta from 0 to 0.01
   and n from 0 to 1. The start is near plate 172 of ex:dop-hbeta: beta = 0.0038 and n = 1/2, a shift of 3.51 pm,
   against 3.45 pm measured. */
phbFigure("dop-ives", (function () {
  var W = 460, H = 300, L0 = 486.13;
  var X0 = 60, X1 = 400, A0 = 480, A1 = 492, P0 = -5, P1 = 50, YT = 110, YB = 205;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function gx(nm) { return X0 + (X1 - X0) * (nm - A0) / (A1 - A0); }
  function px(pm) { return X0 + (X1 - X0) * (pm - P0) / (P1 - P0); }
  var DOTTED = ' stroke-dasharray="1.5 2.5"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, G = Math.pow(1 - b * b, -v.n), g = 1 / Math.sqrt(1 - b * b);
      var say = b < 1e-12 ? "none" : (v.n < 1e-9 ? "keep" :
        (Math.abs(v.n - 0.5) < 1e-9 ? "rel" : (v.n < 0.5 ? "less" : "more")));
      return { lamf: G * (1 - b) * L0, lamb: G * (1 + b) * L0, shift: 1000 * (G - 1) * L0,
               rel: 1000 * (g - 1) * L0, first: b * L0, say: say };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi";
      var n = function (x, d) { return t.num(x, d); };
      var l0 = it("λ") + sub("0");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the spectrum in nm: the forward line, the line at rest and the backward line
      out.push(ln("axis", X0, YT, X1 + 8, YT));
      [480, 482, 484, 486, 488, 490, 492].forEach(function (a) {
        out.push(ln("tick", gx(a), YT, gx(a), YT + 4), tx("num", gx(a), YT + 15, String(a)));
      });
      out.push(tx("lab", X1 + 8, YT + 30, it("λ") + " (nm)", "end"));
      out.push(ln("muted", gx(L0), YT, gx(L0), 38, DOTTED), tx("lab", gx(L0), 30, l0));
      out.push(ln("line", gx(m.lamf), YT, gx(m.lamf), 50), ln("line", gx(m.lamb), YT, gx(m.lamb), 50));
      out.push(tx("lab", gx(m.lamf) - 6, 60, vi ? "phía trước" : "forward", "end"));
      out.push(tx("lab", gx(m.lamb) + 6, 60, vi ? "phía sau" : "backward", "start"));
      // the shift of the mean in pm
      out.push(ln("axis", X0, YB, X1 + 8, YB));
      [0, 10, 20, 30, 40, 50].forEach(function (a) {
        out.push(ln("tick", px(a), YB, px(a), YB + 4), tx("num", px(a), YB + 15, String(a)));
      });
      out.push(tx("lab", X1 + 8, YB + 30, (vi ? "độ dịch của trung bình" : "shift of the mean") + " (pm)", "end"));
      out.push(ln("muted", px(0), YB, px(0), YB - 45));
      out.push(ln("path a", px(m.shift), YB, px(m.shift), YB - 40), dot("dot-a", px(m.shift), YB - 40, 4));
      out.push(dot("dot", px(m.rel), YB, 2.4));
      // the numbers
      var c1 = 20, c2 = 250;
      out.push(tx("lab", c1, 262, it("β") + " = " + n(v.beta, 4) + (vi ? "; " : ", ") + it("n") + " = " + n(v.n, 2), "start"));
      out.push(tx("lab", c2, 262, it("β") + l0 + " = " + n(m.first, 3) + " nm", "start"));
      out.push(tx("lab a", c1, 284, (vi ? "độ dịch của trung bình " : "shift of the mean ") + n(m.shift, 2) + " pm", "start"));
      out.push(tx("lab", c2, 284, (vi ? "theo thuyết tương đối " : "by relativity ") + n(m.rel, 2) + " pm", "start"));
      return out.join("");
    },
  };
})());
