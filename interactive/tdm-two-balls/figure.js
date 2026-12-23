/* S14, chapter 5, fig:tdm-two-balls (sec:tdm-independent). Two balls leave the edge of a table 0.80 m high at the same
   instant, with no air, as in the still figs/S14/s14-05-two-balls.py. Ball A drops from rest; ball B leaves the edge
   horizontally at the speed the reader sets. A strobe flashes every 0.05 s, and the reader sets how many flashes to
   show, up to 0.40 s (the balls land at 0.4039 s). At each flash both balls have fallen g t^2 / 2, and ball B is
   v t across. Drawn to scale, 300 px per metre; the centre of each ball falls from one radius above the table top,
   as in the still. The dashed lines join the two balls at each flash; the grey dashed curve is the whole path of
   ball B down to the floor. */
phbFigure("tdm-two-balls", (function () {
  var W = 600, H = 330, K = 300, R = 6, G = 9.81, HT = 0.8, EX = 150, TY = 44, DT = 0.05;
  var FY = TY + HT * K;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function poly(c, p, extra) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function fall(t) { return G * t * t / 2; }
  function near(a, b) { return Math.abs(a - b) < 1e-6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.t / DT), tt = n * DT, say;
      if (n === 0) say = "start";
      else if (v.v < 1e-9) say = "zero";
      else if (near(v.v, 1.5) && n === 8) say = "example";
      else say = "base";
      return { n: n, tt: tt, y: 100 * fall(tt), x: 100 * v.v * tt, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var ax = EX + R, y0 = TY - R, i, tl = Math.sqrt(2 * HT / G);
      // the floor, the table and its height
      out.push(rect("ground", 20, FY, W - 40, 7), rect("ground", 70, TY, EX - 70, 8));
      out.push(ln("line", 80, TY + 8, 80, FY), ln("line", EX - 35, TY + 8, EX - 35, FY));
      out.push(ln("tick", 52, TY, 52, FY), ln("tick", 47, TY, 57, TY), ln("tick", 47, FY, 57, FY));
      out.push(tx("lab", 46, (TY + FY) / 2 + 4, t.num(HT, 2) + " m", "end"));
      // the whole path of ball B, to the floor
      if (v.v > 1e-9) {
        var pts = [];
        for (i = 0; i <= 40; i++) {
          var s = tl * i / 40;
          pts.push(f(ax + K * v.v * s) + "," + f(y0 + K * fall(s)));
        }
        out.push('<polyline class="alt" fill="none" points="' + pts.join(" ") + '"/>');
      }
      // the pictures at the flashes, from the last back to the first, so that the first lie on top
      var lab = [];
      for (i = m.n; i >= 0; i--) {
        var ti = i * DT, y = y0 + K * fall(ti), bx = ax + K * v.v * ti;
        if (i > 0 && bx - ax > 2 * R) out.push(ln("ref", ax + R, y, bx - R, y));
        out.push(circ("body", ax, y, R));
        out.push(circ("dot-a", bx, y, R));
        if (i > 0 && i % 2 === 0) lab.push(tx("lab", bx + R + 4, y + 4, t.num(ti, 1) + " s"));
      }
      out.push(lab.join(""));
      // the names of the balls, at the last flash
      var yl = y0 + K * fall(m.tt), bl = ax + K * v.v * m.tt;
      out.push(tx("lab", ax - R - 5, yl + 4, v.v > 1e-9 ? "A" : "A, B", "end"));
      if (v.v > 1e-9) out.push(tx("lab", bl, yl - R - 5, "B", "middle"));
      // the launch speed of ball B, an open arrow above the start
      if (v.v > 1e-9) {
        var ay = TY - 2 * R - 14, al = 40 * v.v, hl = Math.min(8, al);
        out.push(poly("body", [[ax, ay - 3], [ax + al - hl, ay - 3], [ax + al - hl, ay - 7], [ax + al, ay],
          [ax + al - hl, ay + 7], [ax + al - hl, ay + 3], [ax, ay + 3]], ' style="stroke-width:1"'));
        out.push(tx("lab", ax + al + 6, ay + 4, "B, " + t.num(v.v, 1) + " m/s"));
      }
      return out.join("");
    }
  };
})());
