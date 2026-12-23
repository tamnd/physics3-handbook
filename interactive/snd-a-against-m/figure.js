/* S14, chapter 7, fig:snd-a-against-m (sec:snd-pull-and-response). Part B of the class experiment: the pull F on a
   cart of mass m gives it the acceleration a = F/m. (a) The acceleration against the mass, 0 to 1.6 kg: the accent
   curve a = F/m and the accent point at the chosen mass. The light rectangle from the origin to the point has the
   area m a = F, the same for every point on the curve. (b) The acceleration against 1/m, 0 to 2.2 per kilogram: the
   accent line a = F (1/m) through the origin, with the slope F, and the same point. The ink dots with error bars of
   0.02 m/s^2 are the simulated class readings of the still figs/S14/s14-07-a-against-m.py (B_MASSES and B_A of
   _s14_07a.py), taken with a pull close to 0.40 N, so they stay where they are when the reader changes the pull.
   The axes are those of the still. */
phbFigure("snd-a-against-m", (function () {
  var W = 600, H = 290, TOL = 1e-9, YT = 30, YB = 240, PW = 210, PA = [60, 360], XM = [1.6, 2.2];
  var MS = [0.50, 0.75, 1.00, 1.25, 1.50], AS = [0.80, 0.52, 0.40, 0.33, 0.26], ERR = 0.02;
  var THIN = ' style="stroke-width:1"';
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function path(c, p) { return '<polyline class="' + c + '" points="' + pts(p) + '"/>'; }
  function poly(c, p) { return '<polygon class="' + c + '" points="' + pts(p) + '"/>'; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(i, q) { return PA[i] + q * PW / XM[i]; }
  function Y(a) { return YB - a * (YB - YT); }
  function near(x, y) { return Math.abs(x - y) < 1e-6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.F / v.m, say;
      if (Math.abs(v.F - 0.4) > 0.05 - 1e-6) say = "apart";
      else if (near(v.m, 0.5)) say = "base";
      else if (near(v.m, 1)) say = "double";
      else if (near(v.m, 1.5)) say = "triple";
      else say = "other";
      return { a: a, invm: 1 / v.m, ma: v.m * a, pull: v.F, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var F = v.F, M = v.m, A = m.a, i, k, q;
      var xt = [[0, 0.5, 1, 1.5], [0, 0.5, 1, 1.5, 2]];
      var xn = [it("m") + " (kg)", "1/" + it("m") + " (1/kg)"];
      // the two frames, with the axes of the still
      for (i = 0; i < 2; i++) {
        for (k = 0; k < xt[i].length; k++) {
          q = xt[i][k];
          out.push(ln("grid", X(i, q), YT, X(i, q), YB));
          out.push(tx("num", X(i, q), YB + 14, t.num(q, q ? 1 : 0), "middle"));
        }
        for (k = 0; k <= 5; k++) {
          q = k / 5;
          out.push(ln("grid", PA[i], Y(q), PA[i] + PW, Y(q)));
          out.push(tx("num", PA[i] - 5, Y(q) + 3.5, t.num(q, q ? 1 : 0), "end"));
        }
        out.push(ln("axis", PA[i], YT - 6, PA[i], YB), ln("axis", PA[i], YB, PA[i] + PW + 6, YB));
        out.push(tx("lab", PA[i] + PW / 2, YB + 32, xn[i], "middle"));
        out.push(tx("lab", PA[i], YT - 12, it("a") + " (m/s²)", "middle"));
        out.push(tx("lab", PA[i] - 50, YT - 12, i ? "(b)" : "(a)"));
      }
      // (a) the rectangle m a under the point, the curve a = F/m and the guides
      var xa = X(0, M), ya = Y(A);
      out.push(poly("fill-soft", [[X(0, 0), YB], [xa, YB], [xa, ya], [X(0, 0), ya]]));
      var cv = [], lo = Math.max(F, 0.02);
      for (k = 0; k <= 160; k++) { q = lo + (XM[0] - lo) * k / 160; cv.push([X(0, q), Y(F / q)]); }
      out.push(path("path", cv));
      out.push(ln("ref", xa, ya, xa, YB), ln("ref", X(0, 0), ya, xa, ya));
      if (xa - X(0, 0) > 64 && YB - ya > 18)
        out.push(tx("lab", (xa + X(0, 0)) / 2, (ya + YB) / 2 + 4, it("m") + " " + it("a") + " = " + t.num(m.ma, 2),
          "middle"));
      // (b) the line a = F (1/m) through the origin, and the same point
      var xe = Math.min(XM[1] - 0.05, 1 / F), xb = X(1, 1 / M);
      out.push(ln("path", X(1, 0), Y(0), X(1, xe), Y(F * xe)));
      out.push(ln("ref", xb, ya, xb, YB), ln("ref", X(1, 0), ya, xb, ya));
      out.push(tx("lab a", X(1, 0) + 8, YT + 14, (vi ? "độ dốc = " : "slope = ") + it("F")));
      // the class readings in both panels, with their error bars
      for (i = 0; i < 2; i++) for (k = 0; k < MS.length; k++) {
        var x = X(i, i ? 1 / MS[k] : MS[k]), y1 = Y(AS[k] + ERR), y2 = Y(AS[k] - ERR);
        out.push(ln("line", x, y1, x, y2, THIN), ln("line", x - 3, y1, x + 3, y1, THIN), ln("line", x - 3, y2, x + 3, y2, THIN));
        out.push(circ("dot", x, Y(AS[k]), 2.4));
      }
      out.push(circ("dot-a", xa, ya, 4), circ("dot-a", xb, ya, 4));
      // the key to the dots
      out.push(circ("dot", 175, YT + 10, 2.4));
      out.push(tx("lab", 182, YT + 14, (vi ? "số đo của lớp, " : "class data, ") + it("F") + " ≈ " + t.num(0.4, 2) + " N"));
      return out.join("");
    }
  };
})());
