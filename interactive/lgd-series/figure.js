/* F4, chapter 9, fig:lgd-hemispheres. A pattern of potential on a sphere of radius a from five Legendre terms,
   V = sum c_l P_l(cos theta) on r = a, carried inside as c_l (r/a)^l and outside as c_l (a/r)^(l+1), as in
   eq:lgd-sphere. The reader sets the weights c_0 to c_4 (in V0) from -2 to 2. (a) The sum on the sphere against
   theta from 0 to 180 degrees (accent) and the pattern of the two halves, +1 above the equator and -1 below
   (dashed). (b) The potential on the axis against z/a from -3 to 3: inside, sum c_l (z/a)^l; outside, sum c_l s^l
   (a/|z|)^(l+1) with s the sign of z (accent); and the full series of the two halves in closed form (dashed), as in
   figs/F4/f4-09-hemispheres.py. The sphere is at z = +-a (thin lines). A curve that runs beyond +-2 is cut where it
   crosses the edge of its panel, never drawn flat along the edge.
   The readout gives the mean square of the sum minus the pattern over the sphere, 1 - 2 sum c_l b_l/(2l + 1) +
   sum c_l^2/(2l + 1) with the weights b_l = 0, 1.5, 0, -0.875, 0 of eq:lgd-step, and the sum at the north pole.
   At the start the weights are the b_l: the still picture, with the miss 0.140625 and 0.625 at the pole. */
