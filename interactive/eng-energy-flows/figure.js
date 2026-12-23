/* T1, chapter 6, fig:eng-energy-diagram. The energy diagram of a heat engine: a hot reservoir above, the engine (a
   circle) and a cold reservoir below. In each turn the engine takes Q_h from the hot reservoir, gives out
   W_out = eta Q_h and gives Q_c = Q_h - W_out to the cold one (eq:eng-first-law, eq:eng-efficiency). The width of
   each band is in proportion to its energy, 0.3 px for each joule. At the start values, Q_h = 100 J and
   eta = 0.34, the bands are those of the still picture figs/T1/t1-06-energy-diagram.py. */
phbFigure("eng-energy-flows", (function () {
  var W = 380, H = 232, CX = 170, CY = 118, RC = 30, S = 0.3, YH = 44, YC = 190, XW = 330;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w down from (x, y0) to (x, y1), with a head of length h
  function down(c, x, y0, y1, w) {
    var h = Math.min(12, 0.4 * (y1 - y0)), e = w / 2 + 5;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, y1 - h], [x + e, y1 - h], [x, y1], [x - e, y1 - h],
      [x - w / 2, y1 - h]]);
  }
  // a broad arrow of width w to the right from (x0, y) to (x1, y)
  function right(c, x0, x1, y, w) {
    var h = 12, e = w / 2 + 5;
    return poly(c, [[x0, y - w / 2], [x1 - h, y - w / 2], [x1 - h, y - e], [x1, y], [x1 - h, y + e], [x1 - h, y + w / 2],
      [x0, y + w / 2]]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.eta * v.qh, say;
      if (v.eta < 0.1) say = "steam";
      else if (v.eta < 0.5) say = "real";
      else if (v.eta < 0.65) say = "best";
      else say = "beyond";
      return { w: w, qc: v.qh - w, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var wh = S * v.qh, ww = S * m.w, wc = S * m.qc, xc = CX - wh / 2 + wc / 2;
      out.push('<rect class="body" x="60" y="12" width="220" height="' + (YH - 12) + '"/>');
      out.push('<rect class="body" x="60" y="' + YC + '" width="220" height="' + (H - 12 - YC) + '"/>');
      out.push(tx("lab", 70, 32, (vi ? "nguồn nóng, " : "hot reservoir, ") + it("T") + sub("h"), "start"));
      out.push(tx("lab", 70, YC + 20, (vi ? "nguồn lạnh, " : "cold reservoir, ") + it("T") + sub("c"), "start"));
      out.push(down("soft", CX, YH, CY - RC + 6, Math.max(wh, 0.5)));
      if (wc > 0.3) out.push(down("fill-grid", xc, CY + RC - 6, YC, wc));
      if (ww > 0.3) out.push(right("fill-a", CX + RC - 6, XW, CY - RC + 8 + ww / 2, ww));
      out.push('<circle class="body" cx="' + CX + '" cy="' + CY + '" r="' + RC + '"/>');
      out.push(tx("lab", CX, CY + 4, vi ? "động cơ" : "engine"));
      out.push(tx("lab", CX + wh / 2 + 10, (YH + CY - RC) / 2 - 4, it("Q") + sub("h") + " = " + t.num(v.qh, 0) + " J",
        "start"));
      out.push(tx("lab", xc + wc / 2 + 10, (CY + RC + YC) / 2 - 4, it("Q") + sub("c") + " = " + t.num(m.qc, 0) + " J",
        "start"));
      out.push(tx("lab a", XW, CY - RC + 3, it("W") + sub("out") + " = " + t.num(m.w, 0) + " J", "end"));
      out.push(tx("lab", W - 6, YC + 20, it("η") + " = " + t.num(v.eta, 2), "end"));
      return out.join("");
    },
  };
})());
