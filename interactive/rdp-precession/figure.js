/* F7, chapter 1, fig:rdp-regulus-time, moving: the longitude of Regulus in a year that the reader sets, true and by
   Ptolemy's rule, in the model of the still program figs/F7/f7-01-regulus-time.py. The years are in the astronomical
   count (0 is 1 BCE). The true longitude of date is the straight line through 120.37 degrees at 128 BCE (the year
   -127.5) and 124.038 degrees at the epoch AD 137.5 (lon_of_epoch of Regulus in data/F7/almagest-stars, from the
   Bright Star Catalogue and the precession of Capitaine and others 2003). Ptolemy's rule is the dashed line through
   the value of Hipparchus, 90 + 29 5/6 degrees in the year -127, and Ptolemy's own, 122.5 degrees in AD 139 (Halma
   1816, volume 2, page 12): about one degree in a hundred years. The plot has the axes of the still: the years -200
   to 200 and the longitudes 118 to 126 degrees. The year of the slider is the dashed upright line, with an accent
   dot on each line and an accent bar between them. At the start value 139 the dot on the dashed line is Ptolemy's
   mark. */
phbFigure("rdp-precession", (function () {
  var W = 600, H = 300, X0 = 70, X1 = 520, YT = 22, YB = 262;
  var T0 = -127.5, L0 = 120.37, T1 = 137.5, L1 = 124.038;
  var HT = -127, HL = 90 + 29 + 5 / 6, PT = 139, PL = 122.5, SLOPE = (PL - HL) / (PT - HT);

  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return X0 + (t + 200) / 400 * (X1 - X0); }
  function Y(l) { return YB - (l - 118) / 8 * (YB - YT); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, a) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s +
      "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function trueLon(t) { return L0 + (L1 - L0) * (t - T0) / (T1 - T0); }
  function rule(t) { return HL + SLOPE * (t - HT); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lt = trueLon(v.t), lp = rule(v.t);
      return { lt: lt, lp: lp, gap: lp - lt, behind: lt - lp, y: v.t < 1 ? 1 - v.t : v.t, say: v.t < 1 ? "bce" : "ce" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(ln("axis", X0, YB, X1 + 10, YB), ln("axis", X0, YB, X0, YT - 8));
      [[-199, "200 BCE", "200 TCN"], [-99, "100 BCE", "100 TCN"], [1, "AD 1", "năm 1"], [100, "AD 100", "năm 100"],
       [200, "AD 200", "năm 200"]].forEach(function (k) {
        out.push(ln("tick", X(k[0]), YB, X(k[0]), YB + 4), tx("num", X(k[0]), YB + 17, vi ? k[2] : k[1]));
      });
      [118, 120, 122, 124, 126].forEach(function (l) {
        out.push(ln("tick", X0 - 4, Y(l), X0, Y(l)), tx("num", X0 - 7, Y(l) + 4, String(l), "end"));
      });
      out.push(tx("it", X1 + 14, YB + 4, "t", "start"));
      out.push(tx("lab", X0 + 8, YT - 6, '<tspan class="it">λ</tspan> (°)', "start"));
      out.push(ln("line", X(-200), Y(trueLon(-200)), X(200), Y(trueLon(200))));
      out.push(tx("lab", X(150) - 4, Y(trueLon(150)) - 6, vi ? "thực" : "true", "end"));
      out.push(ln("alt", X(-200), Y(rule(-200)), X(200), Y(rule(200))));
      out.push(tx("lab", X(-40) + 4, Y(rule(-40)) + 15, vi ? "1° trong 100 năm" : "1° in 100 years", "start"));
      out.push(ln("ref", X(v.t), YB, X(v.t), YT));
      out.push('<circle class="body" cx="' + f(X(HT)) + '" cy="' + f(Y(HL)) + '" r="3.5"/>',
        tx("lab", X(HT) + 6, Y(HL) + 15, "Hipparchus", "start"));
      out.push('<circle class="body" cx="' + f(X(PT)) + '" cy="' + f(Y(PL)) + '" r="3.5"/>',
        tx("lab", X(PT) + 6, Y(PL) + 15, "Ptolemy", "start"));
      out.push('<line class="path" x1="' + f(X(v.t)) + '" y1="' + f(Y(m.lt)) + '" x2="' + f(X(v.t)) + '" y2="' +
        f(Y(m.lp)) + '"/>');
      out.push(circ("dot-a", X(v.t), Y(m.lt), 3.2), circ("dot-a", X(v.t), Y(m.lp), 3.2));
      var gap = t.num(m.behind, 2) + "°";                 // left of the bar, or under it near the left axis
      if (v.t >= -165) out.push(tx("lab a", X(v.t) - 9, (Y(m.lt) + Y(m.lp)) / 2 + 4, gap, "end"));
      else out.push(tx("lab a", X(v.t), Y(m.lp) + 17, gap));
      return out.join("");
    },
  };
})());
