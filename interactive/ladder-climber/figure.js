/* M1, chapter 10, fig:ladder-climber. (a) The ladder of figs/M1/m1-10-ladder-climber.py, 4.0 m at 70 degrees on the
   floor against a smooth wall, its two rails and its rungs, and the painter (the stick figure `person` of
   figs/M1/_m1_10.py with the arms forward, 0.92 m tall as in the still picture) with the feet on the upper rail at
   the fraction s of the length. When the ladder needs more than mu_f = 0.30 an arrow at the foot shows it slide out.
   (b) mu_need(s) at 70 degrees (accent) and at 76 degrees, the rule of four to one (ink), the dashed mu_f, the point
   s = 0.873 where the need at 70 degrees passes mu_f, and the reader's point. */
phbFigure("ladder-climber", (function () {
  var ML = 12.0, MP = 80.0, LEN = 4.0, MU = 0.30, TH = 70.0, TR = Math.atan(4.0) * 180 / Math.PI;
  var SMAX = (MU * (ML + MP) * Math.tan(TH * (Math.PI / 180)) - ML / 2) / MP;
  var W = 360, H = 184, D = 30, XW = 124, GY = 158, HP = 0.92 * D;      // (a): D px for one metre, the wall at XW
  var L = 212, R = 326, T = 26, B = 154;                                // (b): s from 0 to 1, mu from 0 to 0.4
  function X(s) { return L + (R - L) * s; }
  function Y(mu) { return B - (B - T) * mu / 0.4; }
  function need(s, th) { return (ML / 2 + s * MP) / (ML + MP) / Math.tan(th * (Math.PI / 180)); }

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
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  // the painter with the feet at (x, y), leaning a little toward the wall, the arms forward
  function person(x, y, c) {
    var h = HP, hip = [x + 0.025 * h, y - 0.5 * h], neck = [x + 0.0425 * h, y - 0.83 * h], w = ' stroke-width="2"';
    return poly(c, [[x - 0.08 * h, y], hip, [x + 0.08 * h, y]], w) + poly(c, [hip, neck], w) +
      poly(c, [neck, [Math.min(neck[0] + 0.25 * h, XW - 2), neck[1] + 0.1 * h]], w) +
      '<circle class="body" cx="' + f(neck[0]) + '" cy="' + f(neck[1] - 0.09 * h) + '" r="' + f(0.08 * h) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = need(v.s, TH);
      return { d: v.s * LEN, need: n, rule: need(v.s, TR),
        say: n > MU ? "slips" : n > MU - 0.004 ? "edge" : "holds" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = TH * (Math.PI / 180), ux = Math.cos(a), uy = -Math.sin(a), nx = -uy * 3.4, ny = ux * 3.4;
      var top = [XW, GY - LEN * D * Math.sin(a)], foot = [XW - LEN * D * Math.cos(a), GY];
      // the floor and the wall, hatched
      out.push(ln("axis", 14, GY, XW, GY), ln("axis", XW, GY, XW, top[1] - 12));
      for (var x = 18; x < XW; x += 8) out.push(ln("muted", x, GY + 5, x + 4, GY));
      for (var y = top[1] - 8; y < GY; y += 8) out.push(ln("muted", XW, y + 4, XW + 5, y));
      out.push(tx("num", XW + 8, top[1] - 2, vi ? "nhẵn" : "smooth", "start"));
      // the ladder: two rails cut at the floor and the wall, and the rungs
      [1, -1].forEach(function (sg) {
        var ax = foot[0] - sg * nx, ay = foot[1] - sg * ny;
        var t0 = (GY - ay) / uy, t1 = (XW - ax) / ux;
        out.push(ln("line", ax + t0 * ux, ay + t0 * uy, ax + t1 * ux, ay + t1 * uy, ' stroke-width="2"'));
      });
      for (var k = 0.4 * D; k < LEN * D; k += 0.4 * D) {
        var px = foot[0] + k * ux, py = foot[1] + k * uy;
        out.push(ln("line", px + nx, py + ny, px - nx, py - ny, ' stroke-width="1"'));
      }
      // the angle at the foot
      var ra = 16;
      out.push('<path class="line" stroke-width="1" d="M' + f(foot[0] + ra) + " " + f(GY) + " A" + ra + " " + ra +
        " 0 0 0 " + f(foot[0] + ra * ux) + " " + f(GY + ra * uy) + '"/>');
      out.push(tx("num", foot[0] + 22, GY - 5, "70°", "start"));
      // the painter, the feet on the upper rail
      var sx = foot[0] + v.s * LEN * D * ux - nx - 1, sy = foot[1] + v.s * LEN * D * uy - ny;
      out.push(person(sx, sy, "path"));
      out.push(tx("lab a", sx - 12, sy - 0.45 * HP, it("s") + " = " + t.num(v.s, 2), "end"));
      if (m.need > MU) {
        out.push(ln("force", foot[0] - 5, GY - 6, foot[0] - 22, GY - 6), '<polygon class="force head" points="' +
          f(foot[0] - 28) + "," + f(GY - 6) + " " + f(foot[0] - 21) + "," + f(GY - 9.5) + " " + f(foot[0] - 21) + "," +
          f(GY - 2.5) + '"/>');
        out.push(tx("lab a", foot[0] - 16, GY - 13, vi ? "trượt" : "slips"));
      }
      // (b) the graph
      out.push(ln("axis", L, B, R + 2, B), ln("axis", L, B, L, T - 6));
      [0, 0.25, 0.5, 0.75, 1].forEach(function (s) {
        out.push(ln("tick", X(s), B, X(s), B + 3));
        if (s !== 0.25 && s !== 0.75) out.push(tx("num", X(s), B + 13, t.num(s, s === 0.5 ? 1 : 0)));
      });
      [0, 0.1, 0.2, 0.3, 0.4].forEach(function (mu) {
        out.push(ln("tick", L - 3, Y(mu), L, Y(mu)), tx("num", L - 5, Y(mu) + 3.5, t.num(mu, mu ? 1 : 0), "end"));
      });
      out.push(tx("lab", (L + R) / 2, B + 27, it("s")));
      out.push(tx("lab", L - 4, T - 10, it("μ") + sub(vi ? "cần" : "need"), "end"));
      out.push(ln("ref", X(0), Y(MU), X(1), Y(MU)), tx("lab", X(0.03), Y(MU) - 5, it("μ") + sub("f"), "start"));
      out.push(ln("line", X(0), Y(need(0, TR)), X(1), Y(need(1, TR))), ln("path", X(0), Y(need(0, TH)), X(1), Y(need(1, TH))));
      out.push(tx("num", X(1) + 7, Y(need(1, TH)) + 3.5, "70°", "start"), tx("num", X(1) + 7, Y(need(1, TR)) + 3.5, "76°", "start"));
      out.push(ln("ref", X(SMAX), Y(0), X(SMAX), Y(MU)));
      out.push(tx("lab a", W - 4, Y(0.38) + 4, vi ? "trượt khi vượt quá" : "slips beyond", "end"));
      out.push('<circle class="dot-a" cx="' + f(X(v.s)) + '" cy="' + f(Y(m.need)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
