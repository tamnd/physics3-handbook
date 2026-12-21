/* M1, chapter 10, fig:beam-two-supports. (a) The plank of figs/M1/m1-10-beam-two-supports.py, 4.0 m long, on the
   pins A at 0.50 m and B at 3.00 m, and the person (the stick figure `person` of figs/M1/_m1_10.py, 0.8 m tall as in
   the still picture) at x; past x = 3.50 m the plank and the person are drawn turned about B. (b) F_A and F_B against
   x from 0 to the tipping point, their constant sum dashed, and the points of the reader's x. */
phbFigure("beam-two-supports", (function () {
  var G = 9.81, LP = 4.0, MP = 30.0, M = 60.0, XA = 0.5, XB = 3.0, XTIP = XB + MP / M * (XB - LP / 2);
  var W = 360, H = 150, S = 40, PX = 14, PY = 80, TH = 5, HP = 0.8 * S;   // (a): S px for one metre, the plank top at PY
  var L = 220, R = 346, T = 24, B = 116;                                  // (b): x from 0 to 4 m, F from 0 to 1000 N
  function X(x) { return L + (R - L) * x / 4; }
  function Y(F) { return B - (B - T) * F / 1000; }
  function fa(x) { return (MP * G * (XB - LP / 2) + M * G * (XB - x)) / (XB - XA); }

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
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function arrowh(c, x1, y, x2) {
    var s = x2 > x1 ? 1 : -1;
    return ln(c, x1, y, x2 - 5 * s, y) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y) + " " +
      f(x2 - 5 * s) + "," + f(y - 2.6) + " " + f(x2 - 5 * s) + "," + f(y + 2.6) + '"/>';
  }
  // the stick figure with its feet at (x, y): legs, body, arms down and the head
  function person(x, y) {
    var h = HP, hip = [x, y - 0.5 * h], neck = [x, y - 0.83 * h], w = ' stroke-width="2"';
    return poly("line", [[x - 0.08 * h, y], hip, [x + 0.08 * h, y]], w) + poly("line", [hip, neck], w) +
      poly("line", [[neck[0] - 0.12 * h, neck[1] + 0.3 * h], neck, [neck[0] + 0.12 * h, neck[1] + 0.3 * h]], w) +
      '<circle class="body" cx="' + f(neck[0]) + '" cy="' + f(neck[1] - 0.09 * h) + '" r="' + f(0.08 * h) + '"/>';
  }
  // a pin support with its tip at (x, y) on a hatched base
  function pin(x, y) {
    var s = 7, a = x - 0.7 * s, b = x + 0.7 * s, out = ['<polygon class="ground" points="' + f(x) + "," + f(y) + " " +
      f(a) + "," + f(y + s) + " " + f(b) + "," + f(y + s) + '"/>', ln("axis", a - 3, y + s, b + 3, y + s)];
    for (var k = 0; k < 4; k++) out.push(ln("muted", a - 2 + 4.6 * k, y + s + 4, a + 1 + 4.6 * k, y + s));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = fa(v.x), b = (MP + M) * G - a;
      return { x: v.x, fa: a, fb: b, sum: a + b, fan: -a,
        say: Math.abs(v.x - XTIP) < 1e-9 ? "edge" : v.x > XTIP ? "tips" : "rest" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var tips = v.x > XTIP + 1e-9, bx = PX + S * XB, by = PY + TH;
      out.push(pin(PX + S * XA, PY + TH), pin(bx, PY + TH));
      out.push(tx("lab", PX + S * XA + 12, PY + TH + 11, it("A"), "start"), tx("lab", bx + 12, PY + TH + 11, it("B"), "start"));
      // the plank and the person, turned about B when the plank tips
      out.push(tips ? '<g transform="rotate(6 ' + f(bx) + " " + f(by) + ')">' : "<g>");
      out.push('<rect class="ground" x="' + PX + '" y="' + PY + '" width="' + f(S * LP) + '" height="' + TH + '"/>');
      out.push(person(PX + S * v.x, PY));
      out.push("</g>");
      out.push(tx("lab", Math.max(PX + 30, Math.min(PX + S * LP - 24, PX + S * v.x)), PY - HP - 10,
        it("x") + " = " + t.num(v.x, 2) + "\u2009m"));
      // x: from the left end of the plank to the person
      var dy = PY + 30;
      out.push(ln("ref", PX, PY + TH + 2, PX, dy + 4));
      if (v.x >= 0.2) out.push(arrowh("vel", PX, dy, PX + S * v.x));
      if (v.x >= 0.35) out.push(tx("lab", PX + S * v.x / 2, dy + 13, it("x")));
      // (b) the graph
      out.push(ln("axis", L, B, R + 4, B), ln("axis", L, B, L, T - 6));
      [0, 1, 2, 3, 4].forEach(function (x) { out.push(ln("tick", X(x), B, X(x), B + 3), tx("num", X(x), B + 13, String(x))); });
      [0, 200, 400, 600, 800, 1000].forEach(function (F) {
        out.push(ln("tick", L - 3, Y(F), L, Y(F)));
        if (F % 400 === 0) out.push(tx("num", L - 5, Y(F) + 3.5, String(F), "end"));
      });
      out.push(tx("lab", (L + R) / 2, B + 28, it("x") + " (m)"), tx("lab", L - 4, T - 10, it("F") + " (N)", "end"));
      var tot = (MP + M) * G;
      out.push(ln("ref", X(0), Y(tot), X(4), Y(tot)));
      out.push(tx("lab", X(0.12), Y(tot) - 4, it("F") + sub("A") + " + " + it("F") + sub("B"), "start"));
      out.push(ln("ref", X(XTIP), Y(0), X(XTIP), Y(1000)), tx("lab", X(XTIP), Y(1000) - 4, vi ? "lật" : "tips"));
      out.push(ln("path", X(0), Y(fa(0)), X(XTIP), Y(0)), ln("line", X(0), Y(tot - fa(0)), X(XTIP), Y(tot)));
      var la = Math.abs(v.x - 1.1) < 0.55 ? 2.3 : 1.0, lb = Math.abs(v.x - 1.5) < 0.55 ? 2.7 : 1.4;
      out.push(tx("lab a", X(la) + 4, Y(fa(la)) - 6, it("F") + sub("A"), "start"));
      out.push(tx("lab", X(lb) + 5, Y(tot - fa(lb)) + 14, it("F") + sub("B"), "start"));
      if (!tips) {
        out.push('<circle class="dot" cx="' + f(X(v.x)) + '" cy="' + f(Y(m.fb)) + '" r="3"/>');
        out.push('<circle class="dot-a" cx="' + f(X(v.x)) + '" cy="' + f(Y(m.fa)) + '" r="3.6"/>');
      } else {
        out.push(ln("force", X(v.x), B - 5, X(v.x), B));
      }
      return out.join("");
    },
  };
})());
