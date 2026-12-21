/* M1, chapter 9, fig:skater-arms. Left, the skater of figs/M1/m1-09-skater-arms.py seen from above (person_top of
   figs/M1/_m1_09.py: a round body of radius 0.28 m, the head, the arms out to the distance r of the hands from the
   axis), facing up, with a curved arrow below her for the angle she turns in 0.1 s. Right, omega = L/I against r
   from 0.40 m to 0.95 m, with L = I omega = 3.5 x 2 pi x 1.5 kg m^2/s as a grey line, and the reader's point. */
phbFigure("skater-arms", (function () {
  var I1 = 3.5, I2 = 1.2, REV = 1.5, RIN = 0.4, ROUT = 0.95, LL = I1 * 2 * Math.PI * REV;
  var W = 360, H = 152, S = 50, CX = 72, CY = 66, RA = 1.25;      // the skater: S px for one metre
  var L = 196, R = 340, T = 18, B = 116;                         // the graph: r from 0.35 to 1.0, omega from 0 to 36
  function X(r) { return L + (R - L) * (r - 0.35) / 0.65; }
  function Y(w) { return B - (B - T) * w / 36; }
  function inertia(r) { return I2 + (I1 - I2) * (r * r - RIN * RIN) / (ROUT * ROUT - RIN * RIN); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(c, x, y, ux, uy, h) {
    var w = 0.55 * h, bx = x - ux * h, by = y - uy * h;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = inertia(v.r), om = LL / i;
      return { i: i, om: om, f: om / (2 * Math.PI), l: i * om,
        say: v.r === ROUT ? "out" : v.r === RIN ? "in" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the skater, facing up: the arms, the body and the head
      [-1, 1].forEach(function (s) {
        out.push(ln("line", CX + s * 0.28 * S, CY, CX + s * v.r * S, CY, ' stroke-width="3" stroke-linecap="round"'));
      });
      out.push('<circle class="ground" cx="' + CX + '" cy="' + CY + '" r="' + f(0.28 * S) + '" stroke-width="1.5"/>');
      out.push('<circle class="body" cx="' + CX + '" cy="' + f(CY - 0.08 * S) + '" r="' + f(0.13 * S) + '"/>');
      // the turn in 0.1 s: an arc below her, counterclockwise seen from above
      var sw = m.om * 0.1, a0 = -Math.PI / 2 - sw / 2, a1 = -Math.PI / 2 + sw / 2, ra = RA * S, n = 40, pts = [];
      for (var k = 0; k <= n; k++) {
        var a = a0 + (a1 - 7 / ra - a0) * k / n;
        pts.push(f(CX + ra * Math.cos(a)) + " " + f(CY - ra * Math.sin(a)));
      }
      out.push('<path class="path" d="M' + pts.join(" L") + '"/>');
      out.push(head("force", CX + ra * Math.cos(a1), CY - ra * Math.sin(a1), -Math.sin(a1), -Math.cos(a1), 7));
      out.push(tx("lab a", CX, CY + ra + 14, it("ω")));
      // the graph
      out.push(ln("axis", L, B, R, B), ln("axis", L, B, L, T - 4));
      [0.4, 0.6, 0.8, 1.0].forEach(function (r) {
        out.push(ln("tick", X(r), B, X(r), B + 3), tx("num", X(r), B + 13, t.num(r, 1)));
      });
      [0, 10, 20, 30].forEach(function (w) {
        out.push(ln("tick", L - 3, Y(w), L, Y(w)), tx("num", L - 5, Y(w) + 3.5, String(w), "end"));
      });
      out.push(tx("lab", (L + R) / 2, B + 29, (vi ? "tay cách trục, " : "hands from the axis, ") +
        it("r") + " (m)"));
      out.push(ln("muted", X(0.35), Y(LL), X(1.0), Y(LL), ' stroke-width="2"'));
      out.push(tx("lab", R, Y(LL) - 5, it("I") + it("ω") + " (kg\u2009m" + '<tspan class="sup" dy="-4">2</tspan>' +
        '<tspan dy="4">/s)</tspan>', "end"));
      var c = [];
      for (var j = 0; j <= 55; j++) { var r = RIN + j / 100; c.push(f(X(r)) + " " + f(Y(LL / inertia(r)))); }
      out.push('<path class="path" d="M' + c.join(" L") + '"/>');
      out.push(tx("lab a", X(0.62), Y(LL / inertia(0.62)) - 11, it("ω") + " (rad/s)", "start"));
      out.push(ln("force", X(v.r), B - 4, X(v.r), B), ln("force", L, Y(m.om), L + 4, Y(m.om)));
      out.push(circ("dot", X(v.r), Y(LL), 2.6), circ("dot-a", X(v.r), Y(m.om), 4));
      return out.join("");
    },
  };
})());
