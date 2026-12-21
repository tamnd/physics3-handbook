/* M1, chapter 13, fig:tidal-field. (a) The pull of the Moon per unit mass at the far side F, the centre C and the near
   side N of the Earth, with the Moon at D = 6 radii, as figs/M1/m1-13-tidal-field.py: the arrows have the lengths
   K D^2/(D - x)^2 with K = 1.4 radii, 30 px for a radius. (b) The tidal field k (3 (p.d) d - p) of tidal_acc() of
   _m1_13.py at 16 points of the surface and 8 points at 0.55 of the radius, k = 0.32 radii, with the Moon in the
   direction d at the angle phi that the reader sets (0 is to the right, as in the still picture). The point P at the
   top of the Earth is a place on the ground: its tidal acceleration is GM R/d^3 sqrt(1 + 3 cos^2 psi), with psi the
   angle between P and the Moon, and GM_Moon = 0.0123000371 x 3.986004e14 m^3/s^2, R = 6.3781e6 m and
   d = 3.844e8 m of _m1_13.py: 1.10 um/s^2 on the line to the Moon and half that across it. */
phbFigure("tidal-field", (function () {
  var W = 470, H = 212, U = 30, AX = 48, AY = 82, D = 6, K = 1.4, BX = 352, BY = 96, KT = 0.32;
  var UNIT = 0.0123000371 * 3.986004e14 * 6.3781e6 / Math.pow(3.844e8, 3) * 1e6;   // GM R/d^3 in um/s^2
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2, hd) {
    var d = Math.hypot(x2 - x1, y2 - y1), h = Math.min(hd || 6, d * 0.6);
    if (d < 0.5) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - h * ux, by = y2 - h * uy, w = h / 2;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - w * uy) + "," + f(by + w * ux) + " " + f(bx + w * uy) + "," + f(by - w * ux) + '"/>';
  }
  // the name P where it is clear of the arrows, the Moon and the dots: the nearest ring of places round P (on its
  // upper side, from -30 to 210 degrees) that has a place 1.5 px clear of them all, and the clearest place on that
  // ring (the arrows turn with the Moon)
  function dseg(x, y, s) {
    var dx = s[2] - s[0], dy = s[3] - s[1], l = dx * dx + dy * dy;
    var u = l === 0 ? 0 : Math.max(0, Math.min(1, ((x - s[0]) * dx + (y - s[1]) * dy) / l));
    return Math.hypot(x - s[0] - u * dx, y - s[1] - u * dy);
  }
  function placeP(segs, mx, my) {
    var px = BX, py = BY - U, rings = [10, 14, 18, 22, 26, 30], best = null;
    for (var r = 0; r < rings.length; r++) {
      best = null;
      for (var k = -2; k <= 14; k++) {
        var an = Math.PI * k / 12, cx = px + rings[r] * Math.cos(an), cy = py - rings[r] * Math.sin(an), c = 1e9;
        for (var i = 0; i <= 4; i++) {   // the box of the name, 9 by 10 px, by 25 points
          for (var j = 0; j <= 4; j++) {
            var x = cx - 4.5 + 9 * i / 4, y = cy - 5 + 10 * j / 4;
            segs.forEach(function (s) { c = Math.min(c, dseg(x, y, s) - 3); });
            c = Math.min(c, Math.hypot(x - mx, y - my) - 7, Math.hypot(x - px, y - py) - 3.2, Math.hypot(x - BX, y - BY) - 2);
          }
        }
        if (Math.abs(cy - my) < 14 && Math.abs(cx - mx) < 50) { c = -1; }   // the name of the Moon
        if (best === null || c > best[0]) { best = [c, cx, cy]; }
      }
      if (best[0] >= 1.5) { break; }
    }
    return [best[1], best[2]];
  }
  function tidal(p, d) {
    var s = p[0] * d[0] + p[1] * d[1];
    return [3 * s * d[0] - p[0], 3 * s * d[1] - p[1]];
  }
  // panel (a) does not change with the slider
  var PANEL_A = (function () {
    var out = [];
    out.push('<circle class="ground" cx="' + AX + '" cy="' + AY + '" r="' + U + '"/>');
    out.push('<circle class="ground" cx="' + (AX + D * U) + '" cy="' + AY + '" r="8"/>');
    [[-1, "F", 1.85], [0, "C", 1.55], [1, "N", 1.25]].forEach(function (q) {
      var x = AX + q[0] * U, y = AY + q[2] * U, len = K * D * D / ((D - q[0]) * (D - q[0])) * U;
      out.push('<circle class="dot" cx="' + f(x) + '" cy="' + AY + '" r="2"/>', ln("ref", x, AY, x, y));
      out.push(arrow("force", x, y, x + len, y, 7), tx("lab", x - 5, y + 4, q[1], "end"));
    });
    return out.join("");
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.phi * Math.PI / 180, d = [Math.cos(a), Math.sin(a)], q = tidal([0, 1], d);
      var psi = Math.abs(((v.phi - 90) % 360 + 540) % 360 - 180);
      var radial = q[1];   // the part along the radius at P = (0, 1), outward if positive
      return { phi: v.phi, psi: psi, size: UNIT * Math.hypot(q[0], q[1]), radial: UNIT * radial,
        radb: UNIT * Math.abs(radial), say: radial > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', PANEL_A];
      out.push(tx("num", AX + D * U, AY + 22, vi ? "Mặt Trăng" : "Moon"));
      out.push(tx("num", AX + D * U - 6, AY - 22, vi ? "không theo tỉ lệ" : "not to scale"));
      out.push(tx("num", AX + 80, H - 6, vi ? "(a) lực hút của Mặt Trăng" : "(a) the pull of the Moon"));
      // (b) the tidal field, turned with the Moon
      var a = v.phi * Math.PI / 180, d = [Math.cos(a), Math.sin(a)];
      out.push('<circle class="ground" cx="' + BX + '" cy="' + BY + '" r="' + U + '"/>');
      var segs = [];
      [[1, 16], [0.55, 8]].forEach(function (ring) {
        for (var i = 0; i < ring[1]; i++) {
          var an = 2 * Math.PI * i / ring[1], p = [ring[0] * Math.cos(an), ring[0] * Math.sin(an)], q = tidal(p, d);
          var sg = [BX + U * p[0], BY - U * p[1], BX + U * (p[0] + KT * q[0]), BY - U * (p[1] + KT * q[1])];
          segs.push(sg);
          out.push(arrow("force", sg[0], sg[1], sg[2], sg[3], 5));
        }
      });
      out.push('<circle class="dot" cx="' + BX + '" cy="' + BY + '" r="2"/>');
      out.push('<circle class="dot-a" cx="' + BX + '" cy="' + (BY - U) + '" r="3.2"/>');
      var mx = BX + 2.15 * U * d[0], my = BY - 2.15 * U * d[1];
      segs.push([BX + 1.75 * U * d[0], BY - 1.75 * U * d[1], mx, my]);
      var lp = placeP(segs, mx, my);
      out.push(tx("lab", lp[0], lp[1] + 4, it("P")));
      out.push(ln("ref", BX + 1.75 * U * d[0], BY - 1.75 * U * d[1], mx - 9 * d[0], my + 9 * d[1]));
      out.push('<circle class="ground" cx="' + f(mx) + '" cy="' + f(my) + '" r="7"/>');
      var anc = d[0] > 0.35 ? "start" : d[0] < -0.35 ? "end" : "middle";
      out.push(tx("num", mx + 12 * d[0], my - 12 * d[1] + 3.5 + (anc === "middle" ? -6 * d[1] : 0), vi ? "Mặt Trăng" : "Moon",
        anc));
      out.push(tx("num", BX, H - 6, vi ? "(b) trường thủy triều" : "(b) the tidal field"));
      return out.join("");
    },
  };
})());
