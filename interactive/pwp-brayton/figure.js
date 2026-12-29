/* B2, chapter 4, fig:pwp-brayton-eta. The efficiency of a gas turbine against its pressure ratio r_p, as in
   figs/B2/b2-04-brayton-eta.py, with air at T_1 = 288.15 K and gamma = 1.4. The black curve is the ideal cycle,
   1 - r_p^(-(gamma - 1)/gamma) (eq:pwp-brayton); it does not depend on the hottest temperature. The red curve has a
   compressor that needs 1/(1 - loss) of its ideal work and a turbine that gives (1 - loss) of its ideal work, with
   gas at T_3, as in brayton() of figs/B2/_b2_04.py. The reader sets r_p, T_3 and the loss of each machine. The dot
   is the OGT5-4000F, a ratio of 20.1 and an efficiency of 0.41 (refs/omterra2026ogt5). At the start, a ratio of 20,
   1644 K and a loss of 10 percent, the efficiency is 0.453 against 0.575 for the ideal cycle, and the exhaust
   leaves at 793 K (Section 3). Where the compressor needs all the work of the turbine or more, the readout gives an
   efficiency of 0. */
phbFigure("pwp-brayton", (function () {
  var T1 = 288.15, EXP = 0.4 / 1.4, RMAX = 40, YMAX = 0.8;
  var W = 360, H = 230, X0 = 46, X1 = 340, YB = 195, YT = 26;
  var TXT = { en: ["ideal", "with losses"], vi: ["lí tưởng", "có tổn hao"] };
  function PX(r) { return X0 + (X1 - X0) * r / RMAX; }
  function PY(y) { return YB - (YB - YT) * y / YMAX; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function path(c, pts) {
    var s = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + c + '" points="' + s + '"/>';
  }
  function dot(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>';
  }
  /* The temperatures after the compressor and the turbine, and the efficiency, of a cycle with the ratio r, the
     hottest gas t3 and machines that each lose the share e. */
  function cycle(r, t3, e) {
    var k = Math.pow(r, EXP), t2 = T1 * (1 + (k - 1) / (1 - e)), t4 = t3 * (1 - (1 - e) * (1 - 1 / k));
    return { t2: t2, t4: t4, eta: ((t3 - t4) - (t2 - T1)) / (t3 - t2), back: (t2 - T1) / (t3 - t4) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = cycle(v.r, v.t3, v.loss / 100);
      return { ideal: 1 - Math.pow(v.r, -EXP), eta: Math.max(c.eta, 0), back: c.back, t4: c.t4,
               say: c.eta <= 0 ? "nowork" : v.loss === 0 ? "ideal" : "lossy" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, r, pi = [], pl = [], runs = [], rb = 1, yb = -1;
      var L = t.lang === "vi" ? "vi" : "en", e = v.loss / 100;
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", X0 - 3, PY(0.2 * k), X0, PY(0.2 * k)));
        out.push(tx("num", X0 - 6, PY(0.2 * k) + 3.5, t.num(0.2 * k, 1), "end"));
      }
      for (k = 0; k <= RMAX; k += 10) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      /* The curve with losses is cut where its efficiency falls below 0. */
      for (r = 1; r <= RMAX + 1e-9; r += 0.25) {
        pi.push([PX(r), PY(1 - Math.pow(r, -EXP))]);
        var y = cycle(r, v.t3, e).eta;
        if (y > yb) { yb = y; rb = r; }
        if (y >= 0) pl.push([PX(r), PY(y)]);
        else if (pl.length) { runs.push(pl); pl = []; }
      }
      if (pl.length) runs.push(pl);
      out.push(ln("ref", PX(v.r), YB, PX(v.r), YT));
      out.push(path("line", pi));
      runs.forEach(function (p) { if (p.length > 1) out.push(path("path", p)); });
      /* The name of the OGT5-4000F goes below its dot, or above it where the curve with losses passes below. */
      var cy = PY(cycle(14, v.t3, e).eta), ya = PY(0.41) - 6, yu = PY(0.41) + 13;
      out.push(dot("dot", PX(20.1), PY(0.41), 3));
      out.push(tx("lab", PX(20.1) - 5, Math.abs(yu - 4 - cy) >= Math.abs(ya - 4 - cy) ? yu : ya, "OGT5-4000F", "end"));
      out.push(dot("dot", PX(v.r), PY(m.ideal), 3));
      if (m.say !== "nowork") out.push(dot("dot-a", PX(v.r), PY(m.eta), 3.5));
      /* The name of the curve with losses sits under it: under the arch when it peaks below a ratio of 20, else
         under the curve at a ratio of 32. */
      var rl = rb < 20 ? Math.max(rb, 7) : 32, yl = rb < 20 ? PY(yb / 2) + 4 : PY(cycle(32, v.t3, e).eta) + 15;
      out.push(tx("lab", PX(30), PY(1 - Math.pow(30, -EXP)) - 7, TXT[L][0]));
      if (v.loss > 0 && yb > 0.1) out.push(tx("lab", PX(rl), yl, TXT[L][1]));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 12, '<tspan class="it">η</tspan>', "start"));
      out.push(tx("lab", X1, YB + 28, '<tspan class="it">r</tspan><tspan class="sub" dy="3">p</tspan>', "end"));
      return out.join("");
    },
  };
})());
