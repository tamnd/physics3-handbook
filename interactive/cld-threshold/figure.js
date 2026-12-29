/* R1, chapter 9, fig:cld-threshold. The energy E_cm in the centre-of-momentum frame against the kinetic energy K of
   each proton beam, both on logarithmic axes, as figs/R1/r1-09-threshold.py, with m_p c^2 = 0.938272 GeV
   [navas2024]. By eq:cld-ecm a collider of two equal beams has E_cm = 2 (K + m_p c^2), and a beam on protons at
   rest has E_cm = sqrt(2 m_p c^2 (K + 2 m_p c^2)). The dashed line is 4 m_p c^2 = 3.753 GeV, the threshold of the
   antiproton: the collider reaches it at K = m_p c^2, the fixed target at K = 6 m_p c^2 = 5.630 GeV. The dots mark
   the Bevatron at 6.2 GeV [chamberlain1955] and the Large Hadron Collider of 2011 [mccauley2017]. The reader sets
   log10(K/GeV); two larger dots mark both machines at that K. Below, E_cm and the part E_cm - 2 m_p c^2 that is free
   for new particles. The start value is K = 10 GeV, the question of chk:cld-thresholds: 4.721 GeV on the target. */
phbFigure("cld-threshold", (function () {
  var W = 460, H = 300, MP = 0.938272;
  var X0 = 60, X1 = 430, LK0 = -1, LK1 = 4, Y0 = 200, YS = 40, TOP = 4.3;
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
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function gx(lk) { return X0 + (X1 - X0) * (lk - LK0) / (LK1 - LK0); }
  function gy(le) { return Y0 - YS * le; }
  function collider(K) { return 2 * (K + MP); }
  function fixed(K) { return Math.sqrt(2 * MP * (K + 2 * MP)); }
  var DASH = ' stroke-dasharray="5 3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var K = Math.pow(10, v.lk), Ec = collider(K), Ef = fixed(K);
      var say = Ec < 4 * MP ? "none" : (Ef < 4 * MP ? "collider" : "both");
      return { K: K, Ecol: Ec, Efix: Ef, freeCol: Ec - 2 * MP, freeFix: Ef - 2 * MP, share: (Ef - 2 * MP) / K, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, lk, vi = t.lang === "vi";
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      var ecm = it("E") + sub("cm"), mp2 = "2" + it("m") + sub("p") + it("c") + sup("2");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the axes, the ticks and the names
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, gy(TOP)));
      ["0.1", "1", "10", "2", "3", "4"].forEach(function (s, i) {
        var x = gx(i - 1), lab = i === 0 ? n(0.1, 1) : (i < 3 ? s : "10" + sup(s));
        out.push(ln("tick", x, Y0, x, Y0 + 4), tx("num", x, Y0 + 15, lab));
      });
      ["1", "10", "2", "3", "4"].forEach(function (s, i) {
        var y = gy(i), lab = i < 2 ? s : "10" + sup(s);
        out.push(ln("tick", X0 - 4, y, X0, y), tx("num", X0 - 7, y + 3.5, lab, "end"));
      });
      out.push(tx("lab", X1, Y0 + 30, it("K") + " (GeV)", "end"), tx("lab", X0 - 4, gy(TOP) - 9, ecm + " (GeV)", "start"));
      // the two machines and the threshold of the antiproton
      var col = [], fix = [];
      for (k = 0; k <= 200; k++) {
        lk = LK0 + (LK1 - LK0) * k / 200;
        col.push([gx(lk), gy(Math.min(TOP, Math.log10(collider(Math.pow(10, lk)))))]);
        fix.push([gx(lk), gy(Math.log10(fixed(Math.pow(10, lk))))]);
      }
      out.push(poly("path a", col), poly("line", fix));
      var yt = gy(Math.log10(4 * MP));
      out.push(ln("muted", X0, yt, X1, yt, DASH), tx("lab", X1 - 2, yt + 15, "4" + it("m") + sub("p") + it("c") + sup("2"), "end"));
      out.push(tx("lab a", gx(1.6) - 4, gy(Math.log10(collider(Math.pow(10, 1.6)))) - 6, vi ? "máy va chạm" : "collider", "end"));
      out.push(tx("lab", gx(2.6) + 4, gy(Math.log10(fixed(Math.pow(10, 2.6)))) + 16, vi ? "bia cố định" : "fixed target", "start"));
      var xb = gx(Math.log10(6.2)), yb = gy(Math.log10(fixed(6.2)));
      out.push(dot("dot", xb, yb, 2.4), tx("lab", xb + 4, yb + 16, "Bevatron", "start"));
      var xl = gx(Math.log10(3500 - MP)), yl = gy(Math.log10(7000));
      out.push(dot("dot-a", xl, yl, 2.4), tx("lab a", xl - 6, yl - 7, vi ? "LHC năm 2011" : "LHC, 2011", "end"));
      // both machines at the kinetic energy of the slider
      out.push(dot("dot-a", gx(v.lk), gy(Math.log10(m.Ecol)), 3.6), dot("dot", gx(v.lk), gy(Math.log10(m.Efix)), 3.6));
      // the numbers
      var c1 = 20, c2 = 250, d = function (x) { return n(x, 2); };
      out.push(tx("lab", c1, 250, it("K") + " = " + d(m.K) + " GeV", "start"));
      out.push(tx("lab", c2, 250, vi ? "dành cho hạt mới:" : "free for new particles:", "start"));
      out.push(tx("lab a", c1, 268, (vi ? "máy va chạm: " : "collider: ") + ecm + " = " + d(m.Ecol) + " GeV", "start"));
      out.push(tx("lab a", c2, 268, ecm + " − " + mp2 + " = " + d(m.freeCol) + " GeV", "start"));
      out.push(tx("lab", c1, 286, (vi ? "bia cố định: " : "fixed target: ") + ecm + " = " + d(m.Efix) + " GeV", "start"));
      out.push(tx("lab", c2, 286, ecm + " − " + mp2 + " = " + d(m.freeFix) + " GeV", "start"));
      return out.join("");
    },
  };
})());
