/* A1, chapter 2, fig:ems-eratosthenes. The measurement of Eratosthenes, as figs/A1/a1-02-eratosthenes.py: a cut
   through the Earth along one meridian, north on the left, with parallel rays of the Sun coming down from above. The
   reader sets the angle of the noon Sun from the zenith at each of two cities, z1 and z2 (positive when the Sun is
   south of the zenith and the shadow points north), and the arc s between their parallels along a meridian. The
   angle z of a city is its angle at the centre from the point where the Sun is overhead (eq:ems-noon-zenith,
   z = phi - delta_sun), so a city stands on the circle at the angle z from the top. A pointer of the length G at the
   city casts the shadow G tan z along the ground. The two verticals meet at the centre at the angle
   Delta theta = |z2 - z1|, the difference of the two angles when the shadows point the same way and their sum when
   the Sun is overhead between the cities. The circumference is C = (360 / Delta theta) s (eq:ems-circumference),
   in the unit of s. The model also gives the noon shadow of a stick 1 m tall at each city, |tan z|. The drawing is
   not to scale: as in the still it opens the angles 10/3 times (7.2 degrees drawn as 24) and makes the pointers 0.4
   of the radius of the Earth; when a city is more than 15 degrees from the point under the Sun the factor drops so
   that no city is drawn more than 50 degrees from the top. At the start values, z1 = 0 (Syene), z2 = 7.2 degrees
   (Alexandria) and s = 5000 stadia, the picture is the still picture, and C = 250000 stadia. */
