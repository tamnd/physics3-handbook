/* B1, chapter 4, fig:bdy-pendulum-walk. The upside down pendulum of figs/B1/b1-04-pendulum-walk.py and
   der:bdy-walk-limit: the stance leg of length L at 18 degrees from the vertical, the hip on a dashed arc about the
   foot, a trailing leg, the arrow v along the arc, the arrow v^2/L toward the foot and the arrow g down. Fr = v^2/(g L)
   (eq:bdy-froude), v_max = sqrt(g L) (eq:bdy-walk-limit), and the speed at Fr = 0.5 where people change to a run
   [kram1997]. Left, the leg at 140 px for each metre and the two accelerations at 4.9 px for each m/s^2, so that at
   the start the arrow g is about 0.4 L long as in the still picture; an arrow v^2/L longer than the leg stops at the foot.
   Right, Fr against v for the leg and the gravity that the reader sets, with a dot at v. */
phbFigure("bdy-walk-run", (function () {
  var W = 360, H = 210, TH = 18 * Math.PI / 180, KL = 140, KA = 4.9, KV = 15;
  var FX = 95, FY = 178;                                   // the foot
  var X0 = 232, X1 = 350, V1 = 3.5, YB = 178, YT = 24, F1 = 2;   // the plot of Fr against v
  function PX(u) { return X0 + (X1 - X0) * u / V1; }
  function PY(fr) { return YB - (YB - YT) * fr / F1; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  var V = '<tspan class="it">v</tspan>', G = '<tspan class="it">g</tspan>', LL = '<tspan class="it">L</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vmax = Math.sqrt(v.g * v.L), fr = v.v * v.v / (v.g * v.L);
      return { ac: v.v * v.v / v.L, fr: fr, vmax: vmax, vrun: Math.sqrt(0.5 * v.g * v.L),
        pct: Math.round(100 * v.v / vmax), say: fr <= 0.5 ? "walk" : fr <= 1 ? "fast" : "run" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s;
      var R = KL * v.L, sn = Math.sin(TH), cs = Math.cos(TH), hx = FX + R * sn, hy = FY - R * cs;
      // the left panel: ground, arc, legs, arrows
      out.push('<rect class="ground" x="10" y="' + FY + '" width="172" height="5"/>');
      var a0 = (90 - 30) * Math.PI / 180, a1 = (90 + 30) * Math.PI / 180, pts = [];
      for (k = 0; k <= 40; k++) {
        s = a0 + (a1 - a0) * k / 40;
        pts.push(f(FX + R * Math.cos(s)) + "," + f(FY - R * Math.sin(s)));
      }
      out.push('<polyline class="ref" points="' + pts.join(" ") + '"/>');
      out.push(ln("muted", hx, hy, hx - 0.95 * R * Math.sin(1.4 * TH), hy + 0.95 * R * Math.cos(1.4 * TH)));
      out.push(ln("line", FX, FY, hx, hy));
      out.push(tx("lab", FX + 0.3 * (hx - FX) + 6, FY + 0.3 * (hy - FY) + 4, LL, "start"));
      var la = Math.min(KA * m.ac, R - 4), lg = KA * v.g, lv = KV * v.v;
      var ox = -5 * cs, oy = -5 * sn;                       // the arrow v^2/L sits 5 px beside the leg
      if (la > 1) out.push(arrow("force", hx + ox, hy + oy, hx + ox - la * sn, hy + oy + la * cs));
      out.push(tx("lab a", hx - 0.24 * R, hy + 0.28 * R + 4, V + '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">/</tspan>' + LL, "end"));
      out.push(arrow("vel", hx + 8, hy, hx + 8, hy + lg));
      out.push(tx("lab", hx + 13, hy + Math.max(lg, 14) - 2, G, "start"));
      out.push(arrow("vel", hx, hy, hx + lv * cs, hy + lv * sn));
      out.push(tx("lab", hx + lv * cs, hy + lv * sn - 7, V, "middle"));
      out.push('<circle class="dot" cx="' + f(hx) + '" cy="' + f(hy) + '" r="3.2"/>');
      out.push('<circle class="dot" cx="' + f(FX) + '" cy="' + f(FY) + '" r="2.4"/>');
      // the right panel: Fr against v
      for (k = 1; k <= 4; k++) if (k !== 2) out.push(ln("grid", X0, PY(0.5 * k), X1, PY(0.5 * k)));
      out.push(ln("ref", X0, PY(1), X1, PY(1)));
      for (k = 0; k <= 4; k++) out.push(tx("num", X0 - 4, PY(0.5 * k) + 3.5, t.num(0.5 * k, k % 2 ? 1 : 0), "end"));
      for (k = 0; k <= 3; k++) out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 13, String(k)));
      var um = Math.min(V1, Math.sqrt(F1 * v.g * v.L)), cp = [];
      for (k = 0; k <= 60; k++) { s = um * k / 60; cp.push(f(PX(s)) + "," + f(PY(s * s / (v.g * v.L)))); }
      out.push('<polyline class="path" points="' + cp.join(" ") + '"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      if (m.fr <= F1) out.push('<circle class="dot-a" cx="' + f(PX(v.v)) + '" cy="' + f(PY(m.fr)) + '" r="3.5"/>');
      else out.push(arrow("force", PX(v.v), YT + 12, PX(v.v), YT - 2));
      out.push(tx("lab", X0 + 5, YT - 6, "Fr", "start"));
      out.push(tx("lab", X1, H - 4, V + " (m/s)", "end"));
      return out.join("");
    },
  };
})());
