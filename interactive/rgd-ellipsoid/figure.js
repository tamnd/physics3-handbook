/* M3, chapter 7, fig:rgd-ellipsoid. The energy ellipsoid of the book of ex:rgd-book (0.80 kg, 24 by 17 by 3.0 cm) in
   the space of L, for the energy of a spin of 5 rad/s about axis 2 alone, 2K = 25 I2. The drawing is in units of
   sqrt(2K 1e-3 kg m^2) as in the still picture, figs/M3/m3-07-ellipsoid.py, so the half axes are 1.41, 1.97 and 2.40,
   seen from the azimuth 32 degrees and the elevation 20 degrees. The reader sets the size of L in units of L2 =
   sqrt(2K I2), the size on the crossing curves. The path of the tip of L starts where it meets the plane L2 = 0 with
   L1 and L3 positive, and runs by dL/dt = L x omega in body axes (@eq:rgd-euler with no torque), by RK4 in steps of
   1 ms, until L2 passes up through zero again: that time is the period. The dot sits at the share p of the period.
   The two crossing curves are grey, the path red; their parts on the far side are dashed. */
phbFigure("rgd-ellipsoid", (function () {
  var BM = 0.80, BA = 0.24, BB = 0.17, BC = 0.030;
  var MOM = [BM * (BB * BB + BC * BC) / 12, BM * (BA * BA + BC * BC) / 12, BM * (BA * BA + BB * BB) / 12];
  var TWOK = 25 * MOM[1], UNIT = Math.sqrt(TWOK * 1e-3), H0 = 0.001, TMAX = 60;
  var AX = MOM.map(function (i) { return Math.sqrt(TWOK * i) / UNIT; });
  var W = 320, HT = 262, CX = 150, CY = 140, SC = 40;
  var az = 32 * Math.PI / 180, el = 20 * Math.PI / 180;
  var eye = [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)];
  var rn = Math.hypot(eye[0], eye[1]), right = [-eye[1] / rn, eye[0] / rn, 0];
  var up = [eye[1] * right[2] - eye[2] * right[1], eye[2] * right[0] - eye[0] * right[2],
            eye[0] * right[1] - eye[1] * right[0]];
  function f(x) { return Number(x).toFixed(2); }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function sx(p) { return CX + SC * dot(p, right); }
  function sy(p) { return CY - SC * dot(p, up); }
  function scr(p) { return f(sx(p)) + "," + f(sy(p)); }
  function front(p) { return p[0] * eye[0] / (AX[0] * AX[0]) + p[1] * eye[1] / (AX[1] * AX[1]) +
                             p[2] * eye[2] / (AX[2] * AX[2]) > 0; }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function rhs(l) {
    var w = [l[0] / MOM[0], l[1] / MOM[1], l[2] / MOM[2]];
    return [l[1] * w[2] - l[2] * w[1], l[2] * w[0] - l[0] * w[2], l[0] * w[1] - l[1] * w[0]];
  }
  function add(l, k, a) { return [l[0] + a * k[0], l[1] + a * k[1], l[2] + a * k[2]]; }
  function step(l) {
    var k1 = rhs(l), k2 = rhs(add(l, k1, H0 / 2)), k3 = rhs(add(l, k2, H0 / 2)), k4 = rhs(add(l, k3, H0));
    return [0, 1, 2].map(function (i) { return l[i] + H0 / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]); });
  }
  // one loop of the path, from L2 = 0 (L1, L3 > 0) round to the next upward zero of L2
  function loop(v) {
    var L = v.l * Math.sqrt(TWOK * MOM[1]), a = 1 / MOM[0], c = 1 / MOM[2];
    var x = (TWOK - c * L * L) / (a - c), l = [Math.sqrt(x), 0, Math.sqrt(L * L - x)], tr = [l], u, i;
    for (i = 1; i * H0 < TMAX; i++) {
      u = step(l);
      if (i > 1 && l[1] < 0 && u[1] >= 0) {
        tr.push([0, 0, 0].map(function (z, j) { return l[j] - l[1] * (u[j] - l[j]) / (u[1] - l[1]); }));
        return { L: L, tr: tr, T: H0 * (i - 1) - l[1] * H0 / (u[1] - l[1]) };
      }
      l = u;
      tr.push(l);
    }
    return { L: L, tr: tr, T: null };
  }
  function at(r, p) { return r.tr[Math.min(r.tr.length - 1, Math.round(p * (r.tr.length - 1)))]; }
  // a curve on the ellipsoid in drawing units: solid where it faces the eye, dashed where it is behind
  function curve(ps, cls, back) {
    var out = [], start = 0, i, seg;
    for (i = 1; i <= ps.length; i++) {
      if (i === ps.length || front(ps[i]) !== front(ps[start])) {
        seg = ps.slice(start, Math.min(i + 1, ps.length)).map(scr).join(" ");
        if (front(ps[start])) out.push('<polyline class="' + cls + '" points="' + seg + '"/>');
        else if (back) out.push('<polyline class="' + back + '" stroke-dasharray="4 3" points="' + seg + '"/>');
        start = i;
      }
    }
    return out.join("");
  }
  // the outline: the points whose normal is at right angles to the eye
  function outline() {
    var w = [eye[0] / AX[0], eye[1] / AX[1], eye[2] / AX[2]], n = Math.hypot(w[0], w[1], w[2]), a, b, out = [], k, s;
    w = w.map(function (z) { return z / n; });
    a = Math.abs(w[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0];
    s = dot(a, w);
    a = [a[0] - s * w[0], a[1] - s * w[1], a[2] - s * w[2]];
    n = Math.hypot(a[0], a[1], a[2]);
    a = a.map(function (z) { return z / n; });
    b = [w[1] * a[2] - w[2] * a[1], w[2] * a[0] - w[0] * a[2], w[0] * a[1] - w[1] * a[0]];
    for (k = 0; k < 96; k++) {
      s = 2 * Math.PI * k / 96;
      out.push(scr([0, 1, 2].map(function (j) { return AX[j] * (Math.cos(s) * a[j] + Math.sin(s) * b[j]); })));
    }
    return out.join(" ");
  }
  // the two crossing curves, in the planes L3 = +-k L1
  function crossing(sg) {
    var kk = Math.sqrt((1 / AX[0] / AX[0] - 1 / AX[1] / AX[1]) / (1 / AX[1] / AX[1] - 1 / AX[2] / AX[2]));
    var d = [1 / Math.hypot(1, kk), 0, sg * kk / Math.hypot(1, kk)], out = [], k, s;
    var r = 1 / Math.sqrt(d[0] * d[0] / AX[0] / AX[0] + d[2] * d[2] / AX[2] / AX[2]);
    for (k = 0; k <= 200; k++) {
      s = 2 * Math.PI * k / 200;
      out.push([r * Math.cos(s) * d[0], AX[1] * Math.sin(s), r * Math.cos(s) * d[2]]);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var r = loop(v), l = at(r, v.p), m = { l1: l[0] / r.L, l2: l[1] / r.L, l3: l[2] / r.L };
      if (r.T !== null) m.T = r.T;
      m.say = Math.abs(v.l - 1) < 0.02 ? "near" : v.l < 1 ? "loop1" : "loop3";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], r = loop(v), k, ps, d;
      out.push('<polygon class="fill-soft" points="' + outline() + '"/>');
      out.push('<polygon class="muted" points="' + outline() + '"/>');
      [1, -1].forEach(function (sg) { out.push(curve(crossing(sg), "muted", "ref")); });
      ps = [];
      for (k = 0; k < r.tr.length; k += Math.max(1, Math.floor(r.tr.length / 400))) ps.push(r.tr[k]);
      ps.push(r.tr[r.tr.length - 1]);
      out.push(curve(ps.map(function (l) { return l.map(function (z) { return z / UNIT; }); }), "path", "path"));
      [["1", [1, 0, 0], 0], ["2", [0, 1, 0], 1], ["3", [0, 0, 1], 2]].forEach(function (a) {
        var p0 = a[1].map(function (z) { return z * AX[a[2]]; }), p1 = a[1].map(function (z) { return z * (AX[a[2]] + 0.7); });
        var x0 = sx(p0), y0 = sy(p0), x1 = sx(p1), y1 = sy(p1), dd = Math.hypot(x1 - x0, y1 - y0);
        var ux = (x1 - x0) / dd, uy = (y1 - y0) / dd;
        out.push('<line class="line" x1="' + f(x0) + '" y1="' + f(y0) + '" x2="' + f(x1 - 5 * ux) + '" y2="' + f(y1 - 5 * uy) + '"/>');
        out.push('<polygon class="fill-ink" points="' + f(x1) + "," + f(y1) + " " + f(x1 - 7 * ux + 3 * uy) + "," +
                 f(y1 - 7 * uy - 3 * ux) + " " + f(x1 - 7 * ux - 3 * uy) + "," + f(y1 - 7 * uy + 3 * ux) + '"/>');
        out.push('<circle class="dot" cx="' + f(x0) + '" cy="' + f(y0) + '" r="1.8"/>');
        out.push(tx("lab", x1 + 9 * ux + (a[2] === 2 ? 0 : 4), y1 + 9 * uy + 4, it("L") + '<tspan class="sub" dy="2">' +
                 a[0] + "</tspan>"));
      });
      d = at(r, v.p).map(function (z) { return z / UNIT; });
      out.push('<circle class="dot-a" cx="' + f(sx(d)) + '" cy="' + f(sy(d)) + '" r="3.6"' +
               (front(d) ? "" : ' fill-opacity="0.45"') + "/>");
      return out.join("");
    },
  };
})());
