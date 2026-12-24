/* F1, chapter 11, fig:phe-drops. A drop of water on wax, from the equation of Young and Laplace as in
   figs/F1/_f1_11.py (drop, drop_of_width): dx/ds = cos phi, dz/ds = sin phi, dphi/ds = 2/b + z/l_c^2 - sin(phi)/x,
   with z measured down from the top and the contact angle 105 degrees. The reader sets the widest half width a; the
   figure finds the radius of curvature b at the top by bisection and draws the drop to a scale that fits it, with a
   scale bar and the thickness 2 l_c sin(theta/2) of a wide puddle dashed. A small drop is a part of a sphere, and a
   drop much wider than l_c = 2.73 mm is a flat puddle. At the start value, 2 mm, the drop is the second of the
   still picture, 2.18 mm high. */
phbFigure("phe-drop-shape", (function () {
  var W = 400, H = 220, CX = 200, YW = 168, WMAX = 200, HMAX = 110;
  var LC = Math.sqrt(0.0728 / (998 * 9.80665)) * 1000;       // the capillary length of water, mm
  var TH = 105 * Math.PI / 180, PUDDLE = 2 * LC * Math.sin(TH / 2);
  function profile(b) {                                      // the points (x, z) in units of l_c, for the top radius b
    var ds = Math.min(b, 1) / 60, x = 1e-9 * Math.min(b, 1), z = 0, p = x / b, pts = [[0, 0]], i;
    function rhs(x, z, p) { return [Math.cos(p), Math.sin(p), 2 / b + z - (x > 0 ? Math.sin(p) / x : 1 / b)]; }
    for (i = 0; i < 40000; i++) {
      var k1 = rhs(x, z, p), k2 = rhs(x + ds / 2 * k1[0], z + ds / 2 * k1[1], p + ds / 2 * k1[2]);
      var k3 = rhs(x + ds / 2 * k2[0], z + ds / 2 * k2[1], p + ds / 2 * k2[2]);
      var k4 = rhs(x + ds * k3[0], z + ds * k3[1], p + ds * k3[2]);
      var nx = x + ds / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]);
      var nz = z + ds / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]);
      var np = p + ds / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]);
      if (np >= TH) {
        var u = (TH - p) / (np - p);
        pts.push([x + u * (nx - x), z + u * (nz - z)]);
        return pts;
      }
      x = nx; z = nz; p = np;
      pts.push([x, z]);
    }
    return pts;
  }
  function widest(pts) { return pts.reduce(function (s, q) { return Math.max(s, q[0]); }, 0); }
  function ofWidth(a) {                                      // the profile with the widest half width a (in l_c)
    var lo = Math.log(a / 10), hi = Math.log(a * 1e12), i;
    for (i = 0; i < 48; i++) {
      var mid = (lo + hi) / 2;
      if (widest(profile(Math.exp(mid))) > a) hi = mid; else lo = mid;
    }
    return profile(Math.exp((lo + hi) / 2));
  }
  var cache = {};
  function shape(amm) {
    var key = amm.toFixed(3);
    if (!cache[key]) cache[key] = ofWidth(amm / LC);
    return cache[key];
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function dec(x, n, en) { var s = x.toFixed(n); return en ? s : s.replace(".", ","); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pts = shape(v.a), h = pts[pts.length - 1][1] * LC, bo = Math.pow(v.a / LC, 2);
      return { a: v.a, h: h, bo: bo, ratio: h / v.a, puddle: h / PUDDLE,
        say: bo < 0.1 ? "cap" : bo < 10 ? "middle" : "puddle" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var pts = shape(v.a), s = Math.min(WMAX / (2 * v.a), HMAX / m.h);   // px for each mm
      var right = pts.map(function (q) { return [CX + q[0] * LC * s, YW - m.h * s + q[1] * LC * s]; });
      var left = right.slice().reverse().map(function (q) { return [2 * CX - q[0], q[1]]; });
      var d = left.concat(right).map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ");
      var base = right[right.length - 1][0] - CX;
      out.push('<rect class="fill-grid" x="20" y="' + f(YW) + '" width="' + (W - 40) + '" height="12"/>');
      out.push(ln("axis", 20, YW, W - 20, YW));
      out.push('<polygon class="soft" points="' + d + '" style="stroke-width:1.6"/>');
      out.push(tx("lab", 24, YW + 26, en ? "wax" : "sáp", "start"));
      // the height of the drop at the right, and the thickness of a wide puddle dashed when it fits
      var xh = CX + v.a * s + 14, yt = YW - m.h * s;
      out.push(ln("tick", xh, YW, xh, yt), ln("tick", xh - 3, yt, xh + 3, yt));
      out.push(tx("lab", xh + 5, (YW + yt) / 2 + 4, it("h"), "start"));
      if (PUDDLE * s < YW - 50) {
        var yp = YW - PUDDLE * s;
        out.push(ln("ref", 20, yp, CX - Math.max(base, v.a * s) - 6, yp));
        out.push(tx("lab", 22, yp - 5, "2" + it("ℓ") + sub("c") + " sin(" + it("θ") + "/2)", "start"));
      }
      // a scale bar of a round length
      var bars = [0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20], bar = bars[0];
      bars.forEach(function (b) { if (b * s <= 110) bar = b; });
      out.push(ln("line", W - 30 - bar * s, 22, W - 30, 22, "stroke-width:2"));
      out.push(tx("lab", W - 30 - bar * s / 2, 16, dec(bar, bar < 0.1 ? 2 : bar < 1 ? 1 : 0, en) + " mm"));
      out.push(tx("lab", 24, 22, "Bo = " + dec(m.bo, m.bo < 1 ? 3 : m.bo < 10 ? 2 : 1, en), "start"));
      out.push(tx("lab", 24, 40, it("h") + " = " + dec(m.h, 2, en) + " mm", "start"));
      return out.join("");
    },
  };
})());