phbFigure("lgd-series", (function () {
  var W = 400, H = 240;
  var AX0 = 40, AX1 = 180, AT = 30, AB = 200;                  // (a) theta from 0 to 180, V from -2 to 2
  var BX0 = 226, BX1 = 388, BT = 30, BB = 200;                 // (b) z/a from -3 to 3, V from -2 to 2
  var B = [0, 1.5, 0, -0.875, 0], KEYS = ["c0", "c1", "c2", "c3", "c4"];

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  function weights(v) { return KEYS.map(function (k, l) { return get(v, k, -2, 2, B[l]); }); }
  function legendre(x) {
    return [1, x, (3 * x * x - 1) / 2, (5 * x * x * x - 3 * x) / 2, (35 * x * x * x * x - 30 * x * x + 3) / 8];
  }
  function surface(cs, th) {
    var p = legendre(Math.cos(th * Math.PI / 180)), s = 0, l;
    for (l = 0; l < 5; l++) { s += cs[l] * p[l]; }
    return s;
  }
  function onAxis(cs, z) {
    var s = 0, l, sg = z < 0 ? -1 : 1, u = Math.abs(z);
    for (l = 0; l < 5; l++) { s += u <= 1 ? cs[l] * Math.pow(z, l) : cs[l] * Math.pow(sg, l) * Math.pow(u, -(l + 1)); }
    return s;
  }
  function full(z) {
    var sg = z < 0 ? -1 : 1, u = Math.abs(z);
    if (u === 0) { return 0; }
    if (u <= 1) { return sg * (1 / u - (1 - u * u) / (u * Math.sqrt(1 + u * u))); }
    return sg * (1 - (u * u - 1) / (u * Math.sqrt(u * u + 1)));
  }
  // A curve as polylines broken where it leaves the band -2..2: each piece ends on the panel edge at the point
  // where the curve crosses it, so a curve that runs off the panel is cut there and never drawn flat along the edge.
  function lines(cls, xs, ys, X, Y) {
    var out = [], cur = [], i, ya, yb, ia, ib, e1, e2;
    function pt(x, y) { return f(X(x)) + "," + f(Y(y)); }
    function at(i, e) { return xs[i - 1] + (xs[i] - xs[i - 1]) * (e - ys[i - 1]) / (ys[i] - ys[i - 1]); }
    function flush() {
      if (cur.length > 1) { out.push('<polyline class="' + cls + '" points="' + cur.join(" ") + '"/>'); }
      cur = [];
    }
    for (i = 0; i < xs.length; i++) {
      yb = ys[i]; ib = Math.abs(yb) <= 2;
      if (i > 0) {
        ya = ys[i - 1]; ia = Math.abs(ya) <= 2;
        if (ia && !ib) { e1 = yb > 0 ? 2 : -2; cur.push(pt(at(i, e1), e1)); flush(); }
        else if (!ia && ib) { e1 = ya > 0 ? 2 : -2; cur.push(pt(at(i, e1), e1)); }
        else if (!ia && !ib && ya * yb < 0) {
          e1 = ya > 0 ? 2 : -2; e2 = -e1;
          cur = [pt(at(i, e1), e1), pt(at(i, e2), e2)]; flush();
        }
      }
      if (ib) { cur.push(pt(xs[i], yb)); }
    }
    flush();
    return out.join("");
  }
  function PX(t) { return AX0 + (AX1 - AX0) * t / 180; }
  function PY(y) { return AB - (AB - AT) * (y + 2) / 4; }
  function QX(z) { return BX0 + (BX1 - BX0) * (z + 3) / 6; }
  function QY(y) { return BB - (BB - BT) * (y + 2) / 4; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cs = weights(v), ms = 1, pole = 0, l, best = true, evenZero = true, say;
      for (l = 0; l < 5; l++) {
        ms += (cs[l] * cs[l] - 2 * cs[l] * B[l]) / (2 * l + 1);
        pole += cs[l];
        if (Math.abs(cs[l] - B[l]) > 0.01) { best = false; }
        if (l % 2 === 0 && Math.abs(cs[l]) > 0.01) { evenZero = false; }
      }
      if (best) { say = "best"; }
      else if (evenZero) { say = "odd"; }
      else { say = "even"; }
      return { ms: ms, pole: pole, say: say };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var cs = weights(v), xs = [], ys = [], zs, k, z;
      // (a) on the sphere
      out.push(ln("axis", AX0, AB, AX1 + 6, AB), ln("axis", AX0, AB, AX0, AT - 6), ln("grid", AX0, PY(0), AX1, PY(0)));
      [0, 90, 180].forEach(function (x) {
        out.push(ln("tick", PX(x), AB, PX(x), AB - 4), tx("num", PX(x), AB + 13, String(x)));
      });
      [-1, 0, 1].forEach(function (y) {
        out.push(ln("tick", AX0, PY(y), AX0 + 4, PY(y)), tx("num", AX0 - 4, PY(y) + 3.5, minus(String(y)), "end"));
      });
      out.push('<polyline class="alt" points="' + [f(PX(0)) + "," + f(PY(1)), f(PX(90)) + "," + f(PY(1)),
        f(PX(90)) + "," + f(PY(-1)), f(PX(180)) + "," + f(PY(-1))].join(" ") + '"/>');
      for (k = 0; k <= 180; k++) { xs.push(k); ys.push(surface(cs, k)); }
      out.push(lines("path", xs, ys, PX, PY));
      out.push(tx("num", AX1 + 6, AB + 27, it("θ") + " (°)", "end"));
      out.push(tx("num", AX0 + 6, AT - 10, it("V") + "/" + it("V") + '<tspan class="sub" dy="3">0</tspan>', "start"));
      // (b) on the axis
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6), ln("grid", BX0, QY(0), BX1, QY(0)));
      [-1, 1].forEach(function (x) { out.push(ln("grid", QX(x), BB, QX(x), BT)); });
      [-3, -1, 0, 1, 3].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, minus(String(x))));
      });
      [-1, 0, 1].forEach(function (y) {
        out.push(ln("tick", BX0, QY(y), BX0 + 4, QY(y)), tx("num", BX0 - 4, QY(y) + 3.5, minus(String(y)), "end"));
      });
      xs = []; ys = []; zs = [];
      for (k = 0; k <= 300; k++) { z = -3 + 6 * k / 300; xs.push(z); ys.push(full(z)); zs.push(onAxis(cs, z)); }
      out.push(lines("alt", xs, ys, QX, QY), lines("path", xs, zs, QX, QY));
      out.push(tx("num", BX1 + 6, BB + 27, it("z") + "/" + it("a"), "end"));
      out.push(tx("num", BX0 + 6, BT - 10, it("V") + "/" + it("V") + '<tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      return out.join("");
    },
  };
})());
