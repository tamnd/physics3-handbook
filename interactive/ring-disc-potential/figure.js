/* E1, chapter 4, fig:pot-ring-disc. The potential and the field on the axis of the ring of ex:pot-ring (R = 5.0 cm)
   and the disc of ex:pot-disc (R = 10 cm), both with Q = 10 nC, as in the still picture, figs/E1/e1-04-ring-disc.py.
   With z in cm and V in kV, kQ = 8.988 kV cm (k = 1/(4 pi eps0) of figs/E1/_e1_04.py). The ring has V = kQ/sqrt(z^2 +
   R^2) and E_z = kQ z/(z^2 + R^2)^(3/2); the disc has V = (2kQ/R^2)(sqrt(z^2 + R^2) - z) and E_z = (2kQ/R^2)(1 -
   z/sqrt(z^2 + R^2)), the slopes of the curves in (a), times 100 for kV/m. The dashed curve is kQ/z of a point charge.
   The reader moves the point z along the axis; at z = 10 cm it is the still picture: 804 V, 745 V and 6.4 kV/m. */
phbFigure("ring-disc-potential", (function () {
  var K = 1 / (4 * Math.PI * 8.8541878188e-12), KQ = K * 10e-9 * 100 / 1000, RR = 5.0, RD = 10.0;
  var PX = [40, 268], GW = 170, GT = 22, GB = 158, W = 456, H = 196;
  var PANELS = [{ ymax: 2.0, ticks: [0, 0.5, 1, 1.5, 2], name: "V", unit: "kV" },
    { ymax: 20, ticks: [0, 5, 10, 15, 20], name: "E", sub: "z", unit: "kV/m" }];

  function vRing(z) { return KQ / Math.sqrt(z * z + RR * RR); }
  function vDisc(z) { return 2 * KQ / (RD * RD) * (Math.sqrt(z * z + RD * RD) - z); }
  function eRing(z) { return KQ * z / Math.pow(z * z + RR * RR, 1.5) * 100; }
  function eDisc(z) { return 2 * KQ / (RD * RD) * (1 - z / Math.sqrt(z * z + RD * RD)) * 100; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function volts(v, t) { return v >= 0.9995 ? t.num(v, 2) + " kV" : t.num(v * 1000, 0) + " V"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = v.z, vr = vRing(z), vd = vDisc(z), vp = z > 0 ? KQ / z : null;
      var far = z > 0 && vr / vp > 0.95 && vd / vp > 0.95;
      return { z: z, Vr: vr, Vd: vd, Er: eRing(z), Ed: eDisc(z), Vp: vp, say: z === 0 ? "centre" : (far ? "far" : "axis") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", z = v.z;
      PANELS.forEach(function (p, k) {
        var ox = PX[k];
        function GX(x) { return ox + GW * x / 30; }
        function GY(y) { return GB - (GB - GT) * y / p.ymax; }
        function curve(c, g, a, b, more) {
          var pts = [];
          for (var i = 0; i <= 150; i++) { var x = a + (b - a) * i / 150; pts.push(f(GX(x)) + "," + f(GY(g(x)))); }
          return '<polyline class="' + c + '" points="' + pts.join(" ") + '"' + (more || "") + "/>";
        }
        [10, 20, 30].forEach(function (x) { out.push(ln("grid", GX(x), GT, GX(x), GB)); });
        p.ticks.slice(1).forEach(function (y) { out.push(ln("grid", GX(0), GY(y), GX(30), GY(y))); });
        out.push(ln("axis", GX(0), GB, GX(30), GB), ln("axis", GX(0), GB, GX(0), GT));
        [0, 10, 20, 30].forEach(function (x) { out.push(ln("tick", GX(x), GB, GX(x), GB - 3), tx("num", GX(x), GB + 12, String(x))); });
        p.ticks.forEach(function (y) {
          out.push(ln("tick", GX(0), GY(y), GX(0) + 3, GY(y)), tx("num", GX(0) - 4, GY(y) + 3.5, t.num(y, y % 1 ? 1 : 0), "end"));
        });
        out.push(tx("num", GX(30), GB + 25, it("z") + " (cm)", "end"));
        out.push(tx("num", GX(0) - 4, GT - 9, it(p.name) + (p.sub ? '<tspan class="sub" dy="3">' + p.sub +
          '</tspan><tspan dy="-3" dx="2">(' : " (") + p.unit + ")" + (p.sub ? "</tspan>" : ""), "start"));
        out.push(ln("ref", GX(z), GT, GX(z), GB));
        var ring = k === 0 ? vRing : eRing, disc = k === 0 ? vDisc : eDisc, d0 = k === 0 ? 0 : 0.001;
        if (k === 0) out.push(curve("muted", function (x) { return KQ / x; }, 4.6, 30, ' stroke-dasharray="4 3"'));
        out.push(curve("line", disc, d0, 30), curve("path", ring, 0, 30));
        // the names of the curves, where the still has them, or farther out when the point is near them; at the
        // centre both potentials are the same, and one value names them
        var near = z < 9, rz = k === 0 ? (near ? 14 : 3) : (near ? 16 : 6), dz = k === 0 ? (near ? 15 : 5.5) : (near ? 18 : 7);
        var ringName = vi ? "vòng" : "ring", discName = vi ? "đĩa" : "disc";
        out.push(tx("lab a", GX(rz) + 4, GY(ring(rz)) - 5, ringName, "start"));
        out.push(tx("lab", GX(dz) - 4, GY(disc(dz)) + 12, discName, "end"));
        var kz = z < 15 ? 21 : 8;
        if (k === 0) out.push(tx("num", GX(kz) + 4, GY(KQ / kz) - 6, it("kQ") + "/" + it("z"), "start"));
        // the live point on each curve, with its value
        var yr = ring(z), yd = disc(Math.max(z, d0)), right = z <= 20;
        out.push('<circle class="dot" cx="' + f(GX(z)) + '" cy="' + f(GY(yd)) + '" r="2.6"/>');
        out.push('<circle class="dot-a" cx="' + f(GX(z)) + '" cy="' + f(GY(yr)) + '" r="2.6"/>');
        if (k === 0) {
          // the ring lies above the disc for z > 0, so its value goes above and the value of the disc below
          out.push(tx("lab a", GX(z) + (right ? 5 : -5), GY(yr) - 6, volts(yr, t), right ? "start" : "end"));
          var left = z >= 5;                    // below left of the point, as in the still, unless the axis is near
          if (z > 0) out.push(tx("lab", GX(z) + (left ? -5 : 5), GY(yd) + 13, volts(yd, t), left ? "end" : "start"));
        } else {
          out.push(tx("lab a", GX(z) + (right ? 5 : -5), GY(yr) - 6, t.num(yr, 1) + " kV/m", right ? "start" : "end"));
        }
        out.push(tx("num", GX(15), H - 3, k === 0 ? (vi ? "(a) điện thế" : "(a) the potential") :
          (vi ? "(b) điện trường, −d" : "(b) the field, −d") + it("V") + "/d" + it("z")));
      });
      return out.join("");
    },
  };
})());
