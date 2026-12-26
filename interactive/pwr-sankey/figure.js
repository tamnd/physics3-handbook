/* S15, chapter 5, fig:pwr-chain (03-pwr-efficiency.md), the moving version of the still figs/S15/s15-05-chain.py.
   The chain of ex:pwr-chain (CH_* of _s15_05b.py): a coal power station, the power lines and the motor of
   ex:pwr-motor, with the efficiencies 0.42, 0.95 and 0.654 at the start. Three sliders set the three efficiencies in
   percent, each below 100 %. The energy that goes in stays the chemical energy of the coal for one lift in the
   example, E_in = 300 J / 0.95 / 0.42 = 751.88 J. The station sends E1 = eta1 E_in into the lines, the lines pass
   on E2 = eta2 E1 to the motor, and the motor gives the load U_g = eta3 E2; each stage wastes the rest of what it
   takes in, as thermal energy of the surroundings. So eta = eta1 eta2 eta3, and the four ends add up to E_in. The
   drawing is the still with sankey_chain of _s15_05b.py in pixels: 0.133 px for each joule, so the band of the
   coal is 100 px wide at every setting. The top edge of the band stays level, each waste leaves from the bottom of
   the band, bends down about a centre r = W / 4 + 10 px below it (W the width of the band at that stage, as the
   still) and runs down to one level, and each band ends in an arrow head 14 px long whose barbs reach 6 px past
   the band. The three places of the splits are further apart than in the still, so that the widest waste of the
   station (80 % of the band) clears the split of the lines. The colours are those of the page: the chemical energy
   in the soft accent (teal in the still), the electrical energy white (grey in the still), U_g in the grey of the
   ground (blue in the still, as cen-sankey) and the thermal energy hatched in grey (amber in the still). */
phbFigure("pwr-sankey", (function () {
  var EIN = 300 / 0.95 / 0.42, TOL = 1e-9;
  var SW = 560, SH = 262, S = 100 / EIN, X0 = 120, XS = [200, 335, 420], XE = 462, YT = 50, DROP = 75, HEAD = 14,
    BARB = 6;
  var YE = YT + 100 + DROP;
  var WORDS = {
    st: ["power station", "nhà máy điện"],
    ln: ["power lines", "dây tải điện"],
    mo: ["motor", "động cơ"],
    chem: ["chemical energy", "năng lượng hóa học"],
    coal: ["of the coal, ", "của than, "],
    th: ["thermal energy", "nhiệt năng"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, pts, extra) {
    return '<path class="' + c + '" d="M' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" L") +
      ' Z"' + (extra || "") + "/>";
  }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var THIN = ' style="stroke-width:1"';

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var k1 = v.e1 / 100, k2 = v.e2 / 100, k3 = v.e3 / 100;
      var E1 = EIN * k1, E2 = E1 * k2, Eu = E2 * k3, W1 = EIN - E1, W2 = E1 - E2, W3 = E2 - Eu, eta = k1 * k2 * k3;
      return { e1: v.e1, e2: v.e2, e3: v.e3, k1: k1, k2: k2, k3: k3, eta: eta, etap: 100 * eta, Ein: EIN, E1: E1,
        E2: E2, Eu: Eu, W1: W1, W2: W2, W3: W3, sum: W1 + W2 + W3 + Eu, say: W3 > W1 + TOL ? "motor" : "station" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, i, k;
      // an energy to three figures, as the labels of the still: 752 J, 15.8 J
      var J = function (x) { return t.num(x, x >= 99.95 ? 0 : x >= 9.995 ? 1 : 2) + " J"; };
      var keep = [EIN, m.E1, m.E2, m.Eu], loss = [m.W1, m.W2, m.W3];
      var cls = ["soft", "body", "body", "ground"], x = X0, tips = [];
      for (i = 0; i < 3; i++) {
        var w = S * keep[i], wr = S * loss[i], xs = XS[i], yb = YT + w, r = w / 4 + 10;
        // the band of this stage, up to the split
        out.push(poly(cls[i], [[x, YT], [xs, YT], [xs, yb], [x, yb]], THIN));
        // the waste, from the bottom of the band, bent down to the level YE, hatched, with its arrow head
        var xi = xs + r, xo = xs + r + wr, d = "M" + f(xs) + "," + f(yb) + " A" + f(r) + "," + f(r) + " 0 0 1 " +
          f(xi) + "," + f(yb + r) + " L" + f(xi) + "," + f(YE) + " L" + f(xi - BARB) + "," + f(YE) + " L" +
          f(xi + wr / 2) + "," + f(YE + HEAD) + " L" + f(xo + BARB) + "," + f(YE) + " L" + f(xo) + "," + f(YE) +
          " L" + f(xo) + "," + f(yb + r) + " A" + f(r + wr) + "," + f(r + wr) + " 0 0 0 " + f(xs) + "," + f(yb - wr) +
          " Z";
        out.push('<clipPath id="pwr-sankey-th' + i + '"><path d="' + d + '"/></clipPath>');
        out.push('<path class="body" d="' + d + '"' + THIN + "/>");
        var g = ['<g clip-path="url(#pwr-sankey-th' + i + ')">'], span = YE + HEAD - (yb - wr);
        for (k = xs - span; k < xo + BARB; k += 6) g.push(ln("muted", k, YE + HEAD, k + span, yb - wr));
        out.push(g.join("") + "</g>");
        out.push('<path class="body" d="' + d + '" style="stroke-width:1;fill:none"/>');
        tips.push(xi + wr / 2);
        x = xs;
      }
      // the band that is left, U_g of the load, with its arrow head
      var w4 = S * m.Eu, ym = YT + w4 / 2;
      out.push(poly("ground", [[x, YT], [XE, YT], [XE, YT - BARB], [XE + HEAD, ym], [XE, YT + w4 + BARB],
        [XE, YT + w4], [x, YT + w4]]));
      // the names of the three machines and their efficiencies, above the splits
      [[WORDS.st[vi], "1", m.e1, 0], [WORDS.ln[vi], "2", m.e2, 0], [WORDS.mo[vi], "3", m.e3, 1]].forEach(function (q, j) {
        out.push(tx("lab", XS[j], YT - 23, q[0], "middle"));
        out.push(tx("lab", XS[j], YT - 8, sym("\u03b7", q[1]) + " = " + t.num(q[2], q[3]) + " %", "middle"));
      });
      // the energy that comes in, the useful energy that goes out, and the three wastes
      out.push(tx("lab", X0 - 8, YT + 47, WORDS.chem[vi], "end"));
      out.push(tx("lab", X0 - 8, YT + 62, WORDS.coal[vi] + J(m.Ein), "end"));
      out.push(tx("lab", XE + HEAD + 8, ym - 3, sym("U", "g") + " = " + J(m.Eu)));
      out.push(tx("lab", XE + HEAD + 8, ym + 12, "(" + t.num(m.etap, 0) + " %)"));
      loss.forEach(function (e, j) { out.push(tx("lab", tips[j], YE + HEAD + 13, J(e), "middle")); });
      out.push(tx("lab", XS[0] + S * keep[0] / 4 + 2, YE - 10, WORDS.th[vi], "end"));   // left of the waste of the station
      return out.join("");
    }
  };
})());
