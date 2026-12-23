/* T1, chapter 9, fig:frg-fridge-door. A fridge with its door open in a closed kitchen, seen from above. It draws the
   electrical power P and has the coefficient K_fr, so it takes Q_c = K_fr P from the air at its open door and gives
   Q_h = Q_c + P to the air from the coils at its back (eq:frg-first-law). The kitchen gains Q_h - Q_c = P, whatever
   K_fr is. At the start values, P = 100 W and K_fr = 1.5, the bands are those of the still picture
   figs/T1/t1-09-fridge-door.py: 150 W, 250 W and 100 W. The width of each band is 0.08 px for each watt. */
phbFigure("frg-fridge-door", (function () {
  var W = 380, H = 250, S = 0.08, XB = 190;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function r6(x) { return Math.round(x * 1e6) / 1e6; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var qc = r6(v.k * v.p);
      return { qc: qc, qh: r6(qc + v.p), gain: v.p, say: "gain" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = 100 * Math.PI / 180, k, coil = [];
      // the walls of the kitchen, the fridge, its coils and its open door
      out.push('<rect class="line" x="20" y="10" width="340" height="230"/>');
      out.push('<rect class="body" x="155" y="110" width="70" height="50"/>');
      out.push('<rect class="fill-soft" x="161" y="116" width="58" height="38"/>');
      for (k = 0; k <= 14; k++) coil.push([157 + 66 * k / 14, k % 2 ? 100 : 105]);
      out.push('<polyline class="muted" points="' + coil.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      out.push('<line class="line" x1="155" y1="160" x2="' + f(155 + 70 * Math.cos(a)) + '" y2="' + f(160 + 70 * Math.sin(a)) + '"/>');
      out.push('<line class="muted" x1="225" y1="125" x2="352" y2="125"/>');
      out.push('<rect class="body" x="352" y="118" width="8" height="14"/>');
      // the bands: the heat from the air at the door, the heat to the air at the coils, the electrical power
      out.push(vband("fill-grid", XB, 236, 164, S * m.qc));
      out.push(tx("lab", XB + S * m.qc / 2 + 8, 204, t.num(m.qc, 0) + " W", "start"));
      out.push(vband("soft", XB, 96, 16, S * m.qh));
      out.push(tx("lab", XB + S * m.qh / 2 + 8, 60, t.num(m.qh, 0) + " W", "start"));
      out.push(hband("fill-ink", 348, 229, 140, S * v.p));
      out.push(tx("lab", 300, 140 + S * v.p / 2 + 14, t.num(v.p, 0) + " W"));
      out.push(tx("lab", 28, 26, vi ? "căn bếp" : "kitchen", "start"));
      out.push(tx("lab", XB, 139, vi ? "tủ lạnh" : "fridge"));
      out.push(tx("lab a", 28, 206, vi ? "căn bếp nhận thêm" : "the kitchen gains", "start"));
      out.push(tx("lab a", 28, 222, t.num(m.gain, 0) + " W", "start"));
      return out.join("");
    },
  };
})());
