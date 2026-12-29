/* M3, chapter 7, fig:rgd-cones. The free symmetric top with the moments I, I and I3 = r I, seen from the azimuth -75
   degrees and the elevation 14 degrees as in the still picture, figs/M3/m3-07-cones.py. L is fixed and upright; the
   axis e3 leans the angle theta from it, in the plane that has turned the angle phi round L. omega lies in the same
   plane at the angle theta_omega from e3, with tan theta_omega = r tan theta (@eq:rgd-omega-split). The space cone
   round L has the half angle |theta - theta_omega|, the body cone round e3 the half angle theta_omega; both are drawn
   with sides of length 1.5, and they touch along omega. Each cone is drawn as the hull of its tip and its rim. The dashed ring is the path of the tip of e3 round L. The
   rates follow from @eq:rgd-body-wobble and @eq:rgd-space-wobble with L cos theta = I3 omega_3: Omega_s / omega_3 =
   r / cos theta and Omega_b / omega_3 = r - 1. */
phbFigure("rgd-free-top", (function () {
  var S = 1.5, LA = 1.9, W = 320, HT = 250, CX = 160, CY = 152, SC = 62, D = Math.PI / 180;
  var az = -75 * D, el = 14 * D;
  var eye = [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)];
  var rn = Math.hypot(eye[0], eye[1]), right = [-eye[1] / rn, eye[0] / rn, 0];
  var up = [eye[1] * right[2] - eye[2] * right[1], eye[2] * right[0] - eye[0] * right[2],
            eye[0] * right[1] - eye[1] * right[0]];
  function f(x) { return Number(x).toFixed(2); }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var n = Math.hypot(a[0], a[1], a[2]); return [a[0] / n, a[1] / n, a[2] / n]; }
  function P(p) { return [CX + SC * dot(p, right), CY - SC * dot(p, up)]; }
  function pts(ps) { return ps.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the three directions for the inputs: L upright, e3 and omega in the plane at the angle phi round L
  function geometry(v) {
    var th = v.th * D, tw = Math.atan(v.r * Math.tan(th)), a = th - tw, ph = v.ph * D;
    var h = [Math.cos(ph), Math.sin(ph), 0];
    return { tw: tw, a: a, L: [0, 0, 1], e3: [Math.sin(th) * h[0], Math.sin(th) * h[1], Math.cos(th)],
             w: [Math.sin(a) * h[0], Math.sin(a) * h[1], Math.cos(a)] };
  }
  function hull(ps) {
    var s = ps.slice().sort(function (p, q) { return p[0] - q[0] || p[1] - q[1]; }), lo = [], hi = [], i;
    function turn(o, a, b) { return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); }
    for (i = 0; i < s.length; i++) {
      while (lo.length >= 2 && turn(lo[lo.length - 2], lo[lo.length - 1], s[i]) <= 0) lo.pop();
      lo.push(s[i]);
    }
    for (i = s.length - 1; i >= 0; i--) {
      while (hi.length >= 2 && turn(hi[hi.length - 2], hi[hi.length - 1], s[i]) <= 0) hi.pop();
      hi.push(s[i]);
    }
    return lo.slice(0, -1).concat(hi.slice(0, -1));
  }
  function cone(axis, half, cls) {
    var p = cross(axis, [0, 1, 0]), q, rim = [], k, s;
    p = Math.hypot(p[0], p[1], p[2]) > 1e-9 ? unit(p) : [1, 0, 0];
    q = cross(axis, p);
    for (k = 0; k < 72; k++) {
      s = 2 * Math.PI * k / 72;
      rim.push(P([0, 1, 2].map(function (j) {
        return S * (Math.cos(half) * axis[j] + Math.sin(half) * (Math.cos(s) * p[j] + Math.sin(s) * q[j]));
      })));
    }
    return '<polygon class="' + cls + '" fill-opacity="0.7" points="' + pts(hull(rim.concat([P([0, 0, 0])]))) + '"/>' +
      '<polygon class="muted" points="' + pts(rim) + '"/>';
  }
  function arrow(dir, cls, head) {
    var a = P([0, 0, 0]), b = P(dir.map(function (z) { return LA * z; })), d = Math.hypot(b[0] - a[0], b[1] - a[1]);
    var ux = (b[0] - a[0]) / d, uy = (b[1] - a[1]) / d;
    return '<line class="' + cls + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(b[0] - 6 * ux) + '" y2="' +
      f(b[1] - 6 * uy) + '"/><polygon class="' + head + '" points="' + pts([b, [b[0] - 8 * ux + 3.5 * uy,
      b[1] - 8 * uy - 3.5 * ux], [b[0] - 8 * ux - 3.5 * uy, b[1] - 8 * uy + 3.5 * ux]]) + '"/>';
  }
  function tip(dir, dy) { var b = P(dir.map(function (z) { return (LA + 0.14) * z; })); return [b[0], b[1] + dy]; }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var g = geometry(v), m = { thw: g.tw / D, sp: Math.abs(g.a) / D, bd: g.tw / D };
      m.os = v.r / Math.cos(v.th * D);
      m.ob = v.r - 1;
      m.say = Math.abs(v.r - 1) < 1e-9 ? "sphere" : v.r < 1 ? "long" : "flat";
      return m;
    },
    draw: function (v, m, t) {
      var g = geometry(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], p;
      out.push(cone(g.L, Math.abs(g.a), "fill-grid"), cone(g.e3, g.tw, "fill-soft"));
      // the path of the tip of e3 round L
      p = [];
      for (var k = 0; k < 72; k++) {
        p.push(P([LA * Math.sin(v.th * D) * Math.cos(k * 5 * D), LA * Math.sin(v.th * D) * Math.sin(k * 5 * D),
                  LA * Math.cos(v.th * D)]));
      }
      out.push('<polygon class="ref" points="' + pts(p) + '"/>');
      out.push(arrow(g.L, "line", "fill-ink"), arrow(g.e3, "line", "fill-ink"), arrow(g.w, "path", "fill-a"));
      p = tip(g.L, 2);
      out.push(tx("lab", p[0], p[1], '<tspan font-weight="700">L</tspan>'));
      // the labels of e3 and omega go to the side of L that their arrows are on; when the two tips lie close (a long
      // body with a small theta_omega), omega lies between e3 and L, and its label goes to the L side of its arrow;
      // when that side is too close to L as well, the label of omega stands one line above the label of e3
      var qe = tip(g.e3, 4), qw = tip(g.w, 4), near = Math.hypot(qe[0] - qw[0], qe[1] - qw[1]) < 18 && v.r < 1;
      var crowd = near && Math.abs(qw[0] - CX) < 16;
      if (crowd) qw = [qe[0], Math.min(qe[1], qw[1]) - 11];
      [[qe, "lab", '<tspan font-weight="700">e</tspan><tspan class="sub" dy="2">3</tspan>', false],
       [qw, "lab a", '<tspan class="it" font-weight="700">ω</tspan>', near && !crowd]].forEach(function (n) {
        var q = n[0], s = q[0] < CX ? -1 : 1;
        if (n[3]) s = -s;
        if (Math.abs(q[0] - CX) > 1) out.push(tx(n[1], q[0] + 3 * s, q[1], n[2], s < 0 ? "end" : "start"));
      });
      return out.join("");
    },
  };
})());
