/* E1, chapter 9, fig:mmt-dipole-fall. (a) The field lines r = L sin^2(theta) of a point dipole m along the axis, and
   the field at the point P at r = 2 (in the units of the drawing) and the angle theta from the axis:
   B_r = 2 cos(theta) and B_theta = sin(theta), in units of mu_0 m/(4 pi r^3), drawn to scale. The grey lines are the
   lines L = 1.3, 2.2, 3.6 and 6.5 of the still picture; the line through P, L = 2/sin^2(theta), is red.
   (b) The field of a loop of radius a on its axis, 1/(1 + z^2)^(3/2), and in its middle plane (the elliptic
   integrals K and E, by the arithmetic-geometric mean, as psi_loop of figs/E1/_e1_09.py), in units of mu_0 I/(2a),
   on log-log axes, with the dipole fields 1/z^3 and 1/(2 rho^3) dashed. The dots are at the distance that the reader
   sets. At the start values, 50 degrees, the picture is the still picture, figs/E1/e1-09-dipole-fall.py. */
phbFigure("dipole-drag", (function () {
  var W = 470, H = 252, CX = 116, CY = 128, S = 32, RP = 2, K = 5;
  var BX0 = 300, BX1 = 448, BY0 = 214, BYT = 20, LX = Math.log(30) / Math.LN10;
  function bx(r) { return BX0 + (BX1 - BX0) * (Math.log(r) / Math.LN10) / LX; }
  function by(b) { return BY0 - (BY0 - BYT) * (Math.log(b) / Math.LN10 + 5) / 5.2; }
  function px(x) { return CX + S * x; }
  function py(y) { return CY - S * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, hc) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3.2, bx_ = x2 - ux * h, by_ = y2 - uy * h;
    return ln(c, x1, y1, bx_, by_) + '<polygon class="' + (hc || c + " head") + '" points="' + f(x2) + "," + f(y2) +
      " " + f(bx_ - uy * w) + "," + f(by_ + ux * w) + " " + f(bx_ + uy * w) + "," + f(by_ - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return pts.length > 1 ? '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>' : ""; }
  function sub(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + '</tspan>'; }

  // the elliptic integrals K(m) and E(m) by the arithmetic-geometric mean
  function ke(m) {
    var a = 1, b = Math.sqrt(1 - m), s = m / 2, p = 0.5, c, a1;
    while (Math.abs(a - b) > 1e-15) { a1 = (a + b) / 2; c = (a - b) / 2; b = Math.sqrt(a * b); a = a1; p *= 2; s += p * c * c; }
    var k = Math.PI / (2 * a);
    return [k, k * (1 - s)];
  }
  function axisB(z) { return Math.pow(1 + z * z, -1.5); }                     // units mu_0 I/(2a)
  function planeB(r) {
    var q = ke(4 * r / ((1 + r) * (1 + r)));
    return Math.abs((q[0] + (1 - r * r) / ((1 - r) * (1 - r)) * q[1]) / (Math.PI * (1 + r)));
  }

  // a field line r = L sin^2(theta) on the side sx (+1 right, -1 left), cut to the box of panel (a); L = Infinity is
  // the axis
  function fieldLine(c, L, sx) {
    var segs = [], br, k, r, s, co, x, y, ok, cur;
    for (br = 1; br >= -1; br -= 2) {
      cur = [];
      for (k = 0; k <= 160; k++) {
        r = 0.38 + (Math.min(L, 3.8) - 0.38) * (br > 0 ? k : 160 - k) / 160;
        s = isFinite(L) ? Math.sqrt(Math.min(1, r / L)) : 0;
        co = Math.sqrt(1 - s * s);
        x = sx * r * s; y = br * r * co;
        ok = Math.abs(x) <= 2.75 && y <= 2.65 && y >= -2.55;
        if (ok) cur.push(f(px(x)) + "," + f(py(y)));
        else if (cur.length) { segs.push(poly(c, cur)); cur = []; }
      }
      segs.push(poly(c, cur));
    }
    return segs.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = v.th * Math.PI / 180, br = 2 * Math.cos(th), bt = Math.sin(th);
      if (Math.abs(br) < 1e-12) br = 0;
      if (Math.abs(bt) < 1e-12) bt = 0;
      var eax = (1 - axisB(v.d) * v.d * v.d * v.d) * 100, epl = (planeB(v.d) * 2 * v.d * v.d * v.d - 1) * 100;
      var say = bt === 0 ? "axis" : br === 0 ? "plane" : "general";
      return { th: v.th, d: v.d, Br: br, Bt: bt, B: Math.sqrt(br * br + bt * bt), eax: eax, epl: epl,
        say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, L;
      var th = v.th * Math.PI / 180, sn = Math.sin(th), cs = Math.cos(th);
      // (a) the grey field lines, the small arrows of the return field in the middle plane, and the line through P
      [1.3, 2.2, 3.6, 6.5].forEach(function (L) {
        out.push(fieldLine("muted", L, 1), fieldLine("muted", L, -1));
        if (L < 2.7) {
          out.push(arrow("muted", px(L), py(0.1), px(L), py(-0.1), "fill-ink"),
            arrow("muted", px(-L), py(0.1), px(-L), py(-0.1), "fill-ink"));
        }
      });
      L = sn * sn < 1e-12 ? Infinity : RP / (sn * sn);
      out.push(fieldLine("path", L, 1));
      // the magnet: north half in the accent colour, and its moment
      out.push('<rect class="body" x="' + f(px(-0.13)) + '" y="' + f(py(0.32)) + '" width="' + f(0.26 * S) + '" height="' +
        f(0.64 * S) + '"/>', '<rect class="fill-a" x="' + f(px(-0.13) + 0.75) + '" y="' + f(py(0.32) + 0.75) +
        '" width="' + f(0.26 * S - 1.5) + '" height="' + f(0.32 * S - 0.75) + '"/>');
      out.push(tx("lab vel", px(-0.22), py(-0.05), "m", "end"));
      // the axis, the radius to P and the angle
      var P = [px(RP * sn), py(RP * cs)];
      out.push(ln("ref", px(0), py(0.38), px(0), py(2.6)), ln("ref", px(0), py(0), P[0], P[1]));
      var ar = 20, arc = [];
      for (k = 0; k <= 30; k++) arc.push(f(px(0) + ar * Math.sin(th * k / 30)) + "," + f(py(0) - ar * Math.cos(th * k / 30)));
      out.push(poly("line", arc).replace('class="line"', 'class="muted"'));
      // the name of the angle on its bisector, further out when the angle is small, and the name of r on the side of
      // the radius away from the axis
      var tr = v.th >= 36 ? 30 : 46;
      out.push(tx("lab", px(0) + tr * Math.sin(th / 2), py(0) - tr * Math.cos(th / 2) + 4, '<tspan class="it">θ</tspan>'));
      var rx = 0.4 * RP * sn, ry = 0.4 * RP * cs;
      var rs = 8;
      out.push(tx("lab", px(rx) + rs * cs, py(ry) + rs * sn + 4, '<tspan class="it">r</tspan>'));
      // the field at P: its two parts and their sum, K units of the drawing for each unit of mu_0 m/(4 pi r^3)
      var u = K * S / (RP * RP * RP), lr = u * m.Br, lt = u * m.Bt;
      var rh = [sn, -cs], thh = [cs, sn];                  // r-hat and theta-hat on the page (y down)
      var tipR = [P[0] + lr * rh[0], P[1] + lr * rh[1]], tipT = [P[0] + lt * thh[0], P[1] + lt * thh[1]];
      var tipB = [P[0] + lr * rh[0] + lt * thh[0], P[1] + lr * rh[1] + lt * thh[1]], lb = Math.sqrt(lr * lr + lt * lt);
      if (Math.abs(lr) >= 10 && Math.abs(lt) >= 10) {
        out.push(arrow("vel", P[0], P[1], tipR[0], tipR[1]), arrow("vel", P[0], P[1], tipT[0], tipT[1]));
        // B_r points in toward the magnet for theta > 90 degrees: then its name moves off the radius, to the side
        // away from B_theta and the name of r
        var off = lr > 0 ? [0, 0] : [-10 * cs, -10 * sn];
        out.push(tx("lab", tipR[0] + 10 * Math.sign(lr) * rh[0] - 3 + off[0], tipR[1] + 10 * Math.sign(lr) * rh[1] + 4 + off[1],
          sub("B", "r")));
        out.push(tx("lab", tipT[0] + 11 * thh[0], tipT[1] + 11 * thh[1] + 4, sub("B", "θ")));
      }
      out.push(arrow("force", P[0], P[1], tipB[0], tipB[1]));
      // near theta = 180 degrees B by itself points in along the radius: its name moves to the side away from r
      var offB = lr < -10 && Math.abs(lt) < 10 ? [-(lt + 12) * cs, -(lt + 12) * sn] : [0, 0];
      out.push(tx("lab vel a", tipB[0] + 10 * (tipB[0] - P[0]) / lb + offB[0], tipB[1] + 10 * (tipB[1] - P[1]) / lb + 4 + offB[1], "B"));
      out.push(circ("dot", P[0], P[1], 2.4), tx("lab", P[0] - 8, P[1] + 4, '<tspan class="it">P</tspan>', "end"));
      out.push(tx("lab", 6, 14, "(a)", "start"), tx("lab", 6, H - 8, '<tspan class="it">θ</tspan> = ' + v.th + "°", "start"));
      // (b) the field of a loop against the distance, log-log
      for (k = -5; k <= 0; k++) {
        out.push(ln("grid", BX0, by(Math.pow(10, k)), BX1, by(Math.pow(10, k))));
        out.push(tx("num", BX0 - 4, by(Math.pow(10, k)) + 3.5, k === 0 ? "1" : k === -1 ? t.num(0.1, 1) :
          '10<tspan class="sup" dy="-4">' + k + "</tspan>", "end"));
      }
      [1, 3, 10, 30].forEach(function (r) { out.push(ln("tick", bx(r), BY0, bx(r), BY0 + 4), tx("num", bx(r), BY0 + 14, String(r))); });
      out.push(ln("axis", BX0, BY0, BX1, BY0), ln("axis", BX0, BY0, BX0, BYT - 6));
      out.push(tx("lab", BX0 - 34, BYT - 8, '<tspan class="it">B</tspan>/(<tspan class="it">μ</tspan><tspan class="sub" dy="3">0</tspan>' +
        '<tspan class="it" dx="1.5" dy="-3">I</tspan>/2<tspan class="it">a</tspan>)', "start"));
      out.push(tx("lab", BX1, BY0 + 28, '<tspan class="it">r</tspan>/<tspan class="it">a</tspan>', "end"));
      var ax = [], pl = [], dax = [], dpl = [], r;
      for (k = 0; k <= 120; k++) {
        r = Math.pow(30, k / 120);
        ax.push(f(bx(r)) + "," + f(by(axisB(r))));
        dax.push(f(bx(r)) + "," + f(by(1 / (r * r * r))));
        dpl.push(f(bx(r)) + "," + f(by(0.5 / (r * r * r))));
        r = 1.25 * Math.pow(24, k / 120);
        pl.push(f(bx(r)) + "," + f(by(planeB(r))));
      }
      out.push(poly("alt", dax), poly("alt", dpl), poly("line", ax), poly("line", pl));
      out.push(tx("lab", bx(Math.pow(10, 0.45)), by(Math.pow(10, -1.2)) - 6, t.lang === "vi" ? "trục" : "axis", "start"));
      out.push(tx("lab", bx(1.6), by(Math.pow(10, -3.4)) + 18, t.lang === "vi" ? "mặt phẳng giữa" : "middle plane", "start"));
      out.push(tx("lab", BX1, by(Math.pow(10, -2.1)), (t.lang === "vi" ? "hệ số góc " : "slope ") + "−3", "end"));
      out.push(ln("ref", bx(v.d), BYT, bx(v.d), BY0));
      out.push(circ("body", bx(v.d), by(1 / Math.pow(v.d, 3)), 2.2), circ("body", bx(v.d), by(0.5 / Math.pow(v.d, 3)), 2.2));
      out.push(circ("dot-a", bx(v.d), by(axisB(v.d)), 3.2), circ("dot-a", bx(v.d), by(planeB(v.d)), 3.2));
      out.push(tx("lab", 236, 14, "(b)", "start"));
      return out.join("");
    },
  };
})());
