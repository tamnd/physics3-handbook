/* E4, chapter 1, fig:bnd-shape. A conducting elliptic cylinder with the half axes a_x along a uniform field E0 = 1
   and a_y across it. The reader sets the ratio r = a_x/a_y from 1 to 10. (a) The cut across the cylinder, x from
   -3.2 to 3.2 and y from -2 to 2 on one scale, with a_x = 1.5 and a_y = 1.5/r. By the map z = zeta + k/zeta with
   R = (a_x + a_y)/2 and k = R (a_x - a_y)/2 (exr:bnd-ellipse), the complex potential is F = -(zeta - R^2/zeta),
   zeta = rho e^(i phi). The equipotentials Re F = c (thin, c = +-0.5 ... +-3) are drawn from rho - R^2/rho =
   -c/cos phi, and the lines of the field Im F = c (ink, c = +-0.3 ... +-1.8) from rho + R^2/rho = -c/sin phi, both
   in closed form, then mapped to z. (b) The factor at the tip against the ratio from 1 to 10: the cylinder 1 + r
   (ink) and the prolate spheroid 1/n_z (accent), with n_z = (1 - e^2)/e^3 (artanh e - e), e^2 = 1 - 1/r^2, and dots
   at the set ratio. At the start, r = 3, it is the still picture figs/E4/e4-01-shape.py: 4 and 9.20. */
