/* M1, chapter 7, fig:lab-to-cm-frame. Cart 1 of mass m1 at the speed u hits cart 2 of 1.0 kg at rest, elastically
   (collide() of figs/M1/_m1_07.py with e = 1). The centre of mass moves at v_cm = m1 u/(m1 + m2). Top row, the lab:
   before and after the collision. Bottom row, the frame of the centre of mass: each velocity minus v_cm, so the two
   momenta are equal and opposite, m1 (u - v_cm) = m2 v_cm, and each cart leaves with the speed it came with, as in
   figs/M1/m1-07-lab-to-cm-frame.py. The arrows have 8 px for each m/s; the marker under each pair is the centre of
   mass, with its velocity in the accent colour. */
phbFigure("lab-to-cm-frame", (function () {
  var M2 = 1.0, K = 8, W = 360, H = 194, MID = 180;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var M = v.m1 + M2, vcm = v.m1 * v.u / M, v1 = (v.m1 - M2) * v.u / M, v2 = 2 * v.m1 * v.u / M;
      return { vcm: vcm, v1: v1, v2: v2, c1i: v.u - vcm, c2i: -vcm, c1f: v1 - vcm, c2f: v2 - vcm,
        s1: v.u - vcm, s2: vcm, p: v.m1 * (v.u - vcm), say: "cm" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function val(x) { return Math.abs(x) < 0.005 ? (vi ? "đứng yên" : "at rest") : t.num(x, 1).replace("-", "\u2212"); }
      out.push(tx("lab", MID / 2, 12, vi ? "trước" : "before"), tx("lab", MID + MID / 2, 12, vi ? "sau" : "after"));
      out.push(ln("grid", MID, 4, MID, H - 4));
      var rows = [[vi ? "hệ quy chiếu phòng thí nghiệm" : "lab frame", [v.u, 0], [m.v1, m.v2], m.vcm],
        [vi ? "hệ quy chiếu khối tâm" : "CM frame", [m.c1i, m.c2i], [m.c1f, m.c2f], 0]];
      var wa = 34 + 4 * v.m1;
      rows.forEach(function (row, r) {
        var yt = 32 + 92 * r, gy = yt + 44;
        out.push(tx("num", 4, yt, row[0], "start"));
        [row[1], row[2]].forEach(function (vel, h) {
          var x0 = h * MID, xa = x0 + 45, xb = x0 + 122;
          out.push(ln("line", x0 + 6, gy, x0 + MID - 6, gy));
          out.push('<rect class="soft" x="' + f(xa - wa / 2) + '" y="' + (gy - 17) + '" width="' + f(wa) + '" height="14" rx="2"/>');
          out.push('<rect class="body" x="' + f(xb - 17) + '" y="' + (gy - 17) + '" width="34" height="14" rx="2"/>');
          out.push(circ("dot", xa - wa / 2 + 6, gy - 2, 2), circ("dot", xa + wa / 2 - 6, gy - 2, 2));
          out.push(circ("dot", xb - 11, gy - 2, 2), circ("dot", xb + 11, gy - 2, 2));
          out.push(tx("num", xa, gy - 6.5, t.num(v.m1, 1) + " kg"), tx("num", xb, gy - 6.5, t.num(M2, 1) + " kg"));
          [[xa, vel[0]], [xb, vel[1]]].forEach(function (c) {
            var len = K * c[1];
            if (Math.abs(len) >= 2) out.push(arrow("vel", c[0], yt + 21, c[0] + len, yt + 21));
            out.push(tx("lab", c[0] + len / 2, yt + 14, val(c[1])));
          });
          // the centre of mass, under the ground, with its velocity
          var xc = (v.m1 * xa + M2 * xb) / (v.m1 + M2), yc = gy + 10;
          out.push(circ("body", xc, yc, 4), ln("line", xc - 4, yc, xc + 4, yc), ln("line", xc, yc - 4, xc, yc + 4));
          if (row[3] > 0) {
            out.push(arrow("force", xc + 6, yc, xc + 6 + K * row[3], yc));
            out.push(tx("lab a", xc + 10 + K * row[3], yc + 4, val(row[3]), "start"));
          }
        });
      });
      out.push(tx("num", W - 4, H - 4, '<tspan class="it">v</tspan> (m/s)', "end"));
      return out.join("");
    },
  };
})());
