/* E1, chapter 8, fig:bsv-element. (a) A current element I dl on the curved wire y = 0.35 t^2 - 0.2 t, x = t, for t
   from -1.2 to 1.4, the vector r from the element to the point P, the angle theta between dl and r, and dB at P, into
   or out of the page; (b) dB at a fixed distance against theta, sin theta, with the mark at the theta of the element.
   All as in figs/E1/e1-08-element.py, where the element sits at t = 0.2 and P at (1.5, -1.0): the start values. The
   reader moves P and the element. Near P most elements give a field into the page; an element far along the wire can
   give a field out of the page, and the say text tells which. The readout adds up the fields of the elements,
   eq:bsv-law: the wire is cut into 26 elements of the length 0.1 in t, and each element is summed by the midpoint rule
   with 200 steps, (dl x r)_z/r^3 in units of mu0 I/(4 pi) per unit of the drawing. It gives theta, sin theta, and the
   share of the chosen element in the field of the whole wire at P. */
phbFigure("biotsavart", (function () {
  var T0 = -1.2, T1 = 1.4, NEL = 26, SUB = 200;
  var S = 48, XA = 74, YA = 64, W = 456, H = 190;
  var GX0 = 262, GX1 = GX0 + 3.6 * 48, GY0 = 138, GH = 2.0 * 48;

  function X(x) { return XA + S * x; }
  function Y(y) { return YA - S * y; }
  function GX(th) { return GX0 + (GX1 - GX0) * th / 180; }
  function GY(y) { return GY0 - GH * y / 1.1; }
  function wire(t) { return [t, 0.35 * t * t - 0.2 * t]; }
  function dir(t) { var dx = 1, dy = 0.7 * t - 0.2, n = Math.sqrt(dx * dx + dy * dy); return [dx / n, dy / n]; }
  // the field at p of the wire from ta to tb, (dl x r)_z / r^3 summed by the midpoint rule; negative is into the page
  function field(ta, tb, p, n) {
    var k, h = (tb - ta) / n, b = 0;
    for (k = 0; k < n; k++) {
      var t = ta + (k + 0.5) * h, w = wire(t), dl = [h, (0.7 * t - 0.2) * h], rx = p[0] - w[0], ry = p[1] - w[1];
      var r = Math.sqrt(rx * rx + ry * ry);
      b += (dl[0] * ry - dl[1] * rx) / (r * r * r);
    }
    return b;
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function pl(c, pts, extra) {
    return '<polyline class="' + c + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, hc, a, b, hl) {
    var n = Math.sqrt((b[0] - a[0]) * (b[0] - a[0]) + (b[1] - a[1]) * (b[1] - a[1])), ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n;
    var h = Math.min(hl || 6, 0.6 * n), w = h * 0.5, bx = b[0] - ux * h, by = b[1] - uy * h;
    return ln(c, a[0], a[1], bx, by) + '<polygon class="' + hc + '" points="' + f(b[0]) + "," + f(b[1]) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  function angle(t, p) {
    var s = wire(t), d = dir(t), rx = p[0] - s[0], ry = p[1] - s[1], r = Math.sqrt(rx * rx + ry * ry);
    return Math.acos(Math.max(-1, Math.min(1, (d[0] * rx + d[1] * ry) / r))) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = [v.px, v.py], th = angle(v.t, p), total = field(T0, T1, p, NEL * SUB);
      var e = field(v.t - 0.05, v.t + 0.05, p, SUB);
      // e and total are negative into the page; total stays into the page for every P of the sliders
      return { px: v.px, py: v.py, t: v.t, theta: th, s: Math.sin(th * Math.PI / 180), share: 100 * e / total,
        part: Math.abs(100 * e / total), B: -total, say: e <= 0 ? "into" : "out" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var p = [v.px, v.py], s = wire(v.t), d = dir(v.t), pts = [];
      // (a) the wire, the element, r, theta and dB at P
      for (k = 0; k <= 80; k++) { var w = wire(T0 + (T1 - T0) * k / 80); pts.push([X(w[0]), Y(w[1])]); }
      out.push(pl("line", pts));
      var a0 = [X(s[0] - 0.05 * d[0]), Y(s[1] - 0.05 * d[1])], a1 = [X(s[0] + 0.45 * d[0]), Y(s[1] + 0.45 * d[1])];
      out.push(arrow("path", "fill-a", a0, a1));
      var ps = [X(s[0]), Y(s[1])], pp = [X(p[0]), Y(p[1])];
      out.push(arrow("vel", "vel head", ps, pp, 7));
      var rx = pp[0] - ps[0], ry = pp[1] - ps[1], rn = Math.sqrt(rx * rx + ry * ry);
      // the angle theta from dl to r, on the screen (y down)
      var aD = Math.atan2(-d[1], d[0]), aR = Math.atan2(ry, rx), arc = [], rr = 14, n = 20;
      var da = aR - aD;
      while (da > Math.PI) da -= 2 * Math.PI;
      while (da < -Math.PI) da += 2 * Math.PI;
      for (k = 0; k <= n; k++) { var a = aD + da * k / n; arc.push([ps[0] + rr * Math.cos(a), ps[1] + rr * Math.sin(a)]); }
      out.push(pl("line", arc, ' stroke-width="1"'));
      var am = aD + da / 2;
      // labels: I dl and r on the sides away from the angle, theta inside a wide angle and beyond r for a narrow one
      var sg = da >= 0 ? 1 : -1, an = aD - sg * Math.PI / 2;
      out.push(tx("lab a", Math.max(14, ps[0] + 14 * Math.cos(aD) + 13 * Math.cos(an)), ps[1] + 14 * Math.sin(aD) +
        13 * Math.sin(an) + 4, it("I") + " d" + bold("ℓ")));
      // the label of r goes to the place, on either side of r, that is farthest from the wire and the labels at P
      var best = null, obst = pts.concat([pp, [pp[0] + 14, pp[1]], [pp[0] + 26, pp[1]], [pp[0] + 20, pp[1] - 8], [pp[0], pp[1] + 14], ps]);
      [0.45, 0.55, 0.65].forEach(function (u) {
        [-1, 1].forEach(function (side) {
          var q = [ps[0] + u * rx - side * 10 * ry / rn, ps[1] + u * ry + side * 10 * rx / rn], dmin = 1e9;
          obst.forEach(function (w) { dmin = Math.min(dmin, Math.hypot(w[0] - q[0], w[1] - q[1])); });
          if (!best || dmin > best[2] + 0.5) best = [q[0], q[1], dmin];
        });
      });
      out.push(tx("lab", best[0], best[1] + 4, bold("r")));
      if (Math.abs(da) >= 0.5) out.push(tx("lab", ps[0] + 23 * Math.cos(am), ps[1] + 23 * Math.sin(am) + 4, it("θ")));
      else out.push(tx("lab", ps[0] + 28 * Math.cos(aR + sg * 0.45), ps[1] + 28 * Math.sin(aR + sg * 0.45) + 4, it("θ")));
      // dB at P: a cross into the page, a dot out of the page
      out.push('<circle class="soft" cx="' + f(pp[0]) + '" cy="' + f(pp[1]) + '" r="5.5"/>');
      if (m.say === "into") {
        out.push(ln("force", pp[0] - 2.6, pp[1] - 2.6, pp[0] + 2.6, pp[1] + 2.6), ln("force", pp[0] - 2.6, pp[1] + 2.6, pp[0] + 2.6, pp[1] - 2.6));
      } else {
        out.push('<circle class="dot-a" cx="' + f(pp[0]) + '" cy="' + f(pp[1]) + '" r="1.8"/>');
      }
      out.push(tx("lab a", pp[0] + 12, pp[1] + 4, "d" + bold("B"), "start"), tx("lab", pp[0], pp[1] + 18, "P"));
      out.push(tx("num", X(0.4), H - 6, vi ? "(a) một phần tử dòng điện" : "(a) one current element"));
      // (b) the size against the angle
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("grid", GX0, GY(y), GX1, GY(y)), tx("num", GX0 - 5, GY(y) + 3.5, t.num(y, y === 0.5 ? 1 : 0), "end"));
      });
      [0, 45, 90, 135, 180].forEach(function (x) {
        out.push(ln("grid", GX(x), GY(0), GX(x), GY(1.1)), tx("num", GX(x), GY(0) + 13, x + (x ? "°" : "")));
      });
      out.push(ln("axis", GX0, GY0, GX1 + 12, GY0), ln("axis", GX0, GY0, GX0, GY(1.1) - 8));
      out.push(tx("lab", GX1 + 14, GY0 - 4, it("θ"), "start"));
      out.push(tx("lab", GX0, GY(1.1) - 13, "d" + it("B") + "/d" + it("B") + '<tspan class="sub" dy="3">max</tspan><tspan dy="-3">\u200b</tspan>'));
      var c = [];
      for (k = 0; k <= 180; k += 2) c.push([GX(k), GY(Math.sin(k * Math.PI / 180))]);
      out.push(pl("path", c));
      var mx = GX(m.theta), my = GY(m.s);
      out.push(ln("ref", mx, my, mx, GY0), '<circle class="dot" cx="' + f(mx) + '" cy="' + f(my) + '" r="2.6"/>');
      out.push(tx("lab a", GX(138), GY(0.86), "sin " + it("θ"), "start"));
      out.push(tx("num", (GX0 + GX1) / 2, H - 6, vi ? "(b) độ lớn theo góc" : "(b) the size against the angle"));
      return out.join("");
    },
  };
})());
