/* E1, chapter 4, fig:pot-assemble. Three charges brought in from far away, one at a time, to the corners of an
   equilateral triangle with the side a = 10 cm: q1 = q2 = +2.0 nC and the third charge q3 set by the reader. The work
   to bring each charge is its charge times the potential of the charges already there: W1 = 0, W2 = k q1 q2/a,
   W3 = k q3 (q1 + q2)/a, with k = 1/(4 pi eps0) as in figs/E1/_e1_04.py. Their sum U is the energy of the set. At
   q3 = -2.0 nC it is the still picture, figs/E1/e1-04-assemble.py: +0.36, -0.72 and -0.36 uJ. */
phbFigure("assemble-charges", (function () {
  var K = 1 / (4 * Math.PI * 8.8541878188e-12), Q = 2.0e-9, A = 0.10;
  var VB = [-0.8, 2.2, -0.75, 1.85], SC = 46, PX = [6, 154, 302], PY = 4, W = 446, H = 150;
  var P1 = [0, 0], P2 = [1.4, 0], P3 = [0.7, 1.4 * Math.sqrt(3) / 2];

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, rest) {
    return '<tspan class="sub" dy="3">' + s + "</tspan>" + (rest ? '<tspan dy="-3" dx="3">' + rest + "</tspan>" : "");
  }
  function signed(x, t) {
    if (Math.abs(x) < 5e-3) return "0";
    return (x > 0 ? "+" : "−") + t.num(Math.abs(x), 2) + " µJ";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q3 = v.q3 * 1e-9, w2 = K * Q * Q / A * 1e6, w3 = K * q3 * 2 * Q / A * 1e6, u = w2 + w3;
      return { q3: v.q3, W1: 0, W2: w2, W3: w3, U: u, say: Math.abs(u) < 1e-12 ? "zero" : (u < 0 ? "bound" : "free") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var steps = [[[[1, P1]], P1, [-0.6, 1.0], m.W1], [[[1, P1], [1, P2]], P2, [2.0, 1.0], m.W2],
        [[[1, P1], [1, P2], [v.q3 / 2, P3]], P3, [1.75, 1.75], m.W3]];
      steps.forEach(function (s, k) {
        var ox = PX[k];
        function X(x) { return ox + (x - VB[0]) * SC; }
        function Y(y) { return PY + (VB[3] - y) * SC; }
        [[P1, P2], [P2, P3], [P3, P1]].forEach(function (e) {
          out.push('<line class="muted" stroke-dasharray="1 2.5" x1="' + f(X(e[0][0])) + '" y1="' + f(Y(e[0][1])) +
            '" x2="' + f(X(e[1][0])) + '" y2="' + f(Y(e[1][1])) + '"/>');
        });
        // the path of the new charge from far away, dashed, stopping short of its circle
        var far = s[2], pn = s[1], dx = pn[0] - far[0], dy = pn[1] - far[1], d = Math.hypot(dx, dy);
        var ex = far[0] + dx * (1 - 0.17 / d), ey = far[1] + dy * (1 - 0.17 / d), ux = dx / d, uy = -dy / d;
        var hx = X(ex), hy = Y(ey);
        out.push('<line class="path" stroke-dasharray="4 3" x1="' + f(X(far[0])) + '" y1="' + f(Y(far[1])) + '" x2="' +
          f(hx - 6 * ux) + '" y2="' + f(hy - 6 * uy) + '"/>');
        out.push('<polygon class="fill-a" points="' + f(hx) + "," + f(hy) + " " + f(hx - 8 * ux - 3.2 * uy) + "," +
          f(hy - 8 * uy + 3.2 * ux) + " " + f(hx - 8 * ux + 3.2 * uy) + "," + f(hy - 8 * uy - 3.2 * ux) + '"/>');
        s[0].forEach(function (c, i) {
          var x = X(c[1][0]), y = Y(c[1][1]), r = 0.12 * SC;
          if (c[0] > 0) {
            out.push('<circle class="soft" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>');
            out.push('<path class="soft" d="M' + f(x - 3.2) + " " + f(y) + "h6.4M" + f(x) + " " + f(y - 3.2) + 'v6.4"/>');
          } else if (c[0] < 0) {
            out.push('<circle class="ground" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>');
            out.push('<path class="axis" d="M' + f(x - 3.2) + " " + f(y) + 'h6.4"/>');
          } else {
            out.push('<circle class="muted" stroke-dasharray="2 2" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>');
          }
          var name = it("q") + sub(String(i + 1));
          if (i < 2) out.push(tx("lab", x, y + r + 12, name));
          else out.push(tx("lab", x - r - 5, y + 4, name, "end"));
        });
        out.push(tx(k === 2 ? "lab a" : "lab", X(0.7), Y(0) + 35, it("W") + sub(String(k + 1), "= " + signed(s[3], t))));
        out.push(tx("num", X(0.7), H - 4, "(" + "abc"[k] + ") " + (vi ? "đưa " : "bring ") + it("q") + sub(String(k + 1), vi ? "vào" : "")));
      });
      return out.join("");
    },
  };
})());
