/* R1, chapter 1, fig:gal-river. Two boats at U = 2 m/s relative to the water race over D = 100 m and back on a river
   that flows to the right at w, as figs/R1/r1-01-river.py. (a) Along the river: upstream at U - w over the bank, back
   at U + w. (b) Across: the boat heads upstream at asin(w/U) from straight across, so that it crosses at
   sqrt(U^2 - w^2). The arrows of the speeds over the bank are to scale, 30 px for 1 m/s; the bars below compare the
   two times with the 100 s of still water, 0.6 px for 1 s,
   up to 166.7 px at the top of the slider; the number beside a bar is the time. The start value w = 1 m/s is
   the still picture: 133.3 s and 115.5 s. */
phbFigure("gal-river", (function () {
  var W = 400, H = 250, U = 2, D = 100, K = 30, TB = 0.3;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.w;
      return { w: w, ta: D / (U - w) + D / (U + w), tc: 2 * D / Math.sqrt(U * U - w * w),
        say: w === 0 ? "still" : "current" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = v.w;
      function n(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var top = 30, bot = 130;
      // the river and its banks
      out.push(rect("soft", 10, top, W - 20, bot - top));
      out.push(ln("line", 10, top, W - 10, top), ln("line", 10, bot, W - 10, bot));
      if (w > 0) {
        [60, 200, 340].forEach(function (x) {
          out.push(arrow("ref", x - K * w / 2, bot - 10, x + K * w / 2, bot - 10));
        });
      }
      out.push(tx("num", 20, top - 8, (vi ? "dòng sông " : "river ") + n(w, 1) + " m/s", "start"));
      // (a) along: upstream at U - w, back at U + w
      var xa = 170, ya = 65;
      out.push(arrow("vel", xa, ya, xa - K * (U - w), ya));
      out.push(arrow("vel", xa - 60, ya + 22, xa - 60 + K * (U + w), ya + 22));
      out.push(tx("lab", xa + 6, ya + 4, n(U - w, 1) + " m/s", "start"));
      out.push(tx("lab", xa - 66, ya + 26, n(U + w, 1) + " m/s", "end"));
      out.push(tx("num", 100, bot + 16, vi ? "(a) dọc sông" : "(a) along"));
      // (b) across: the heading upstream, the river, and the speed across
      var xb = 320, s = Math.sqrt(U * U - w * w);
      out.push(arrow("vel", xb, bot - 4, xb, bot - 4 - K * s));
      out.push(arrow("muted", xb, bot - 4, xb - K * w, bot - 4 - K * s));
      out.push(tx("lab", xb + 6, bot - 4 - K * s / 2, n(s, 2) + " m/s", "start"));
      out.push(tx("num", 300, bot + 16, vi ? "(b) ngang sông" : "(b) across"));
      // the bars of the two times against the 100 s of still water
      var x0 = 120, rows = [[m.ta, vi ? "dọc sông" : "along"], [m.tc, vi ? "ngang sông" : "across"]];
      rows.forEach(function (r, k) {
        var y = 170 + 26 * k, len = r[0] * TB * 2;
        out.push(rect("vel", x0, y, len, 14), tx("num", x0 - 6, y + 11, r[1], "end"));
        out.push(tx("num", x0 + len + 6, y + 11, n(r[0], 1) + " s", "start"));
      });
      out.push(ln("ref", x0 + D * TB * 2, 164, x0 + D * TB * 2, 222));
      out.push(tx("num", x0 + D * TB * 2, 236, vi ? "100 s, nước đứng yên" : "100 s, still water"));
      return out.join("");
    },
  };
})());
