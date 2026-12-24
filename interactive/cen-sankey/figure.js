/* S15, chapter 4, fig:cen-sankey (05-cen-energy-forms.md), the moving version of the still figs/S15/s15-04-sankey.py.
   The ball of ex:cen-bounce (BO_* of _s15_04b.py): m = 0.20 kg, let go from rest h1 = 1.0 m above a hard floor, the
   level of zero, with the drag of the air left out. Each bounce keeps the share k of the energy that comes in, 60 %
   in the example, so the ball rises to k times the height it fell from. The slider n picks the bounce, from 1 to 6;
   the slider p sets k, from 40 % to 100 % (a perfect bounce). In bounce n the ball falls from h = h1 k^(n - 1) and
   rises to h' = h1 k^n; the energy in is U_g = m g h, the energy back at the top of the rebound is m g h', and the
   rest, m g (h - h'), goes to thermal energy of the ball and the floor and to sound. Since the let go, U1 - m g h'
   has gone that way in all, U1 = m g h1 = 1.962 J, so the total stays U1. The drawing is the still with the sankey
   of _s15_04b.py in pixels: a band of U_g comes in from the left, splits, runs on as U_g at the top of the rebound
   and bends down as thermal energy and sound. The widths are to one scale for every bounce, 60 px for each joule,
   so the bands narrow from bounce to bounce. The lower edge of the band that comes in stays in place, the band that
   bends down turns about a centre r = W / 4 + 11 px below the split (W the width that comes in, as the still), and
   each band ends in an arrow head 15 px long whose barbs reach 6 px past the band. A band of zero is not drawn,
   nor its name.
   The colours are those of BAR_COLORS in figs/S15/_s15_03a.py, put in the colours of the page as the chapter 3
   figures do: U_g in the grey of the ground (blue in the still) and thermal energy and sound hatched in grey (amber
   in the still), as kpe-spring and cen-pendulum draw the third store. */
phbFigure("cen-sankey", (function () {
  var M = 0.2, G = 9.81, H1 = 1.0, TOL = 1e-9, U1 = M * G * H1;
  var SW = 560, SH = 270, S = 60, X0 = 128, XS = 240, XE = 386, Y0 = 142, DROP = 100, HEAD = 15, BARB = 6;
  var WORDS = {
    go: ["let go", "thả ra"],
    top: ["top of rebound", "đỉnh lần nảy lên"],
    th: ["thermal energy and sound", "nhiệt năng và âm thanh"]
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
      var n = Math.round(v.n), k = v.p / 100, say;
      var hb = H1 * Math.pow(k, n - 1), ha = H1 * Math.pow(k, n);
      var Ein = M * G * hb, Eback = M * G * ha, Esum = U1 - Eback;
      if (v.p > 100 - TOL) say = "perfect";
      else if (n === 1) say = "first";
      else say = "later";
      return { n: n, p: v.p, q: 100 - v.p, hb: hb, ha: ha, Ein: Ein, Eback: Eback, Eth: Ein - Eback, Esum: Esum,
        tot: Esum + Eback, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0;
      var W = S * m.Ein, wk = S * m.Eback, wr = W - wk, r = W / 4 + 11, k;
      var J = function (x) { return t.num(x, 3) + " J"; };
      // the band that comes in, U_g before the bounce
      out.push(poly("ground", [[X0, Y0], [XS, Y0], [XS, Y0 - W], [X0, Y0 - W]]));
      // the band that runs on, U_g at the top of the rebound, with its arrow head
      out.push(poly("ground", [[XS, Y0 - W], [XE, Y0 - W], [XE, Y0 - W - BARB], [XE + HEAD, Y0 - W + wk / 2],
        [XE, Y0 - wr + BARB], [XE, Y0 - wr], [XS, Y0 - wr]]));
      // the band that bends down, thermal energy and sound, hatched, with its arrow head
      var xi = XS + r, xo = XS + r + wr, yb = Y0 + DROP;
      if (wr > 0.05) {
        var d = "M" + f(XS) + "," + f(Y0) + " A" + f(r) + "," + f(r) + " 0 0 1 " + f(xi) + "," + f(Y0 + r) +
          " L" + f(xi) + "," + f(yb) + " L" + f(xi - BARB) + "," + f(yb) + " L" + f(xi + wr / 2) + "," + f(yb + HEAD) +
          " L" + f(xo + BARB) + "," + f(yb) + " L" + f(xo) + "," + f(yb) + " L" + f(xo) + "," + f(Y0 + r) +
          " A" + f(r + wr) + "," + f(r + wr) + " 0 0 0 " + f(XS) + "," + f(Y0 - wr) + " Z";
        out.push('<clipPath id="cen-sankey-eth"><path d="' + d + '"/></clipPath>');
        out.push('<path class="body" d="' + d + '"' + THIN + "/>");
        var g = ['<g clip-path="url(#cen-sankey-eth)">'];
        for (k = XS - (yb + HEAD - Y0 + wr); k < xo + BARB; k += 6) {
          g.push(ln("muted", k, yb + HEAD, k + (yb + HEAD - Y0 + wr), Y0 - wr));
        }
        out.push(g.join("") + "</g>");
        out.push('<path class="body" d="' + d + '" style="stroke-width:1;fill:none"/>');
      }
      // the names and the energies of the three bands
      var ym = Y0 - W / 2, yk = Y0 - W + wk / 2;
      out.push(tx("lab", X0 - 8, ym - 3, m.n === 1 ? WORDS.go[vi] : WORDS.top[vi] + " " + (m.n - 1), "end"));
      out.push(tx("lab", X0 - 8, ym + 12, sym("U", "g") + " = " + J(m.Ein), "end"));
      out.push(tx("lab", XE + HEAD + 8, yk - 3, WORDS.top[vi] + (m.n === 1 ? "" : " " + m.n)));
      out.push(tx("lab", XE + HEAD + 8, yk + 12, sym("U", "g") + " = " + J(m.Eback) + " (" + m.p + " %)"));
      if (wr > 0.05) {   // with a perfect bounce the band does not split, and the readout gives the 0 J
        out.push(tx("lab", xo + BARB + 10, yb + 2, WORDS.th[vi]));
        out.push(tx("lab", xo + BARB + 10, yb + 16, J(m.Eth) + " (" + m.q + " %)"));
      }
      return out.join("");
    }
  };
})());
