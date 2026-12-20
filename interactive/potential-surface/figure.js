/* E1, chapter 4, fig:pot-point-surface. The potential V = kq/r of a positive point charge, in units with kq = 1, as a
   surface over the plane, seen from the azimuth -62 degrees and the elevation 24 degrees, as in the still picture,
   figs/E1/e1-04-point-surface.py. The height of the drawing is 0.75 V, from r = 2 in to r = 0.4, where the surface
   is cut flat at V = 2.5. The cells of a polar grid are drawn from back to front, each filled with the paper, so the
   near parts cover the far parts. The rings of V = 0.75, 1, ..., 2.25 are grey on the surface and dashed on the floor
   below. The ring of the reader's level V, at r = 1/V, is red; there the field is E = 1/r^2 = V^2. */
phbFigure("potential-surface", (function () {
  var S = 0.75, LEVELS = [0.75, 1, 1.25, 1.5, 1.75, 2, 2.25], VMAX = 2.5, RMAX = 2, FLOOR = -1.7;
  var SC = 64, CX = 156, CY = 150, W = 330, H = 316, NT = 48;
  var az = -62 * Math.PI / 180, el = 24 * Math.PI / 180;
  var eye = [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)];
  var rn = Math.hypot(eye[0], eye[1]), right = [-eye[1] / rn, eye[0] / rn, 0];
  var up = [eye[1] * right[2] - eye[2] * right[1], eye[2] * right[0] - eye[0] * right[2], eye[0] * right[1] - eye[1] * right[0]];

  function f(x) { return Number(x).toFixed(2); }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function P(r, t, z) { return [r * Math.cos(t), r * Math.sin(t), z === undefined ? S / r : z]; }
  function scr(p) { return f(CX + SC * dot(p, right)) + "," + f(CY - SC * dot(p, up)); }
  function pts(ps) { return ps.map(scr).join(" "); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ring(r, z) {
    var out = [];
    for (var k = 0; k < NT; k++) out.push(P(r, 2 * Math.PI * k / NT, z));
    return out;
  }
  function r6(x) { return Math.round(x * 1e6) / 1e6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { V: v.V, r: 1 / v.V, E: v.V * v.V, say: "ring" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var live = r6(1 / v.V), grey = {}, rs = {}, k;
      LEVELS.forEach(function (l) { if (Math.abs(l - v.V) > 1e-9) grey[r6(1 / l)] = true; });
      for (k = 0; k < 15; k++) rs[r6(1 / VMAX + (RMAX - 1 / VMAX) * k / 14)] = true;
      Object.keys(grey).forEach(function (r) { rs[r] = true; });
      rs[live] = true;
      var RS = Object.keys(rs).map(Number).sort(function (a, b) { return a - b; });
      // the floor: the edge, the grey contour lines, the red one and the foot of the charge
      out.push('<polygon class="muted" points="' + pts(ring(RMAX + 0.2, FLOOR)) + '"/>');
      Object.keys(grey).forEach(function (r) {
        out.push('<polygon class="muted" stroke-dasharray="3 2" points="' + pts(ring(Number(r), FLOOR)) + '"/>');
      });
      out.push('<polygon class="path" stroke-dasharray="4 2.5" points="' + pts(ring(live, FLOOR)) + '"/>');
      var foot = scr(P(0, 0, FLOOR)).split(",").map(Number);
      out.push('<circle class="dot-a" cx="' + f(foot[0]) + '" cy="' + f(foot[1]) + '" r="2.4"/>');
      out.push(tx("lab a", foot[0], foot[1] + 15, "+" + it("q")));
      // the surface, cell by cell from back to front, with the rings drawn on the edges of the cells
      var items = [];
      for (var i = 0; i + 1 < RS.length; i++) {
        for (k = 0; k < NT; k++) {
          var t0 = 2 * Math.PI * k / NT, t1 = 2 * Math.PI * (k + 1) / NT, r0 = RS[i], r1 = RS[i + 1];
          var q = [P(r0, t0), P(r1, t0), P(r1, t1), P(r0, t1)];
          items.push([(dot(q[0], eye) + dot(q[1], eye) + dot(q[2], eye) + dot(q[3], eye)) / 4, q, r0, r1]);
        }
      }
      items.sort(function (a, b) { return a[0] - b[0]; });
      items.forEach(function (c) {
        var s = pts(c[1]);
        out.push('<polygon class="bg" points="' + s + '"/><polygon class="muted" opacity="0.4" points="' + s + '"/>');
        [[c[2], [c[1][0], c[1][3]]], [c[3], [c[1][1], c[1][2]]]].forEach(function (e) {
          if (e[0] === live) out.push('<polyline class="path" points="' + pts(e[1]) + '"/>');
          else if (grey[e[0]]) out.push('<polyline class="muted" points="' + pts(e[1]) + '"/>');
        });
      });
      // the flat cap at r = 0.4
      var cap = pts(ring(RS[0]));
      out.push('<polygon class="bg" points="' + cap + '"/><polygon class="muted" points="' + cap + '"/>');
      var top = scr(P(0, 0, S * VMAX)).split(",").map(Number);
      out.push(tx("lab", top[0], top[1] - 14, it("V") + " = " + it("kq") + "/" + it("r")));
      // the name of the red ring, beside its point farthest to the right on the screen
      var best = null;
      ring(live).forEach(function (p) { var x = dot(p, right); if (!best || x > dot(best, right)) best = p; });
      var b = scr(best).split(",").map(Number);
      out.push(tx("lab a", b[0] + 6, b[1] + 4, it("V") + " = " + t.num(v.V, 2), "start"));
      return out.join("");
    },
  };
})());