phbFigure("bnd-shape", (function () {
  var W = 400, H = 240;
  var AX0 = 10, AX1 = 214, AC = 122, SC = (AX1 - AX0) / 6.4;                     // (a) px per unit
  var BX0 = 262, BX1 = 388, BT = 34, BB = 196;                                    // (b)
  var XM = 3.2, YM = 2.0, AXL = 1.5;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub">' + s + "</tspan>"; }
  function clamp(x) { x = Number(x); return isNaN(x) ? 3 : Math.max(1, Math.min(10, x)); }
  function PX(x) { return (AX0 + AX1) / 2 + SC * x; }
  function PY(y) { return AC - SC * y; }
  function BX(r) { return BX0 + (BX1 - BX0) * (r - 1) / 9; }
  function BY(y) { return BB - (BB - BT) * y / 50; }
  function spheroid(r) {
    if (r <= 1) { return 3; }
    var e = Math.sqrt(1 - 1 / (r * r));
    return 1 / ((1 - e * e) / (e * e * e) * (Math.atanh(e) - e));
  }
  // a run of points (rho, phi) in the plane of zeta, mapped to z and cut to the box
  function runs(pts, R, k, sx, sy) {
    var segs = [], seg = [], i, rho, phi, zr, zi, c2;
    for (i = 0; i < pts.length; i++) {
      rho = pts[i][0]; phi = pts[i][1];
      c2 = k / rho;
      zr = (rho + c2) * Math.cos(phi) * sx;
      zi = (rho - c2) * Math.sin(phi) * sy;
      if (Math.abs(zr) <= XM && Math.abs(zi) <= YM) { seg.push(f(PX(zr)) + "," + f(PY(zi))); }
      else if (seg.length) { segs.push(seg); seg = []; }
    }
    if (seg.length) { segs.push(seg); }
    return segs;
  }
  function rhos(r0) {
    var out = [], j;
    for (j = 0; j <= 160; j++) { out.push(r0 * Math.pow(8 / r0 * 1.5, j / 160)); }
    return out;
  }
  // Re F = c > 0 on the left: cos phi = -c/(rho - R^2/rho), rho from where that is -1
  function equi(c, R) {
    var r0 = (c + Math.sqrt(c * c + 4 * R * R)) / 2, up = [], lo = [];
    rhos(r0).forEach(function (rho) {
      var p = Math.acos(Math.max(-1, -c / (rho - R * R / rho)));
      up.push([rho, p]); lo.unshift([rho, -p]);
    });
    return lo.concat(up);
  }
  // Im F = c < 0 above: sin phi = -c/(rho + R^2/rho), from the body (or from where it is 1)
  function fline(c, R) {
    var a = -c, r0 = a > 2 * R ? (a + Math.sqrt(a * a - 4 * R * R)) / 2 : R, rt = [], lt = [];
    rhos(r0).forEach(function (rho) {
      var p = Math.asin(Math.min(1, a / (rho + R * R / rho)));
      rt.unshift([rho, p]); lt.push([rho, Math.PI - p]);
    });
    return rt.concat(lt);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = clamp(v.ratio);
      return { tip: 1 + r, ball: spheroid(r), say: r < 1.5 ? "round" : (r > 5 ? "thin" : "mid") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var r = clamp(v.ratio), ay = AXL / r, R = (AXL + ay) / 2, k = R * (AXL - ay) / 2, j, pts = [], ell = [], q;
      function poly(c, segs) {
        segs.forEach(function (s) {
          if (s.length > 1) { out.push('<polyline class="' + c + '" points="' + s.join(" ") + '"/>'); }
        });
      }
      // (a) the cut across the cylinder
      for (j = 1; j <= 6; j++) {
        q = equi(0.5 * j, R);
        poly("muted", runs(q, R, k, 1, 1));
        poly("muted", runs(q, R, k, -1, 1));
      }
      poly("muted", runs(rhos(R).map(function (x) { return [x, Math.PI / 2]; }), R, k, 1, 1));
      poly("muted", runs(rhos(R).map(function (x) { return [x, -Math.PI / 2]; }), R, k, 1, 1));
      for (j = 1; j <= 6; j++) {
        q = fline(-0.3 * j, R);
        poly("line", runs(q, R, k, 1, 1));
        poly("line", runs(q, R, k, 1, -1));
      }
      out.push(ln("line", PX(-XM), PY(0), PX(-AXL), PY(0)), ln("line", PX(AXL), PY(0), PX(XM), PY(0)));
      for (j = 0; j <= 96; j++) {
        ell.push(f(PX(AXL * Math.cos(2 * Math.PI * j / 96))) + "," + f(PY(ay * Math.sin(2 * Math.PI * j / 96))));
      }
      out.push('<polygon class="fill-ink" points="' + ell.join(" ") + '"/>');
      out.push(tx("lab a", PX(-AXL) - 4, PY(0) - 6, tr.num(m.tip, 1) + it("E") + sub("0"), "end"));
      out.push(tx("lab a", PX(AXL) + 4, PY(0) - 6, tr.num(m.tip, 1) + it("E") + sub("0"), "start"));
      out.push(tx("lab", PX(-XM), PY(YM) - 8, it("E") + sub("0") + " →", "start"));
      // (b) the factor at the tip
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6));
      [1, 4, 7, 10].forEach(function (x) {
        out.push(ln("tick", BX(x), BB, BX(x), BB - 4), tx("num", BX(x), BB + 13, tr.num(x, 0)));
      });
      [0, 10, 20, 30, 40, 50].forEach(function (y) {
        out.push(ln("tick", BX0, BY(y), BX0 + 4, BY(y)), tx("num", BX0 - 4, BY(y) + 3.5, tr.num(y, 0), "end"));
      });
      out.push(tx("lab", BX1, BB + 27, it("a") + sub("x") + "/" + it("a") + sub("y"), "end"));
      out.push(tx("lab", BX0 + 6, BT - 12, it("E") + sub("tip") + "/" + it("E") + sub("0"), "start"));
      out.push(ln("line", BX(1), BY(2), BX(10), BY(11)));
      for (j = 0; j <= 180; j++) { q = 1 + 9 * j / 180; pts.push(f(BX(q)) + "," + f(BY(spheroid(q)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", BX(r), BB, BX(r), BY(m.ball)));
      out.push('<circle class="dot" cx="' + f(BX(r)) + '" cy="' + f(BY(m.tip)) + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(BX(r)) + '" cy="' + f(BY(m.ball)) + '" r="3"/>');
      out.push(tx("lab", BX(10) - 2, BY(11) - 6, "1 + " + it("a") + sub("x") + "/" + it("a") + sub("y"), "end"));
      out.push(tx("lab a", BX(7.6) - 4, BY(spheroid(7.6)), "1/" + it("n") + sub("z"), "end"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("a") + sub("x") + "/" + it("a") + sub("y") + " = " + tr.num(r, 1), "end"));
      return out.join("");
    },
  };
})());
