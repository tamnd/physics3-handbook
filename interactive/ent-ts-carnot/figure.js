/* T1, chapter 8, fig:ent-ts-carnot. The Carnot cycle of fig:eng-carnot-pv on the T-S diagram. The width of the
   rectangle is Delta S = n R ln(V_B/V_A), with n = 0.09622 mol (400 kPa and 1.0 L at 500 K) and V_A = 1.0 L; the
   entropy counts from A. Q_h = T_h Delta S is the area under AB down to 0 K, Q_c = T_c Delta S the pale area under DC,
   and the work is the coloured rectangle between them. The axes stay fixed, 0 to 700 K and 0 to 1.0 J/K, so that a
   change of an area can be seen. At the start values, 500 K, 300 K and 2.0 L, the picture is the still one,
   figs/T1/t1-08-ts-carnot.py: 0.555 J/K, 277.3 J, 166.4 J and 110.9 J. */
phbFigure("ent-ts-carnot", (function () {
  var NR = 400 * 1.0 / 500, VA = 1.0;
  var W = 380, H = 232, GX0 = 46, GX1 = 330, YB = 200, YT = 38, THI = 700, SHI = 1.0;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function box(c, x0, y0, x1, y1) {
    return '<rect class="' + c + '" x="' + f(x0) + '" y="' + f(y0) + '" width="' + f(x1 - x0) + '" height="' + f(y1 - y0) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(s) { return GX0 + (GX1 - GX0) * s / SHI; }
  function Y(k) { return YB - (YB - YT) * k / THI; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ds = NR * Math.log(v.vb / VA), eta = 1 - v.tc / v.th, say;
      if (eta < 0.25) say = "flat";
      else if (eta <= 0.65) say = "middle";
      else say = "tall";
      return { ds: ds, qh: v.th * ds, qc: v.tc * ds, w: (v.th - v.tc) * ds, eta: eta, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var x0 = X(0), x1 = X(m.ds), yh = Y(v.th), yc = Y(v.tc), mid = (x0 + x1) / 2, wide = x1 - x0 > 95;
      out.push(box("fill-grid", x0, yc, x1, YB), box("fill-soft", x0, yh, x1, yc));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", X(k / 5), YB, X(k / 5), YB + 4), tx("num", X(k / 5), YB + 15, t.num(k / 5, 1)));
      }
      for (k = 0; k <= 700; k += 100) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(ln("muted", x1, yc, x1, YB));
      out.push(ln("axis", GX0, YB, GX1 + 8, YB), ln("axis", GX0, YB, GX0, YT - 8));
      out.push(tx("lab", GX0 - 6, YT - 23, it("T") + " (K)", "start"), tx("lab", GX1 + 8, YB + 28, it("S") + " (J/K)", "end"));
      out.push('<polygon class="path" points="' + [[x0, yh], [x1, yh], [x1, yc], [x0, yc]].map(function (p) {
        return f(p[0]) + "," + f(p[1]);
      }).join(" ") + '"/>');
      out.push(circ("dot-a", x0, yh, 3), circ("dot-a", x1, yh, 3), circ("dot-a", x1, yc, 3), circ("dot-a", x0, yc, 3));
      out.push(tx("lab", x0 + 5, yh - 5, "A", "start"), tx("lab", x1 + 5, yh - 5, "B", "start"),
        tx("lab", x1 + 5, yc + 13, "C", "start"), tx("lab", x0 + 5, yc + 13, "D", "start"));
      // a narrow or a flat rectangle has no room for its label, which then stands at the right of it
      var lx = wide ? mid : x1 + 22, an = wide ? "middle" : "start", inside = wide && yc - yh > 22;
      out.push(tx("lab a", inside ? mid : x1 + 22, (yh + yc) / 2 + 4, it("W") + " = " + t.num(m.w, 0) + " J", inside ? "middle" : "start"));
      out.push(tx("lab", lx, (yc + YB) / 2 + 4, it("Q") + '<tspan dy="3" font-size="8">c</tspan><tspan dy="-3">&#160;= ' +
        t.num(m.qc, 0) + " J</tspan>", an));
      return out.join("");
    },
  };
})());