phbFigure("ems-eratosthenes", (function () {
  var W = 600, H = 300, CX = 300, CY = 180, R = 100, D = Math.PI / 180;
  var G = 0.4, TOP = 1.65, OPEN = 10 / 3, MAXA = 50;
  // the pairs of cities of the text, as (z1, z2): their names on the drawing in English and in Vietnamese
  var NAMED = [[0, 7.2, "Syene", "Syene", "Alexandria", "Alexandria"],
    [11.09, 21.31, "Ho Chi Minh City", "TP Hồ Chí Minh", "Hanoi", "Hà Nội"],
    [19.239, 29.455, "Ho Chi Minh City", "TP Hồ Chí Minh", "Hanoi", "Hà Nội"],
    [10.259, 23.025, "Cần Thơ", "Cần Thơ", "Hà Giang", "Hà Giang"]];

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return CX + R * x; }
  function Y(y) { return CY - R * y; }
  function unit(deg) { return [Math.cos(deg * D), Math.sin(deg * D)]; }
  function ln(c, p, q, extra) {
    return '<line class="' + c + '" x1="' + f(X(p[0])) + '" y1="' + f(Y(p[1])) + '" x2="' + f(X(q[0])) + '" y2="' +
      f(Y(q[1])) + '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function zsub(i) { return it("z") + '<tspan class="sub" dy="3">' + i + "</tspan>"; }
  // an arc of the radius r px about the point (cx, cy) in px, from the angle a0 to a1 (degrees, counterclockwise)
  function arc(c, cx, cy, r, a0, a1, extra) {
    var p = [], n = Math.max(8, Math.ceil(Math.abs(a1 - a0) / 3));
    for (var j = 0; j <= n; j++) {
      var a = (a0 + (a1 - a0) * j / n) * D;
      p.push(f(cx + r * Math.cos(a)) + "," + f(cy - r * Math.sin(a)));
    }
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"' + (extra || "") + "/>";
  }
  // a ray of the Sun down to the point q (in radii), with its head
  function ray(x, y0, q) {
    var x1 = X(x), y1 = Y(q[1]);
    return '<line class="path" x1="' + f(x1) + '" y1="' + f(Y(y0)) + '" x2="' + f(x1) + '" y2="' + f(y1 - 6) +
      '" style="stroke-width:1"/>' + '<polygon class="fill-a" points="' + f(x1) + "," + f(y1) + " " + f(x1 - 3) +
      "," + f(y1 - 7) + " " + f(x1 + 3) + "," + f(y1 - 7) + '"/>';
  }
  function wid(n) { return 5.6 * n + 2; }
  function names(z1, z2, vi) {
    for (var i = 0; i < NAMED.length; i++) {
      var p = NAMED[i], j = vi ? 1 : 0;
      if (Math.abs(z1 - p[0]) < 5e-4 && Math.abs(z2 - p[1]) < 5e-4) return [p[2 + j], p[4 + j]];
      if (Math.abs(z2 - p[0]) < 5e-4 && Math.abs(z1 - p[1]) < 5e-4) return [p[4 + j], p[2 + j]];
    }
    return vi ? ["thành phố 1", "thành phố 2"] : ["city 1", "city 2"];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z1 = v.z1, z2 = v.z2, dth = Math.abs(z2 - z1);
      var say = dth === 0 ? "same" : z1 === 0 || z2 === 0 ? "overhead" : z1 > 0 && z2 > 0 ? "north"
        : z1 < 0 && z2 < 0 ? "south" : "apart";
      return { z1: z1, z2: z2, s: v.s, dth: dth, C: dth > 0 ? 360 / dth * v.s : null,
        sh1: Math.abs(Math.tan(z1 * D)), sh2: Math.abs(Math.tan(z2 * D)), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var big = Math.max(Math.abs(v.z1), Math.abs(v.z2)), k = big > MAXA / OPEN ? MAXA / big : OPEN;
      var nm = names(v.z1, v.z2, vi);
      // each city: the angle a as drawn from the top (positive to the north, on the left), the foot P on the circle,
      // the top T of the pointer, the ground toward the north tn, and the tip of the shadow, u = G tan a along tn
      var cs = [v.z1, v.z2].map(function (z, i) {
        var a = k * z, U = unit(90 + a), tn = unit(180 + a), u = G * Math.tan(a * D);
        return { z: z, a: a, U: U, P: U, T: [(1 + G) * U[0], (1 + G) * U[1]], tn: tn, u: u, name: nm[i], i: i + 1,
          tip: [U[0] + u * tn[0], U[1] + u * tn[1]] };
      });
      var L = cs[0].a >= cs[1].a ? cs[0] : cs[1], Rt = L === cs[0] ? cs[1] : cs[0];   // the city on the left, on the right

      out.push('<circle class="line" cx="' + CX + '" cy="' + CY + '" r="' + R + '" style="stroke-width:1"/>');
      // the arc s between the cities, the verticals from the centre and the angle at the centre
      var a0 = 90 + Rt.a, a1 = 90 + L.a, mid = (a0 + a1) / 2;
      if (a1 > a0) {
        out.push(arc("line", CX, CY, R, a0, a1, ' style="stroke-width:2.2"'));
        out.push(tx("lab it", X(0.86 * Math.cos(mid * D)), Y(0.86 * Math.sin(mid * D)) + 4, "s"));
        out.push(arc("muted", CX, CY, 40, a0, a1));
        out.push(tx("lab", X(0.6 * Math.cos(mid * D)), Y(0.6 * Math.sin(mid * D)) + 4, "Δ" + it("θ")));
      }
      cs.forEach(function (c) { out.push(ln("ref", [0, 0], c.P)); });
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="2.5"/>');
      out.push(tx("lab", CX, CY + 15, vi ? "tâm Trái Đất" : "centre of the Earth"));

      // the names of the cities: the left one beside the top of its pointer, the right one above right of it
      var boxes = [];
      [L, Rt].forEach(function (c) {
        var w = wid(c.name.length), x = X(c.T[0]), y = Y(c.T[1]);
        if (c === L && L.a > Rt.a) {
          out.push(tx("lab", x - 6, y + 4, c.name, "end"));
          boxes.push([x - 6 - w, x - 6]);
        } else {
          out.push(tx("lab", x + 4, y - 6, c.name, "start"));
          boxes.push([x + 4, x + 4 + w]);
        }
      });
      // the rays of the Sun: one over the top of each pointer, down to the tip of its shadow, and two free rays that
      // meet the ground clear of the pointers, the shadows and the names
      var xs = [];
      cs.forEach(function (c) {
        out.push(ray(c.T[0], TOP, [c.T[0], c.T[1] + 0.02]), ln("path", c.T, c.tip, ' style="stroke-width:1"'));
        xs.push(c.T[0]);
      });
      var free = [-0.19, 0.95, 0.38, -0.38, 0.76, 0.19, -0.76, -0.95], nfree = 0;
      free.forEach(function (x) {
        if (nfree >= 2) return;
        var clash = cs.some(function (c) {
          var lo = Math.min(c.P[0], c.T[0], c.tip[0]) - 0.08, hi = Math.max(c.P[0], c.T[0], c.tip[0]) + 0.08;
          return x > lo && x < hi;
        }) || boxes.some(function (b) { return X(x) > b[0] - 3 && X(x) < b[1] + 3; });
        if (clash) return;
        out.push(ray(x, TOP, [x, Math.sqrt(1 - x * x)]));
        xs.push(x);
        nfree++;
      });
      var xr = Math.max.apply(null, xs);
      out.push(tx("lab a", X(xr) + 4, Y(TOP - 0.08) + 4, vi ? "các tia song song của Mặt Trời" : "parallel rays of the Sun",
        "start"));

      // the ground, the shadows and the pointers
      var longest = Math.abs(cs[0].u) >= Math.abs(cs[1].u) ? cs[0] : cs[1];
      cs.forEach(function (c) {
        var none = c.z === 0, other = c === L ? Rt : L;
        var south = none ? (other.a > c.a ? 0.3 : 0.12) : Math.max(0.08, -c.u + 0.04);
        var north = none ? (other.a > c.a ? 0.12 : 0.3) : Math.max(0.12, c.u + 0.04);
        out.push(ln("line", [c.P[0] - south * c.tn[0], c.P[1] - south * c.tn[1]],
          [c.P[0] + north * c.tn[0], c.P[1] + north * c.tn[1]], ' style="stroke-width:1.2"'));
        if (!none) out.push(ln("muted", c.P, c.tip, ' style="stroke-width:3"'));
        out.push(ln("line", c.P, c.T, ' style="stroke-width:1.6"'));
        if (none) {
          // "no shadow" on the ground beside the foot, on the side away from the other city
          var sx = other.a > c.a ? 1 : -1;
          out.push(tx("lab", X(c.P[0]) + sx * 12, Y(c.P[1]) - 6, vi ? "không có bóng" : "no shadow", sx > 0 ? "start" : "end"));
        } else if (c === longest) {
          var q = [c.P[0] + (c.u + (c.u > 0 ? 0.02 : -0.02)) * c.tn[0], c.P[1] + (c.u + (c.u > 0 ? 0.02 : -0.02)) * c.tn[1]];
          var left = q[0] < c.P[0];
          out.push(tx("lab", X(q[0]) + (left ? -3 : 3), Y(q[1]) + 4, vi ? "bóng" : "shadow", left ? "end" : "start"));
        }
        // the angle z between the ray and the pointer at the top of the pointer
        if (Math.abs(c.a) >= 1) {
          var xt = X(c.T[0]), yt = Y(c.T[1]);
          out.push(arc("muted", xt, yt, 24, 270, 270 + c.a));
          out.push(tx("lab", xt + (c.a > 0 ? -5 : 5), yt + 28, zsub(c.i), c.a > 0 ? "end" : "start"));
        }
      });

      // the numbers, inside the circle as in the still, and the scale of the drawing in the corner
      out.push(tx("lab", CX, Y(-0.45) + 4, "Δ" + it("θ") + " = " + t.num(m.dth, 3) + "°"));
      out.push(tx("lab", CX, Y(-0.61) + 4, it("s") + " = " + t.num(v.s, 0)));
      out.push(tx("lab", CX, Y(-0.77) + 4, it("C") + " = " + t.num(m.C, 0)));
      out.push(tx("num", W - 8, H - 8, Math.abs(k - 1) < 0.05 ? (vi ? "không theo tỉ lệ" : "not to scale") : k < 1 ?
        (vi ? "không theo tỉ lệ: các góc được vẽ bằng " : "not to scale: the angles are drawn at ") +
        t.num(k, 1) + (vi ? " lần góc thật" : " of their true size") :
        (vi ? "không theo tỉ lệ: các góc được vẽ lớn gấp " : "not to scale: the angles are drawn ") +
        t.num(k, 1) + (vi ? " lần" : " times as large"), "end"));
      return out.join("");
    },
  };
})());
