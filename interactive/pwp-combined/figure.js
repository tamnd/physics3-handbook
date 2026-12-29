/* B2, chapter 4, fig:pwp-combined (04-pwp-combined.md), the moving version of the still figs/B2/b2-04-combined.py.
   A combined-cycle plant whose gas turbine gives 329 MW of work, as the OGT5-4000F (refs/omterra2026ogt5). The
   reader sets the efficiency of the gas turbine eta1, the share r of the heat of the exhaust that the heat recovery
   steam generator (the boiler) takes, and the efficiency of the steam cycle eta2. Then the gas burnt is
   329 MW / eta1, the exhaust is the rest of it, the boiler takes r of the exhaust and the stack the rest, and the
   steam turbine gives eta2 of the heat of the boiler; the condenser takes the rest. The efficiency of the plant is
   (329 MW + work of the steam turbine) / gas, which is eta1 + r eta2 (1 - eta1), eq:pwp-combined. At the start,
   0.41, 0.843 and 0.391, the flows are those of the still: 802, 473, 399, 74, 156 and 243 MW, and 0.604. The bands
   are drawn to one scale, 0.15 px for each MW: the gas and the heat in the colour of the page, the work in the
   accent and the losses in grey. */
phbFigure("pwp-combined", (function () {
  var WG = 329, K = 0.15, SW = 560, SH = 300, TOP = 34, XF = 92, XG = 152, XB = 250, XS = 350, XE = 418;
  var NW = 6, HEAD = 12, BARB = 4;
  var WORDS = {
    gas: ["gas", "khí"], gt: ["gas turbine", "tuabin khí"], boiler: ["boiler", "lò hơi"],
    st: ["steam turbine", "tuabin hơi"], work: ["work", "công"], cond: ["condenser", "bình ngưng"],
    stack: ["stack", "ống khói"], exh: ["exhaust", "khí thải"], steam: ["steam", "hơi"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, pts) {
    return '<path class="' + c + '" d="M' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" L") +
      ' Z"/>';
  }
  /* A band of width w from the top y0 at x0 to the top y1 at x1, with a smooth S. */
  function ribbon(c, x0, y0, x1, y1, w) {
    var top = [], bot = [], k, t, s, x;
    for (k = 0; k <= 24; k++) {
      t = k / 24; s = 3 * t * t - 2 * t * t * t; x = x0 + (x1 - x0) * t;
      top.push([x, y0 + (y1 - y0) * s]);
      bot.unshift([x, y0 + w + (y1 - y0) * s]);
    }
    return poly(c, top.concat(bot));
  }
  function head(c, y, w) {
    return poly(c, [[XE, y], [XE, y - BARB], [XE + HEAD, y + w / 2], [XE, y + w + BARB], [XE, y + w]]);
  }
  function node(x, y, w) {
    return poly("fill-ink", [[x, y], [x + NW, y], [x + NW, y + w], [x, y + w]]);
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var fuel = WG / (v.e1 / 100), exh = fuel - WG, hrsg = v.r / 100 * exh, st = v.e2 / 100 * hrsg;
      var total = WG + st, eta = total / fuel;
      return { fuel: fuel, exh: exh, hrsg: hrsg, stack: exh - hrsg, st: st, cond: hrsg - st, total: total, eta: eta,
               say: eta >= 0.6 ? "high" : eta < 0.5 ? "low" : "mid" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var L = t.lang === "vi" ? 1 : 0, MW = function (x) { return t.num(x, 0); };
      var wF = m.fuel * K, wG = WG * K, wX = m.exh * K, wH = m.hrsg * K, wK = m.stack * K, wS = m.st * K;
      var wC = m.cond * K, yB = TOP + wG + 16, yK = yB + wX + 18, yC = yB + wS + 10;
      // the gas burnt, the gas turbine and its work
      out.push(poly("soft", [[XF, TOP], [XG, TOP], [XG, TOP + wF], [XF, TOP + wF]]));
      out.push(node(XG, TOP, wF));
      out.push(poly("fill-a", [[XG + NW, TOP], [XE, TOP], [XE, TOP + wG], [XG + NW, TOP + wG]]));
      out.push(head("fill-a", TOP, wG));
      // the exhaust into the boiler, the steam and the stack
      out.push(ribbon("soft", XG + NW, TOP + wG, XB, yB, wX));
      out.push(node(XB, yB, wX));
      out.push(poly("soft", [[XB + NW, yB], [XS, yB], [XS, yB + wH], [XB + NW, yB + wH]]));
      if (wK > 0.05) {
        out.push(ribbon("fill-grid", XB + NW, yB + wH, XE, yK, wK));
        out.push(head("fill-grid", yK, wK));
      }
      // the steam turbine, its work and the condenser
      out.push(node(XS, yB, wH));
      out.push(poly("fill-a", [[XS + NW, yB], [XE, yB], [XE, yB + wS], [XS + NW, yB + wS]]));
      out.push(head("fill-a", yB, wS));
      out.push(ribbon("fill-grid", XS + NW, yB + wS, XE, yC, wC));
      out.push(head("fill-grid", yC, wC));
      // the names and the flows, in MW
      var XL = XE + HEAD + 8;
      out.push(tx("lab", XF - 6, TOP + wF / 2 - 3, WORDS.gas[L], "end"));
      out.push(tx("lab", XF - 6, TOP + wF / 2 + 11, MW(m.fuel) + " MW", "end"));
      out.push(tx("lab", XG + NW / 2, TOP + wF + 14, WORDS.gt[L], "middle"));
      out.push(tx("lab", XB + NW / 2, yB - 5, WORDS.boiler[L], "middle"));
      out.push(tx("lab", XS + NW / 2, yB - 5, WORDS.st[L], "middle"));
      out.push(tx("lab", (XG + XB) / 2 + 4, (TOP + wG + yB) / 2 + wX / 2 + 4, MW(m.exh), "middle"));
      out.push(tx("lab", (XB + XS) / 2 + 3, yB + wH / 2 + 4, MW(m.hrsg), "middle"));
      out.push(tx("lab", XL, TOP + wG / 2 + 4, WORDS.work[L] + ", " + MW(WG)));
      out.push(tx("lab", XL, yB + wS / 2 + 4, WORDS.work[L] + ", " + MW(m.st)));
      out.push(tx("lab", XL, yC + wC / 2 + 4, WORDS.cond[L] + ", " + MW(m.cond)));
      if (wK > 0.05) out.push(tx("lab", XL, yK + wK / 2 + 4, WORDS.stack[L] + ", " + MW(m.stack)));
      return out.join("");
    }
  };
})());
