/* B1, chapter 2, fig:jmp-fosbury. The Fosbury flop in the uniform arc model of figs/B1/b1-02-fosbury.py: a body of
   length l = 1.8 m bent into an arc of a circle through the angle 2 alpha, with the top of the arc over the bar. The
   arc has the radius R = l/(2 alpha), and its centre of mass is delta = R (1 - sin(alpha)/alpha) below the top of the
   arc (eq:jmp-arc-gap). The reader sets alpha and the height of the back above the bar. The readout gives delta and
   the height of the centre of mass above the bar, the back less delta, negative when it passes below the bar. Left:
   the body over the bar seen end-on, with the head at the right end of the arc; right: delta against alpha. At
   1.0 rad and 8 cm it is the still picture. */
phbFigure("jmp-fosbury", (function () {
  var ELL = 1.8;
  var W = 480, H = 230, BX = 142, BY = 92, S = 150, GY = 214;            // the bar at (BX, BY), S px per metre
  var X0 = 334, X1 = 466, YT = 34, YB = 190, AM = 1.4, DM = 0.2;          // the plot of delta against alpha
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function delta(a) { return ELL / (2 * a) * (1 - Math.sin(a) / a); }
  function PX(a) { return X0 + (X1 - X0) * a / AM; }
  function PY(d) { return YB - (YB - YT) * d / DM; }
  function arrow(x, y1, y2) {   // a vertical dimension line with a head at each end
    var d = y2 > y1 ? 1 : -1, s = [ln("axis", x, y1, x, y2)];
    if (Math.abs(y2 - y1) > 7) {
      s.push('<path class="fill-ink" d="M ' + f(x) + " " + f(y1) + " l -2.5 " + f(5 * d) + " h 5 z\"/>");
      s.push('<path class="fill-ink" d="M ' + f(x) + " " + f(y2) + " l -2.5 " + f(-5 * d) + " h 5 z\"/>");
    }
    return s.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = delta(v.alpha), c = v.back / 100 - d;
      return { delta: d, cm: c, say: c < 0 ? "under" : "over" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var a = v.alpha, R = ELL / (2 * a), top = BY - S * v.back / 100, cy = top + S * m.delta, arc = [];
      // the upright, behind the bar and the body
      var uy = Math.max(BY, cy) + 9;   // the upright starts below the bar and the centre of mass, as in the still
      out.push('<rect class="ground" x="' + f(BX - 2.5) + '" y="' + f(uy) + '" width="5" height="' + f(GY - uy) + '"/>');
      out.push(ln("ground", 8, GY, 306, GY));
      out.push(tx("num", BX + 8, GY - 6, vi ? "cột" : "upright", "start"));
      for (k = -40; k <= 40; k++) {
        var th = a * k / 40;
        arc.push(f(BX + S * R * Math.sin(th)) + "," + f(top + S * R * (1 - Math.cos(th))));
      }
      out.push('<polyline class="path" fill="none" style="stroke-width:3" points="' + arc.join(" ") + '"/>');
      out.push('<circle class="body" cx="' + f(BX + S * R * Math.sin(a)) + '" cy="' + f(top + S * R * (1 - Math.cos(a))) + '" r="' + f(0.08 * S) + '"/>');
      out.push('<circle class="dot" cx="' + f(BX) + '" cy="' + f(BY) + '" r="3.5"/>');
      out.push(ln("ref", BX - 70, top, BX + 70, top));
      // the centre of mass sign: a circle with two black quarters
      var r = 4.5;
      out.push('<circle class="body" style="stroke-width:1" cx="' + f(BX) + '" cy="' + f(cy) + '" r="' + r + '"/>');
      out.push('<path class="fill-ink" d="M ' + f(BX) + " " + f(cy) + " h " + r + " a " + r + " " + r + " 0 0 0 " + (-r) + " " + (-r) + ' z"/>');
      out.push('<path class="fill-ink" d="M ' + f(BX) + " " + f(cy) + " h " + (-r) + " a " + r + " " + r + " 0 0 0 " + r + " " + r + ' z"/>');
      // delta from the top of the arc down to the centre of mass, and the back above the bar
      out.push(ln("muted", BX + 8, cy, BX + 58, cy));
      out.push(arrow(BX + 54, top, cy), tx("lab", BX + 60, (top + cy) / 2 + 4, it("δ"), "start"));
      out.push(ln("muted", BX - 58, BY, BX - 6, BY));
      out.push(arrow(BX - 54, BY, top), tx("lab", BX - 54, top - 6, t.num(v.back, 0) + "\u00a0cm"));

      // the plot of delta against alpha
      for (k = 1; k <= 4; k++) out.push(ln("grid", X0, PY(0.05 * k), X1, PY(0.05 * k)));
      for (k = 0; k <= 4; k += 2) out.push(tx("num", X0 - 4, PY(0.05 * k) + 3.5, k ? t.num(0.05 * k, 1) : "0", "end"));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", PX(0.4 * k), YB, PX(0.4 * k), YB + 3));
        if (k > 0) out.push(tx("num", PX(0.4 * k), YB + 13, t.num(0.4 * k, 1)));   // the 0 of the other axis serves both
      }
      var cur = [];
      for (k = 1; k <= 70; k++) cur.push(f(PX(0.02 * k)) + "," + f(PY(delta(0.02 * k))));
      out.push('<polyline class="path" fill="none" points="' + f(PX(0)) + "," + f(PY(0)) + " " + cur.join(" ") + '"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push('<circle class="dot" cx="' + f(PX(a)) + '" cy="' + f(PY(m.delta)) + '" r="3.5"/>');
      out.push(tx("lab", X0 + 4, YT - 8, it("δ") + " (m)", "start"));
      out.push(tx("lab", X1, YB + 28, it("α") + " (rad)", "end"));
      return out.join("");
    },
  };
})());
